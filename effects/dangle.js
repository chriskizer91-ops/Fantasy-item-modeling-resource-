// dangle.js: hanging parts (cords, ribbons, feathers, bells, lanterns, beads) that swing and hang under gravity.
//
// Works with three.js (any recent version), takes THREE as an argument and needs nothing else.
//
//   import * as THREE from 'three';
//   import { Dangle } from './dangle.js';
//   const d = new Dangle(THREE, weapon, { pivot: m.charm_pivot, restDirection: m.charm_rest_direction });
//   // every frame, after the weapon has been moved:  d.update(secondsSinceLastFrame);
//   d.reset();     // after teleporting the weapon: the charm starts again, already hanging
//   d.dispose();   // puts the charm's mesh back as it was built
//
// `weapon` is the loaded model (for example gltf.scene). The hanging part is the node named "charm"; its origin is
// where it hangs from. pivot and restDirection are in the model's own metres (each collection's models/manifest.json:
// charm_pivot, charm_rest_direction); restDirection only gives the first guess of how the charm turns to hang.
//
// Nothing has to be set up by hand. When it loads, the charm is rigged automatically:
//   1. every point of the charm gets its distance from the pivot measured ALONG the material (through the mesh, and
//      across small gaps between separate pieces), so a curled ribbon or a loop of cord is measured like a rope;
//   2. the charm is cut into bands by that distance; each piece of a band becomes one particle; particles of pieces
//      that touch are tied together, which gives chains, forks (two tails) and closed loops;
//   3. thick lumps (a bell, a lantern, a bead, a knot) become one rigid particle each; thin parts bend, with a
//      stiffness that comes from how thick each piece is compared with its length;
//   4. a cheap shape of the weapon (slices along its length, each an ellipse) is made from the other meshes (the
//      nodes "blade" and "hilt" when there are any) and the particles and the charm's points are kept out of it.
// The particles move in the world (so swinging the weapon throws them about), with gravity, air drag, bending and the
// weapon pushing them; the charm's mesh follows its particles every frame, normals included.
//
// Options (all optional): gravity [0,-9.81,0] (metres per second squared, world direction, in the weapon's own
// metres), damping 2.5 (air drag per second), stiffness 1 (multiplies how stiff the thin parts are), segments 10
// (bands along the charm), lumpRatio 2 (how much thicker than the cord a piece must be to count as a rigid lump),
// rigid false (true: the whole charm is one rigid piece), step 1/120 (seconds per physics step), iterations 8,
// settle 1.5 (seconds simulated by reset() so the charm starts hanging), maxSpeed 15 (metres per second),
// collide true, charm (the node, instead of the one named "charm"), colliders (array of nodes to keep out of).

const DEFAULTS = {
  charm: null, charmName: 'charm', colliders: null, pivot: null, restDirection: [0, -1, 0],
  gravity: [0, -9.81, 0], damping: 2.5, stiffness: 1, segments: 10, lumpRatio: 2, rigid: false,
  step: 1 / 120, iterations: 8, settle: 1.5, maxSpeed: 15, collide: true, slices: 240, flat: null, clamp: 0,
};

export class Dangle {
  constructor(THREE, root, opt = {}) {
    this.T = THREE; this.root = root;
    this.opt = Object.assign({}, DEFAULTS);
    for (const k in opt) if (opt[k] !== undefined && opt[k] !== null) this.opt[k] = opt[k];
    let charm = this.opt.charm;
    if (!charm) root.traverse(o => { if (!charm && o.name === this.opt.charmName) charm = o; });
    this.charm = charm; this.ok = false; this.time = 0;
    if (!charm) return;
    const t0 = performance.now();
    this._weaponNow();
    this._rig();
    this._collider();
    this._restDepths();
    this.rigMs = performance.now() - t0;
    this.ok = true; this.stepMs = 0;
    this.reset();
  }

  // ---------- public ----------
  update(dt) {
    if (!this.ok || !(dt > 0)) return;
    if (dt > 0.25) { this.reset(); return; }           // the page was asleep: start again rather than leap
    const o = this.opt;
    this._prevW.t.copy(this._curW.t); this._prevW.q.copy(this._curW.q);
    this._weaponNow();
    const W0 = this._prevW, W1 = this._curW;
    if (W0.q.angleTo(W1.q) > 0.8 || W0.t.distanceTo(W1.t) > 4 * this.len + 0.5) this._carry(W0, W1);
    const n = Math.max(1, Math.min(12, Math.ceil(dt / o.step - 1e-6))), h = dt / n;
    const t0 = performance.now();
    for (let s = 1; s <= n; s++) {
      this._W.t.lerpVectors(W0.t, W1.t, s / n); this._W.q.slerpQuaternions(W0.q, W1.q, s / n);
      this._step(h, o.damping);
    }
    this.stepMs = (performance.now() - t0) / n;
    this.time += dt;
    this._frames(); this._skin();
  }

  reset() {
    if (!this.ok) return;
    const T = this.T, o = this.opt;
    this._weaponNow(); this._prevW.t.copy(this._curW.t); this._prevW.q.copy(this._curW.q);
    this._W.t.copy(this._curW.t); this._W.q.copy(this._curW.q);
    // first guess: the whole charm turned about its pivot so restDirection points down, then let it settle
    const Q = this._curW.q, down = new T.Vector3(...o.gravity).normalize().applyQuaternion(Q.clone().invert());
    const rd = new T.Vector3(...o.restDirection);
    const turn = rd.lengthSq() > 1e-9 ? new T.Quaternion().setFromUnitVectors(rd.normalize(), down) : new T.Quaternion();
    if (o.rigid) turn.identity();
    const v = new T.Vector3(), P = this.pivot;
    for (let i = 0; i < this.np; i++) {
      v.set(this.c0[3 * i], this.c0[3 * i + 1], this.c0[3 * i + 2]);
      if (!this.pin[i]) v.sub(P).applyQuaternion(turn).add(P);
      v.applyQuaternion(Q).add(this._curW.t);
      this.x[3 * i] = v.x; this.x[3 * i + 1] = v.y; this.x[3 * i + 2] = v.z;
      this.v.fill(0);
      const r = this.pin[i] ? Q.clone() : Q.clone().multiply(turn);
      this.q[4 * i] = r.x; this.q[4 * i + 1] = r.y; this.q[4 * i + 2] = r.z; this.q[4 * i + 3] = r.w;
      this.qs[4 * i] = r.x; this.qs[4 * i + 1] = r.y; this.qs[4 * i + 2] = r.z; this.qs[4 * i + 3] = r.w;
    }
    const n = Math.round(o.settle / o.step);
    for (let s = 0; s < n; s++) this._step(o.step, Math.max(o.damping, 10));
    this.v.fill(0);
    this._frames(); this._skin();
  }

  dispose() {
    if (!this.ok) return;
    for (const M of this.meshes) {
      const g = M.mesh.geometry, P = g.attributes.position, N = g.attributes.normal;
      for (let i = 0; i < P.count; i++) {
        P.setXYZ(i, M.origP[3 * i], M.origP[3 * i + 1], M.origP[3 * i + 2]);
        if (N) N.setXYZ(i, M.origN[3 * i], M.origN[3 * i + 1], M.origN[3 * i + 2]);
      }
      P.needsUpdate = true; if (N) N.needsUpdate = true;
      g.computeBoundingSphere(); M.mesh.frustumCulled = M.culled;
    }
    this.ok = false;
  }

  get info() {
    return { particles: this.np, pinned: this.pin ? this.pin.reduce((a, b) => a + b, 0) : 0, lumps: this.nLumps,
             links: this.cons ? this.cons.length / 2 : 0, vertices: this.nv, rigMs: this.rigMs, stepMs: this.stepMs,
             stiff: this.stiff ? Array.from(this.stiff, s => +s.toFixed(3)) : [] };
  }

  // ---------- where the weapon is ----------
  _weaponNow() {
    const T = this.T;
    if (!this._curW) {
      this._curW = { t: new T.Vector3(), q: new T.Quaternion(), s: 1 };
      this._prevW = { t: new T.Vector3(), q: new T.Quaternion(), s: 1 };
      this._W = { t: new T.Vector3(), q: new T.Quaternion() };
      this._sv = new T.Vector3();
    }
    this.root.updateWorldMatrix(true, false);
    const W = this._curW;
    this.root.matrixWorld.decompose(W.t, W.q, this._sv);
    W.s = this._sv.x; W.t.multiplyScalar(1 / W.s);       // the physics runs in the weapon's own metres
  }
  _carry(W0, W1) {                                       // the weapon jumped: bring the charm along unchanged
    const T = this.T, dq = W1.q.clone().multiply(W0.q.clone().invert()), v = new T.Vector3();
    for (let i = 0; i < this.np; i++) {
      v.set(this.x[3 * i], this.x[3 * i + 1], this.x[3 * i + 2]).sub(W0.t).applyQuaternion(dq).add(W1.t);
      this.x[3 * i] = v.x; this.x[3 * i + 1] = v.y; this.x[3 * i + 2] = v.z;
      v.set(this.v[3 * i], this.v[3 * i + 1], this.v[3 * i + 2]).applyQuaternion(dq);
      this.v[3 * i] = v.x; this.v[3 * i + 1] = v.y; this.v[3 * i + 2] = v.z;
      const r = dq.clone().multiply(new T.Quaternion(this.q[4 * i], this.q[4 * i + 1], this.q[4 * i + 2], this.q[4 * i + 3]));
      this.q[4 * i] = r.x; this.q[4 * i + 1] = r.y; this.q[4 * i + 2] = r.z; this.q[4 * i + 3] = r.w;
      const rs = dq.clone().multiply(new T.Quaternion(this.qs[4 * i], this.qs[4 * i + 1], this.qs[4 * i + 2], this.qs[4 * i + 3]));
      this.qs[4 * i] = rs.x; this.qs[4 * i + 1] = rs.y; this.qs[4 * i + 2] = rs.z; this.qs[4 * i + 3] = rs.w;
    }
    W0.t.copy(W1.t); W0.q.copy(W1.q);
  }

  // ---------- rigging, once ----------
  _rig() {
    const T = this.T, o = this.opt, root = this.root;
    root.updateMatrixWorld(true);
    const inv = new T.Matrix4().copy(root.matrixWorld).invert();
    // 1. the charm's points in the weapon's own space, with points at the same place welded into one
    const meshes = []; this.charm.traverse(m => { if (m.isMesh) meshes.push(m); });
    const key = new Map(), WP = [], edges = [];
    const v = new T.Vector3();
    this.meshes = meshes.map(m => {
      const g = m.geometry, P = g.attributes.position, N = g.attributes.normal;
      const rel = new T.Matrix4().multiplyMatrices(inv, m.matrixWorld), nm = new T.Matrix3().getNormalMatrix(rel);
      const n = P.count, rp = new Float32Array(n * 3), rn = new Float32Array(n * 3), wid = new Int32Array(n);
      const origP = new Float32Array(n * 3), origN = new Float32Array(n * 3);
      for (let i = 0; i < n; i++) {
        v.fromBufferAttribute(P, i); origP[3 * i] = v.x; origP[3 * i + 1] = v.y; origP[3 * i + 2] = v.z;
        v.applyMatrix4(rel); rp[3 * i] = v.x; rp[3 * i + 1] = v.y; rp[3 * i + 2] = v.z;
        const k = Math.round(v.x * 2e5) + ',' + Math.round(v.y * 2e5) + ',' + Math.round(v.z * 2e5);
        let id = key.get(k); if (id === undefined) { id = WP.length / 3; key.set(k, id); WP.push(v.x, v.y, v.z); }
        wid[i] = id;
        if (N) { v.fromBufferAttribute(N, i); origN[3 * i] = v.x; origN[3 * i + 1] = v.y; origN[3 * i + 2] = v.z;
                 v.applyMatrix3(nm).normalize(); } else v.set(0, 1, 0);
        rn[3 * i] = v.x; rn[3 * i + 1] = v.y; rn[3 * i + 2] = v.z;
      }
      const idx = g.index, nt = idx ? idx.count / 3 : n / 3;
      for (let t = 0; t < nt; t++) {
        const a = wid[idx ? idx.getX(3 * t) : 3 * t], b = wid[idx ? idx.getX(3 * t + 1) : 3 * t + 1],
              c = wid[idx ? idx.getX(3 * t + 2) : 3 * t + 2];
        edges.push(a, b, b, c, c, a);
      }
      const culled = m.frustumCulled; m.frustumCulled = false;
      return { mesh: m, rp, rn, wid, origP, origN: N ? origN : null, culled };
    });
    const nv = WP.length / 3, X = Float64Array.from(WP); this.nv = nv; this.X = X;
    const dist = (a, b) => Math.hypot(X[3 * a] - X[3 * b], X[3 * a + 1] - X[3 * b + 1], X[3 * a + 2] - X[3 * b + 2]);
    let lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    for (let i = 0; i < nv; i++) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], X[3 * i + k]); hi[k] = Math.max(hi[k], X[3 * i + k]); }
    const extent = Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) || 1;

    // 2. the graph: mesh edges, links across small gaps between pieces, and the nearest link for pieces left over
    const uf = new Int32Array(nv).map((_, i) => i);
    const find = a => { while (uf[a] !== a) { uf[a] = uf[uf[a]]; a = uf[a]; } return a; };
    const adj = Array.from({ length: nv }, () => []);
    const link = (a, b) => { if (a === b) return; const d = dist(a, b); adj[a].push(b, d); adj[b].push(a, d); };
    const el = [];
    for (let e = 0; e < edges.length; e += 2) {
      const a = edges[e], b = edges[e + 1]; if (a === b) continue;
      link(a, b); el.push(dist(a, b)); uf[find(a)] = find(b);
    }
    el.sort((a, b) => a - b);
    const eps = Math.min(1.5 * (el[el.length >> 1] || extent * 0.01), 0.03 * extent);
    const cell = eps, grid = new Map(), gk = (x, y, z) => x + ',' + y + ',' + z;
    for (let i = 0; i < nv; i++) {
      const k = gk(Math.floor(X[3 * i] / cell), Math.floor(X[3 * i + 1] / cell), Math.floor(X[3 * i + 2] / cell));
      (grid.get(k) || grid.set(k, []).get(k)).push(i);
    }
    const comp0 = new Int32Array(nv); for (let i = 0; i < nv; i++) comp0[i] = find(i);
    for (let i = 0; i < nv; i++) {
      const cx = Math.floor(X[3 * i] / cell), cy = Math.floor(X[3 * i + 1] / cell), cz = Math.floor(X[3 * i + 2] / cell);
      for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (let c = -1; c <= 1; c++) {
        const L = grid.get(gk(cx + a, cy + b, cz + c)); if (!L) continue;
        for (const j of L) if (j > i && comp0[j] !== comp0[i] && dist(i, j) < eps) { link(i, j); uf[find(i)] = find(j); }
      }
    }
    // the pivot and the points nearest it
    const P = new T.Vector3();
    if (o.pivot) P.set(...o.pivot); else this.charm.getWorldPosition(P).applyMatrix4(inv);
    this.pivot = P.clone();
    const dp = new Float64Array(nv);
    let dmin = 1e9;
    for (let i = 0; i < nv; i++) { dp[i] = Math.hypot(X[3 * i] - P.x, X[3 * i + 1] - P.y, X[3 * i + 2] - P.z); dmin = Math.min(dmin, dp[i]); }
    const seedR = dmin + 0.04 * extent;
    let seed0 = 0; for (let i = 0; i < nv; i++) if (dp[i] < dp[seed0]) seed0 = i;
    {  // join every piece not yet reached, each by its shortest gap to what is already joined (grown from the pivot)
      const inS = new Uint8Array(nv), best = new Float64Array(nv).fill(Infinity), arg = new Int32Array(nv).fill(-1);
      const add = r => {
        const mem = []; for (let i = 0; i < nv; i++) if (!inS[i] && find(i) === r) { inS[i] = 1; mem.push(i); }
        for (let j = 0; j < nv; j++) if (!inS[j]) for (const i of mem) { const d = dist(i, j); if (d < best[j]) { best[j] = d; arg[j] = i; } }
      };
      add(find(seed0));
      for (;;) {
        let bj = -1; for (let j = 0; j < nv; j++) if (!inS[j] && (bj < 0 || best[j] < best[bj])) bj = j;
        if (bj < 0) break;
        link(bj, arg[bj]); uf[find(bj)] = find(arg[bj]); add(find(bj));
      }
    }

    // 3. distance along the material from the pivot (Dijkstra)
    const D = new Float64Array(nv).fill(Infinity), heap = [];
    const push = (d, i) => { heap.push([d, i]); let k = heap.length - 1; while (k) { const p = (k - 1) >> 1; if (heap[p][0] <= heap[k][0]) break; [heap[p], heap[k]] = [heap[k], heap[p]]; k = p; } };
    const pop = () => { const top = heap[0], last = heap.pop(); if (heap.length) { heap[0] = last; let k = 0; for (;;) { const l = 2 * k + 1, r = l + 1; let m = k; if (l < heap.length && heap[l][0] < heap[m][0]) m = l; if (r < heap.length && heap[r][0] < heap[m][0]) m = r; if (m === k) break; [heap[m], heap[k]] = [heap[k], heap[m]]; k = m; } } return top; };
    for (let i = 0; i < nv; i++) if (dp[i] <= seedR) { D[i] = dp[i]; push(dp[i], i); }
    while (heap.length) {
      const [d, i] = pop(); if (d > D[i]) continue;
      const A = adj[i]; for (let k = 0; k < A.length; k += 2) { const j = A[k], nd = d + A[k + 1]; if (nd < D[j]) { D[j] = nd; push(nd, j); } }
    }
    let Dmax = 0; for (let i = 0; i < nv; i++) if (D[i] < Infinity) Dmax = Math.max(Dmax, D[i]); else D[i] = dp[i];
    this.D = D; this.len = Math.max(Dmax, 1e-4);

    // 4. bands along that distance; the root band (half a band) is tied to the weapon
    const nb = Math.max(2, Math.round(o.segments)), h = Math.max((Dmax - dmin) / nb, 1e-5);
    this.h = h;
    const band = new Int32Array(nv);
    for (let i = 0; i < nv; i++) band[i] = o.rigid ? (dp[i] <= seedR ? 0 : 1) : Math.min(nb, Math.max(0, Math.round((D[i] - dmin) / h)));
    // pieces of a band: connected within the band
    const cl = new Int32Array(nv).fill(-1), clusters = [];
    for (let i = 0; i < nv; i++) {
      if (cl[i] >= 0) continue;
      const id = clusters.length, mem = [i]; cl[i] = id;
      for (let k = 0; k < mem.length; k++) {
        const A = adj[mem[k]];
        for (let j = 0; j < A.length; j += 2) { const b = A[j]; if (cl[b] < 0 && band[b] === band[i]) { cl[b] = id; mem.push(b); } }
      }
      clusters.push({ mem, band: band[i] });
    }
    for (const c of clusters) c.ext = this._shape(c.mem);
    const touching = new Set();
    for (let i = 0; i < nv; i++) { const A = adj[i]; for (let k = 0; k < A.length; k += 2) { const a = cl[i], b = cl[A[k]]; if (a !== b) touching.add(a < b ? a * 1e6 + b : b * 1e6 + a); } }
    // each piece's cross-section, across the way the cord runs there (from the pieces before it to this one)
    const ups = clusters.map(() => []);
    for (const t of touching) {
      const a = Math.floor(t / 1e6), b = t % 1e6;
      if (clusters[a].band === clusters[b].band - 1) ups[b].push(a); else if (clusters[b].band === clusters[a].band - 1) ups[a].push(b);
    }
    clusters.forEach((c, i) => {
      let dir = c.ext.axes[0];
      if (ups[i].length) {
        const m = [0, 0, 0]; for (const u of ups[i]) for (let a = 0; a < 3; a++) m[a] += clusters[u].ext.c[a] / ups[i].length;
        const d = [c.ext.c[0] - m[0], c.ext.c[1] - m[1], c.ext.c[2] - m[2]], L = Math.hypot(...d);
        if (L > 1e-9) dir = d.map(x => x / L);
      }
      c.cross = this._cross(c.mem, dir);
    });
    // the thinnest round cord on the way from the root to each piece (not the root band, nor flat parts like a
    // feather or a ribbon, nor tiny scraps, nor the piece itself)
    const round = c => c.mem.length >= 6 && c.cross[1] > 0.45 * c.cross[0];
    const order0 = clusters.map((_, i) => i).sort((a, b) => clusters[a].band - clusters[b].band);
    const thin = new Float64Array(clusters.length).fill(Infinity);
    for (const i of order0) for (const u of ups[i]) {
      thin[i] = Math.min(thin[i], thin[u]);
      if (clusters[u].band > 0 && round(clusters[u])) thin[i] = Math.min(thin[i], clusters[u].cross[1]);
    }
    // lumps: round, and much thicker every way across than the cord that leads to them (a bell, a lantern, a bead)
    for (let i = 0; i < clusters.length; i++) {
      const c = clusters[i];
      c.lump = !o.rigid && c.band > 0 && c.cross[1] > 0.4 * c.cross[0] && c.cross[1] > o.lumpRatio * thin[i] && c.cross[1] > 0.25 * h;
    }
    this._dbg = clusters.map((c, i) => [c.band, c.mem.length, +(c.cross[0] * 1000).toFixed(1), +(c.cross[1] * 1000).toFixed(1), +(thin[i] * 1000).toFixed(1), c.lump ? 1 : 0]);
    // join touching lumps into one; a lump touching the root near the start joins the root
    const cuf = clusters.map((_, i) => i), cfind = a => { while (cuf[a] !== a) a = cuf[a] = cuf[cuf[a]]; return a; };
    for (const t of touching) {
      const a = Math.floor(t / 1e6), b = t % 1e6, A = clusters[a], B = clusters[b];
      if (A.lump && B.lump) cuf[cfind(a)] = cfind(b);
    }
    // a short end piece hanging only from a lump (a lantern's finial, a bell's clapper) is part of that lump
    const downs = clusters.map(() => 0); for (let i = 0; i < clusters.length; i++) for (const u of ups[i]) downs[u]++;
    for (let i = 0; i < clusters.length; i++) {
      const c = clusters[i];
      if (c.lump || c.band === 0 || downs[i] || !ups[i].length || !ups[i].every(u => clusters[u].lump)) continue;
      c.lump = true; for (const u of ups[i]) cuf[cfind(u)] = cfind(i);
    }
    const groups = new Map();
    clusters.forEach((c, i) => { const r = cfind(i); (groups.get(r) || groups.set(r, []).get(r)).push(i); });
    for (const t of touching) {             // lumps touching the root, starting within the first quarter, stay on the weapon
      const a = Math.floor(t / 1e6), b = t % 1e6;
      for (const [r0, l] of [[a, b], [b, a]]) {
        if (clusters[r0].band !== 0 || !clusters[l].lump) continue;
        const g = groups.get(cfind(l)); if (!g) continue;
        const dmn = Math.min(...g.flatMap(k => clusters[k].mem.map(i => D[i])));
        if (dmn < dmin + 0.25 * (Dmax - dmin)) for (const k of g) { clusters[k].lump = false; clusters[k].band = 0; }
      }
    }
    // particles: each lump is one; other pieces wider than two bands are cut into chunks about a band wide
    const parts = [];
    const done = new Set();
    clusters.forEach((c, i) => {
      if (c.lump) {
        const r = cfind(i); if (done.has(r)) return; done.add(r);
        const mem = groups.get(r).flatMap(k => clusters[k].mem); parts.push({ mem, lump: true, band: c.band });
      } else if (c.ext.e[0] > 2 * h && !o.rigid) {
        for (const mem of this._split(c.mem, Math.ceil(c.ext.e[0] / (1.2 * h)))) parts.push({ mem, lump: false, band: c.band });
      } else parts.push({ mem: c.mem, lump: false, band: c.band });
    });
    const np = parts.length; this.np = np; this.nLumps = parts.filter(p => p.lump).length;
    const pid = new Int32Array(nv);
    parts.forEach((p, k) => { for (const i of p.mem) pid[i] = k; });
    this.pid = pid;
    this.c0 = new Float64Array(np * 3); this.x = new Float64Array(np * 3); this.v = new Float64Array(np * 3);
    this.p = new Float64Array(np * 3); this.q = new Float64Array(np * 4); this.qs = new Float64Array(np * 4);
    this.pin = new Uint8Array(np); this.w = new Float64Array(np); this.rad = new Float64Array(np);
    this.stiff = new Float64Array(np); this.Dc = new Float64Array(np); this.Dlo = new Float64Array(np); this.Dhi = new Float64Array(np);
    this.lump = new Uint8Array(np);
    const mass = new Float64Array(np);
    parts.forEach((p, k) => {
      const e = this._shape(p.mem); p.ext = e;
      let dsum = 0, dl = 1e9, dh = -1e9;
      for (const i of p.mem) { dsum += D[i]; dl = Math.min(dl, D[i]); dh = Math.max(dh, D[i]); }
      for (let a = 0; a < 3; a++) this.c0[3 * k + a] = e.c[a];
      this.Dc[k] = dsum / p.mem.length; this.Dlo[k] = dl; this.Dhi[k] = dh;
      this.pin[k] = p.band === 0 ? 1 : 0; this.lump[k] = p.lump ? 1 : 0;
      this.rad[k] = 0.5 * e.e[2];
      mass[k] = e.e[0] * e.e[1] * Math.max(e.e[2], 0.2 * e.e[1]) + 1e-12;
      // how stiff: lumps are rigid; thin parts by their thickness compared with the band length (a thin ribbon or
      // a fine cord is floppy); flat parts (a feather, a ribbon) can be given their own stiffness with the option flat
      const flat = e.e[2] < 0.3 * e.e[1] && e.e[1] > 0.3 * h;
      const auto = o.stiffness * 0.6 * Math.pow(e.e[2] / h, 1.5);
      this.stiff[k] = p.lump ? 1 : Math.min(0.9, Math.max(0.01, flat && o.flat != null ? o.flat : auto));
      this.flatPart = this.flatPart || new Uint8Array(np); this.flatPart[k] = flat ? 1 : 0;
    });
    const ms = Array.from(mass).sort((a, b) => a - b), mm = ms[ms.length >> 1];
    for (let k = 0; k < np; k++) this.w[k] = this.pin[k] ? 0 : 1 / Math.min(4 * mm, Math.max(mm / 4, mass[k]));
    this.mass = Float64Array.from(mass, m => Math.min(4 * mm, Math.max(mm / 4, m)));
    // ties between touching particles
    const pt = new Set(), nbr = Array.from({ length: np }, () => []);
    for (let i = 0; i < nv; i++) { const A = adj[i]; for (let k = 0; k < A.length; k += 2) { const a = pid[i], b = pid[A[k]]; if (a !== b) pt.add(a < b ? a * 1e6 + b : b * 1e6 + a); } }
    const cons = [], rest = [];
    for (const t of pt) {
      const a = Math.floor(t / 1e6), b = t % 1e6; nbr[a].push(b); nbr[b].push(a);
      if (this.pin[a] && this.pin[b]) continue;
      cons.push(a, b); rest.push(Math.hypot(this.c0[3 * a] - this.c0[3 * b], this.c0[3 * a + 1] - this.c0[3 * b + 1], this.c0[3 * a + 2] - this.c0[3 * b + 2]));
    }
    this.cons = Int32Array.from(cons); this.rest = Float64Array.from(rest); this.nbr = nbr;
    // a tree from the root, so nothing can ever be pulled further from the weapon than its length along the cord
    const par = new Int32Array(np).fill(-1), order = [], seen = new Uint8Array(np);
    for (let k = 0; k < np; k++) if (this.pin[k]) { seen[k] = 1; order.push(k); }
    for (let i = 0; i < order.length; i++) {
      const a = order[i];
      for (const b of nbr[a].slice().sort((x, y) => this.Dc[x] - this.Dc[y])) if (!seen[b]) { seen[b] = 1; par[b] = a; order.push(b); }
    }
    this.par = par; this.order = Int32Array.from(order.filter(k => !this.pin[k]));
    const kids = Array.from({ length: np }, () => []); for (let k = 0; k < np; k++) if (par[k] >= 0) kids[par[k]].push(k);
    this.kids = kids;
    this.parRest = new Float64Array(np);
    for (let k = 0; k < np; k++) if (par[k] >= 0) { const a = par[k]; this.parRest[k] = Math.hypot(this.c0[3 * a] - this.c0[3 * k], this.c0[3 * a + 1] - this.c0[3 * k + 1], this.c0[3 * a + 2] - this.c0[3 * k + 2]); }
    // bending: each free particle and its neighbours keep their shape, as stiff as the softest of them
    this.reg = []; this.regA = new Float64Array(np);
    for (let k = 0; k < np; k++) {
      if (this.pin[k]) continue;
      const mem = [k, ...nbr[k]];
      let s = 1; for (const j of mem) if (!this.pin[j]) s = Math.min(s, this.stiff[j]);
      if (this.lump[k]) s = Math.min(1, ...nbr[k].filter(j => !this.pin[j]).map(j => this.stiff[j]));
      const a = 1 - Math.pow(1 - s, 1 / o.iterations);
      // clamp: next to the root, the charm also keeps its angle to the weapon (feathers bound round a shaft), by
      // three points fixed to the weapon around each root particle joining in the shape
      const anc = [];
      if (o.clamp) for (const j of mem) if (this.pin[j]) {
        const L = Math.hypot(this.c0[3 * k] - this.c0[3 * j], this.c0[3 * k + 1] - this.c0[3 * j + 1], this.c0[3 * k + 2] - this.c0[3 * j + 2]);
        for (let t = 0; t < 3; t++) anc.push(this.c0[3 * j] + (t === 0 ? L : 0), this.c0[3 * j + 1] + (t === 1 ? L : 0), this.c0[3 * j + 2] + (t === 2 ? L : 0));
      }
      const am = anc.length ? this.mass[k] * (+o.clamp || 1) : 0;
      let M = 0; const cm = [0, 0, 0];
      for (const j of mem) { M += this.mass[j]; for (let t = 0; t < 3; t++) cm[t] += this.mass[j] * this.c0[3 * j + t]; }
      for (let n = 0; n < anc.length; n += 3) { M += am; for (let t = 0; t < 3; t++) cm[t] += am * anc[n + t]; }
      for (let t = 0; t < 3; t++) cm[t] /= M;
      this.reg.push({ k, mem: Int32Array.from(mem), cm, M, a, anc: Float64Array.from(anc), am, ancNow: new Float64Array(anc.length) });
    }
    // skinning: each point follows its own particle, blended with the neighbouring ones by how near it is to them
    // (along the cord and across a wide piece alike); a lump's points follow only the lump, and the points of a cord
    // next to a lump follow it more and more closely toward where they meet
    const K = 4, sI = new Int32Array(nv * K), sW = new Float64Array(nv * K), sig = 0.55 * h;
    const g = d => Math.exp(-(d / sig) * (d / sig));
    const lumpPts = new Map();
    for (let k = 0; k < np; k++) if (this.lump[k]) { const m = parts[k].mem; lumpPts.set(k, m.filter((_, n) => n % Math.max(1, Math.floor(m.length / 300)) === 0)); }
    const dv = (i, px, py, pz) => Math.hypot(X[3 * i] - px, X[3 * i + 1] - py, X[3 * i + 2] - pz);
    for (let i = 0; i < nv; i++) {
      const k = pid[i]; sI[i * K] = k; sW[i * K] = 1;
      if (this.lump[k] || o.rigid) continue;
      const cand = [[k, Math.max(1e-3, g(dv(i, this.c0[3 * k], this.c0[3 * k + 1], this.c0[3 * k + 2])))]];
      for (const j of nbr[k]) {
        if (this.lump[j]) {
          let dm = 1e9; for (const t of lumpPts.get(j)) dm = Math.min(dm, Math.hypot(X[3 * i] - X[3 * t], X[3 * i + 1] - X[3 * t + 1], X[3 * i + 2] - X[3 * t + 2]));
          const gg = g(dm); cand.push([j, gg / (1 - gg + 1e-3)]);
        } else cand.push([j, g(dv(i, this.c0[3 * j], this.c0[3 * j + 1], this.c0[3 * j + 2]))]);
      }
      cand.sort((a, b) => b[1] - a[1]);
      const top = cand.slice(0, K); let sum = 0; for (const t of top) sum += t[1];
      top.forEach((t, n) => { sI[i * K + n] = t[0]; sW[i * K + n] = t[1] / sum; });
    }
    this.sI = sI; this.sW = sW; this.K = K;
    this.out = new Float64Array(nv * 3); this.outN = null;
  }

  _shape(mem) {                       // centre and extents along the piece's own three axes (longest first)
    const X = this.X, n = mem.length, c = [0, 0, 0];
    for (const i of mem) for (let a = 0; a < 3; a++) c[a] += X[3 * i + a] / n;
    const C = [0, 0, 0, 0, 0, 0];
    for (const i of mem) {
      const x = X[3 * i] - c[0], y = X[3 * i + 1] - c[1], z = X[3 * i + 2] - c[2];
      C[0] += x * x; C[1] += y * y; C[2] += z * z; C[3] += x * y; C[4] += x * z; C[5] += y * z;
    }
    const ax = eig3(C), e = [];
    for (const v of ax) {
      let lo = 1e9, hi = -1e9;
      for (const i of mem) { const p = (X[3 * i] - c[0]) * v[0] + (X[3 * i + 1] - c[1]) * v[1] + (X[3 * i + 2] - c[2]) * v[2]; lo = Math.min(lo, p); hi = Math.max(hi, p); }
      e.push(Math.max(0, hi - lo));
    }
    const ord = [0, 1, 2].sort((a, b) => e[b] - e[a]);
    return { c, e: ord.map(i => e[i]), axes: ord.map(i => ax[i]) };
  }

  _cross(mem, dir) {                  // the two extents of a piece across direction dir (larger first)
    const X = this.X, n = mem.length, c = [0, 0, 0];
    for (const i of mem) for (let a = 0; a < 3; a++) c[a] += X[3 * i + a] / n;
    const C = [0, 0, 0, 0, 0, 0], pts = [];
    for (const i of mem) {
      let x = X[3 * i] - c[0], y = X[3 * i + 1] - c[1], z = X[3 * i + 2] - c[2];
      const d = x * dir[0] + y * dir[1] + z * dir[2]; x -= d * dir[0]; y -= d * dir[1]; z -= d * dir[2];
      pts.push(x, y, z);
      C[0] += x * x; C[1] += y * y; C[2] += z * z; C[3] += x * y; C[4] += x * z; C[5] += y * z;
    }
    const e = eig3(C).map(v => {
      if (Math.abs(v[0] * dir[0] + v[1] * dir[1] + v[2] * dir[2]) > 0.7) return -1;
      let lo = 1e9, hi = -1e9;
      for (let k = 0; k < pts.length; k += 3) { const p = pts[k] * v[0] + pts[k + 1] * v[1] + pts[k + 2] * v[2]; lo = Math.min(lo, p); hi = Math.max(hi, p); }
      return Math.max(0, hi - lo);
    }).filter(x => x >= 0).sort((a, b) => b - a);
    while (e.length < 2) e.push(0);
    return e.slice(0, 2);
  }

  _split(mem, k) {                    // cut a wide piece into k chunks (k-means from points spread far apart)
    const X = this.X, d2 = (i, c) => (X[3 * i] - c[0]) ** 2 + (X[3 * i + 1] - c[1]) ** 2 + (X[3 * i + 2] - c[2]) ** 2;
    k = Math.min(k, mem.length);
    const cs = [[X[3 * mem[0]], X[3 * mem[0] + 1], X[3 * mem[0] + 2]]];
    while (cs.length < k) {
      let bi = mem[0], bd = -1;
      for (const i of mem) { let m = 1e18; for (const c of cs) m = Math.min(m, d2(i, c)); if (m > bd) { bd = m; bi = i; } }
      cs.push([X[3 * bi], X[3 * bi + 1], X[3 * bi + 2]]);
    }
    let lab = new Int32Array(mem.length);
    for (let it = 0; it < 8; it++) {
      mem.forEach((i, n) => { let b = 0, bd = 1e18; cs.forEach((c, j) => { const d = d2(i, c); if (d < bd) { bd = d; b = j; } }); lab[n] = b; });
      const s = cs.map(() => [0, 0, 0, 0]);
      mem.forEach((i, n) => { const t = s[lab[n]]; t[0] += X[3 * i]; t[1] += X[3 * i + 1]; t[2] += X[3 * i + 2]; t[3]++; });
      s.forEach((t, j) => { if (t[3]) cs[j] = [t[0] / t[3], t[1] / t[3], t[2] / t[3]]; });
    }
    const out = cs.map(() => []); mem.forEach((i, n) => out[lab[n]].push(i));
    return out.filter(m => m.length);
  }

  // ---------- the weapon's shape, for keeping the charm out of it ----------
  _collider() {
    const T = this.T, o = this.opt, root = this.root, inv = new T.Matrix4().copy(root.matrixWorld).invert();
    let nodes = o.colliders;
    if (!nodes) {
      nodes = []; root.traverse(x => { if (x.name === 'blade' || x.name === 'hilt') nodes.push(x); });
      if (!nodes.length) nodes = [root];
    }
    const meshes = [];
    for (const nd of nodes) nd.traverse(x => {
      if (!x.isMesh || x.isSkinnedMesh) return;
      let p = x; while (p) { if (p === this.charm || p.name === 'weapon-effects') return; p = p.parent; }
      if (!meshes.includes(x)) meshes.push(x);
    });
    const tri = [];
    let y0 = 1e9, y1 = -1e9;
    const v = new T.Vector3();
    for (const m of meshes) {
      const rel = new T.Matrix4().multiplyMatrices(inv, m.matrixWorld), P = m.geometry.attributes.position;
      const pts = new Float64Array(P.count * 3);
      for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(rel); pts[3 * i] = v.x; pts[3 * i + 1] = v.y; pts[3 * i + 2] = v.z; y0 = Math.min(y0, v.y); y1 = Math.max(y1, v.y); }
      tri.push({ pts, idx: m.geometry.index, n: P.count });
    }
    const n = o.slices, hs = Math.max((y1 - y0) / n, 1e-5);
    const mnx = new Float64Array(n).fill(1e9), mxx = new Float64Array(n).fill(-1e9), mnz = new Float64Array(n).fill(1e9), mxz = new Float64Array(n).fill(-1e9);
    const samples = [];
    const addPt = (x, y, z) => {
      const j = Math.min(n - 1, Math.max(0, Math.floor((y - y0) / hs)));
      if (x < mnx[j]) mnx[j] = x; if (x > mxx[j]) mxx[j] = x; if (z < mnz[j]) mnz[j] = z; if (z > mxz[j]) mxz[j] = z;
      samples.push(x, y, z);
    };
    for (const t of tri) {        // every triangle edge sampled finely, so long thin triangles fill their slices
      const nt = t.idx ? t.idx.count / 3 : t.n / 3, P = t.pts;
      for (let f = 0; f < nt; f++) for (let e = 0; e < 3; e++) {
        const a = t.idx ? t.idx.getX(3 * f + e) : 3 * f + e, b = t.idx ? t.idx.getX(3 * f + (e + 1) % 3) : 3 * f + (e + 1) % 3;
        if (a > b) continue;
        const L = Math.hypot(P[3 * b] - P[3 * a], P[3 * b + 1] - P[3 * a + 1], P[3 * b + 2] - P[3 * a + 2]);
        const k = Math.max(1, Math.ceil(L / (0.5 * hs)));
        for (let s = 0; s <= k; s++) { const u = s / k; addPt(P[3 * a] + (P[3 * b] - P[3 * a]) * u, P[3 * a + 1] + (P[3 * b + 1] - P[3 * a + 1]) * u, P[3 * a + 2] + (P[3 * b + 2] - P[3 * a + 2]) * u); }
      }
    }
    const cx = new Float64Array(n), cz = new Float64Array(n), ax = new Float64Array(n), az = new Float64Array(n), has = new Uint8Array(n);
    for (let j = 0; j < n; j++) {
      if (mnx[j] > mxx[j]) continue;
      has[j] = 1; cx[j] = (mnx[j] + mxx[j]) / 2; cz[j] = (mnz[j] + mxz[j]) / 2;
      ax[j] = Math.max(1e-5, (mxx[j] - mnx[j]) / 2); az[j] = Math.max(1e-5, (mxz[j] - mnz[j]) / 2);
    }
    const qm = new Float64Array(n);           // grow each ellipse a little so the slice's corners are inside it
    for (let s = 0; s < samples.length; s += 3) {
      const j = Math.min(n - 1, Math.max(0, Math.floor((samples[s + 1] - y0) / hs)));
      qm[j] = Math.max(qm[j], Math.hypot((samples[s] - cx[j]) / ax[j], (samples[s + 2] - cz[j]) / az[j]));
    }
    for (let j = 0; j < n; j++) { const f = Math.min(1.2, Math.max(1, qm[j])); ax[j] *= f; az[j] *= f; }
    this.col = { y0, hs, n, cx, cz, ax, az, has };
  }

  // how deep a point (weapon space) is inside the weapon: q < 1 inside (0 at the slice's centre line), 9 when clear
  _depth(x, y, z, r) {
    const C = this.col, j = Math.floor((y - C.y0) / C.hs);
    if (j < 0 || j >= C.n || !C.has[j]) return 9;
    return Math.hypot((x - C.cx[j]) / (C.ax[j] + r), (z - C.cz[j]) / (C.az[j] + r));
  }
  // push a point (weapon space, in out[]) out of the weapon to depth `allow`; returns true when it moved
  _pushOut(out, r, allow) {
    const C = this.col, x = out[0], y = out[1], z = out[2];
    const j = Math.floor((y - C.y0) / C.hs);
    if (j < 0 || j >= C.n || !C.has[j]) return false;
    const A = C.ax[j] + r, B = C.az[j] + r, dx = x - C.cx[j], dz = z - C.cz[j];
    const q = Math.hypot(dx / A, dz / B);
    if (q >= allow) return false;
    let nx, nz, dr;
    if (q < 1e-6) { if (A < B) { nx = C.cx[j] + A * allow; nz = z; dr = A * allow; } else { nx = x; nz = C.cz[j] + B * allow; dr = B * allow; } }
    else { const f = allow / q; nx = C.cx[j] + dx * f; nz = C.cz[j] + dz * f; dr = Math.hypot(dx, dz) * (f - 1); }
    if (allow >= 1) {                          // or out through the top or bottom face, when that is nearer
      const inside = k => k >= 0 && k < C.n && C.has[k] && Math.hypot((x - C.cx[k]) / (C.ax[k] + r), (z - C.cz[k]) / (C.az[k] + r)) < 1;
      let k = j + 1; while (inside(k) && C.y0 + k * C.hs - y < dr) k++;
      const up = C.y0 + k * C.hs + r - y;
      k = j - 1; while (inside(k) && y - (C.y0 + (k + 1) * C.hs) < dr) k--;
      const dn = y - (C.y0 + (k + 1) * C.hs) + r;
      if (up < dr && up <= dn) { out[1] = y + up; return true; }
      if (dn < dr) { out[1] = y - dn; return true; }
    }
    out[0] = nx; out[2] = nz; return true;
  }

  _restDepths() {                              // parts that start inside the weapon (a knot, a loop through a hole) may stay as deep
    const np = this.np, nv = this.nv;
    this.allow = new Float64Array(np); this.vallow = new Float64Array(nv);
    for (let k = 0; k < np; k++) this.allow[k] = Math.min(1, this._depth(this.c0[3 * k], this.c0[3 * k + 1], this.c0[3 * k + 2], this.rad[k]));
    for (let i = 0; i < nv; i++) this.vallow[i] = Math.min(1, this._depth(this.X[3 * i], this.X[3 * i + 1], this.X[3 * i + 2], 0));
    this.vmargin = 0.002 * this.len;
  }

  // ---------- one physics step ----------
  _step(h, damping) {
    const o = this.opt, np = this.np, x = this.x, v = this.v, p = this.p, w = this.w;
    const W = this._W, Q = W.q, Tt = W.t;
    const gx = o.gravity[0], gy = o.gravity[1], gz = o.gravity[2], drag = Math.exp(-damping * h);
    // the root rides on the weapon
    const qx = Q.x, qy = Q.y, qz = Q.z, qw = Q.w;
    const rot = (ax, ay, az, out, k) => {   // out[k..] = Q * (ax, ay, az) + T
      const ix = qw * ax + qy * az - qz * ay, iy = qw * ay + qz * ax - qx * az, iz = qw * az + qx * ay - qy * ax, iw = -qx * ax - qy * ay - qz * az;
      out[k] = ix * qw + iw * -qx + iy * -qz - iz * -qy + Tt.x;
      out[k + 1] = iy * qw + iw * -qy + iz * -qx - ix * -qz + Tt.y;
      out[k + 2] = iz * qw + iw * -qz + ix * -qy - iy * -qx + Tt.z;
    };
    for (let k = 0; k < np; k++) {
      const i = 3 * k;
      if (this.pin[k]) { rot(this.c0[i], this.c0[i + 1], this.c0[i + 2], p, i); continue; }
      v[i] = v[i] * drag + gx * h; v[i + 1] = v[i + 1] * drag + gy * h; v[i + 2] = v[i + 2] * drag + gz * h;
      const sp = Math.hypot(v[i], v[i + 1], v[i + 2]);
      if (sp > o.maxSpeed) { const f = o.maxSpeed / sp; v[i] *= f; v[i + 1] *= f; v[i + 2] *= f; }
      p[i] = x[i] + v[i] * h; p[i + 1] = x[i + 1] + v[i + 1] * h; p[i + 2] = x[i + 2] + v[i + 2] * h;
    }
    const cons = this.cons, rest = this.rest;
    for (let it = 0; it < o.iterations; it++) {
      for (let c = 0; c < cons.length; c += 2) {
        const a = 3 * cons[c], b = 3 * cons[c + 1], wa = w[cons[c]], wb = w[cons[c + 1]];
        const dx = p[b] - p[a], dy = p[b + 1] - p[a + 1], dz = p[b + 2] - p[a + 2], d = Math.hypot(dx, dy, dz);
        if (d < 1e-12 || wa + wb === 0) continue;
        const s = (d - rest[c >> 1]) / (d * (wa + wb));
        p[a] += wa * s * dx; p[a + 1] += wa * s * dy; p[a + 2] += wa * s * dz;
        p[b] -= wb * s * dx; p[b + 1] -= wb * s * dy; p[b + 2] -= wb * s * dz;
      }
      for (const R of this.reg) if (R.mem.length + R.anc.length >= 3) this._match(R, true);
      if (o.collide) this._collideAll(p);
    }
    // nothing ends up further from the root than it is along the cord
    const par = this.par, ord = this.order;
    for (let n = 0; n < ord.length; n++) {
      const k = ord[n], a = 3 * par[k], i = 3 * k, L = this.parRest[k] * 1.02;
      const dx = p[i] - p[a], dy = p[i + 1] - p[a + 1], dz = p[i + 2] - p[a + 2], d = Math.hypot(dx, dy, dz);
      if (d > L) { const f = L / d; p[i] = p[a] + dx * f; p[i + 1] = p[a + 1] + dy * f; p[i + 2] = p[a + 2] + dz * f; }
    }
    if (o.collide) this._collideAll(p);
    const ih = 1 / h;
    for (let k = 0; k < 3 * np; k++) { v[k] = (p[k] - x[k]) * ih; x[k] = p[k]; }
    for (let k = 0; k < np; k++) if (this.pin[k]) { v[3 * k] = v[3 * k + 1] = v[3 * k + 2] = 0; }
  }

  _collideAll(p) {
    const W = this._W, Q = W.q, Tt = W.t, np = this.np, o3 = this._o3 || (this._o3 = new Float64Array(3));
    const qx = -Q.x, qy = -Q.y, qz = -Q.z, qw = Q.w;   // inverse rotation into the weapon's space
    for (let k = 0; k < np; k++) {
      if (this.pin[k]) continue;
      const i = 3 * k;
      let ax = p[i] - Tt.x, ay = p[i + 1] - Tt.y, az = p[i + 2] - Tt.z;
      let ix = qw * ax + qy * az - qz * ay, iy = qw * ay + qz * ax - qx * az, iz = qw * az + qx * ay - qy * ax, iw = -qx * ax - qy * ay - qz * az;
      o3[0] = ix * qw + iw * -qx + iy * -qz - iz * -qy; o3[1] = iy * qw + iw * -qy + iz * -qx - ix * -qz; o3[2] = iz * qw + iw * -qz + ix * -qy - iy * -qx;
      if (!this._pushOut(o3, this.rad[k], this.allow[k])) continue;
      ax = o3[0]; ay = o3[1]; az = o3[2];             // back to the world
      ix = Q.w * ax + Q.y * az - Q.z * ay; iy = Q.w * ay + Q.z * ax - Q.x * az; iz = Q.w * az + Q.x * ay - Q.y * ax; iw = -Q.x * ax - Q.y * ay - Q.z * az;
      p[i] = ix * Q.w + iw * -Q.x + iy * -Q.z - iz * -Q.y + Tt.x;
      p[i + 1] = iy * Q.w + iw * -Q.y + iz * -Q.x - ix * -Q.z + Tt.y;
      p[i + 2] = iz * Q.w + iw * -Q.z + ix * -Q.y - iy * -Q.x + Tt.z;
    }
  }

  // shape matching of one particle and its neighbours: the best turn from rest to now, and (if move) pull toward it
  _match(R, move, iters = 4) {
    const p = move ? this.p : this.x, c0 = this.c0, m = this.mass, mem = R.mem, q = move ? this.qs : this.q, k4 = 4 * R.k;
    let cx = 0, cy = 0, cz = 0;
    for (const j of mem) { cx += m[j] * p[3 * j]; cy += m[j] * p[3 * j + 1]; cz += m[j] * p[3 * j + 2]; }
    const A = R.anc, An = R.ancNow;
    if (A.length) {                                   // the clamp's points, where the weapon carries them now
      const W = move ? this._W : this._curW, Q = W.q, v = this._av || (this._av = new this.T.Vector3());
      for (let n = 0; n < A.length; n += 3) {
        v.set(A[n], A[n + 1], A[n + 2]).applyQuaternion(Q).add(W.t); An[n] = v.x; An[n + 1] = v.y; An[n + 2] = v.z;
        cx += R.am * v.x; cy += R.am * v.y; cz += R.am * v.z;
      }
    }
    cx /= R.M; cy /= R.M; cz /= R.M;
    let a00 = 0, a01 = 0, a02 = 0, a10 = 0, a11 = 0, a12 = 0, a20 = 0, a21 = 0, a22 = 0;
    for (const j of mem) {
      const px = p[3 * j] - cx, py = p[3 * j + 1] - cy, pz = p[3 * j + 2] - cz;
      const rx = c0[3 * j] - R.cm[0], ry = c0[3 * j + 1] - R.cm[1], rz = c0[3 * j + 2] - R.cm[2], mj = m[j];
      a00 += mj * px * rx; a01 += mj * px * ry; a02 += mj * px * rz;
      a10 += mj * py * rx; a11 += mj * py * ry; a12 += mj * py * rz;
      a20 += mj * pz * rx; a21 += mj * pz * ry; a22 += mj * pz * rz;
    }
    for (let n = 0; n < A.length; n += 3) {
      const px = An[n] - cx, py = An[n + 1] - cy, pz = An[n + 2] - cz, mj = R.am;
      const rx = A[n] - R.cm[0], ry = A[n + 1] - R.cm[1], rz = A[n + 2] - R.cm[2];
      a00 += mj * px * rx; a01 += mj * px * ry; a02 += mj * px * rz;
      a10 += mj * py * rx; a11 += mj * py * ry; a12 += mj * py * rz;
      a20 += mj * pz * rx; a21 += mj * pz * ry; a22 += mj * pz * rz;
    }
    // rotation part of A, warm-started from last time (Mueller et al. 2016)
    let x = q[k4], y = q[k4 + 1], z = q[k4 + 2], w = q[k4 + 3];
    for (let it = 0; it < iters; it++) {
      const r00 = 1 - 2 * (y * y + z * z), r01 = 2 * (x * y - z * w), r02 = 2 * (x * z + y * w);
      const r10 = 2 * (x * y + z * w), r11 = 1 - 2 * (x * x + z * z), r12 = 2 * (y * z - x * w);
      const r20 = 2 * (x * z - y * w), r21 = 2 * (y * z + x * w), r22 = 1 - 2 * (x * x + y * y);
      // omega = sum over columns of (R col) x (A col) / |sum of dots|
      let ox = r10 * a20 - r20 * a10 + r11 * a21 - r21 * a11 + r12 * a22 - r22 * a12;
      let oy = r20 * a00 - r00 * a20 + r21 * a01 - r01 * a21 + r22 * a02 - r02 * a22;
      let oz = r00 * a10 - r10 * a00 + r01 * a11 - r11 * a01 + r02 * a12 - r12 * a02;
      const dt = Math.abs(r00 * a00 + r10 * a10 + r20 * a20 + r01 * a01 + r11 * a11 + r21 * a21 + r02 * a02 + r12 * a12 + r22 * a22) + 1e-12;
      ox /= dt; oy /= dt; oz /= dt;
      const ang = Math.hypot(ox, oy, oz); if (ang < 1e-9) break;
      const s = Math.sin(ang / 2) / ang, bx = ox * s, by = oy * s, bz = oz * s, bw = Math.cos(ang / 2);
      const nx = bw * x + bx * w + by * z - bz * y, ny = bw * y - bx * z + by * w + bz * x, nz = bw * z + bx * y - by * x + bz * w, nw = bw * w - bx * x - by * y - bz * z;
      const L = Math.hypot(nx, ny, nz, nw); x = nx / L; y = ny / L; z = nz / L; w = nw / L;
    }
    q[k4] = x; q[k4 + 1] = y; q[k4 + 2] = z; q[k4 + 3] = w;
    if (!move || R.a <= 0) return;
    const r00 = 1 - 2 * (y * y + z * z), r01 = 2 * (x * y - z * w), r02 = 2 * (x * z + y * w);
    const r10 = 2 * (x * y + z * w), r11 = 1 - 2 * (x * x + z * z), r12 = 2 * (y * z - x * w);
    const r20 = 2 * (x * z - y * w), r21 = 2 * (y * z + x * w), r22 = 1 - 2 * (x * x + y * y);
    for (const j of mem) {
      if (this.pin[j]) continue;
      const rx = c0[3 * j] - R.cm[0], ry = c0[3 * j + 1] - R.cm[1], rz = c0[3 * j + 2] - R.cm[2];
      const gx = cx + r00 * rx + r01 * ry + r02 * rz, gy = cy + r10 * rx + r11 * ry + r12 * rz, gz = cz + r20 * rx + r21 * ry + r22 * rz;
      p[3 * j] += R.a * (gx - p[3 * j]); p[3 * j + 1] += R.a * (gy - p[3 * j + 1]); p[3 * j + 2] += R.a * (gz - p[3 * j + 2]);
    }
  }

  // ---------- each particle's turn, then the mesh ----------
  _frames() {        // each particle's turn: carried down the cord from its parent, then fitted to its neighbours
    const T = this.T, x = this.x, c0 = this.c0, q = this.q, Q = this._curW.q, par = this.par;
    const a = this._fa || (this._fa = new T.Vector3()), b = this._fb || (this._fb = new T.Vector3());
    const r = this._fq || (this._fq = new T.Quaternion()), turn = this._ft || (this._ft = new T.Quaternion());
    for (let k = 0; k < this.np; k++) if (this.pin[k]) { q[4 * k] = Q.x; q[4 * k + 1] = Q.y; q[4 * k + 2] = Q.z; q[4 * k + 3] = Q.w; }
    if (!this._regOf) { this._regOf = new Array(this.np).fill(null); for (const R of this.reg) this._regOf[R.k] = R; }
    for (const k of this.order) {
      const j = par[k], ks = this.kids[k];
      // the cord's direction here, at rest and now: from the parent to the children (or to this one, at an end)
      let ax = 0, ay = 0, az = 0, bx = 0, by = 0, bz = 0;
      if (ks.length) {
        for (const c of ks) { ax += c0[3 * c]; ay += c0[3 * c + 1]; az += c0[3 * c + 2]; bx += x[3 * c]; by += x[3 * c + 1]; bz += x[3 * c + 2]; }
        ax /= ks.length; ay /= ks.length; az /= ks.length; bx /= ks.length; by /= ks.length; bz /= ks.length;
      } else { ax = c0[3 * k]; ay = c0[3 * k + 1]; az = c0[3 * k + 2]; bx = x[3 * k]; by = x[3 * k + 1]; bz = x[3 * k + 2]; }
      r.set(q[4 * j], q[4 * j + 1], q[4 * j + 2], q[4 * j + 3]);
      a.set(ax - c0[3 * j], ay - c0[3 * j + 1], az - c0[3 * j + 2]).applyQuaternion(r);
      b.set(bx - x[3 * j], by - x[3 * j + 1], bz - x[3 * j + 2]);
      if (a.lengthSq() > 1e-18 && b.lengthSq() > 1e-18) { turn.setFromUnitVectors(a.normalize(), b.normalize()); r.premultiply(turn).normalize(); }
      q[4 * k] = r.x; q[4 * k + 1] = r.y; q[4 * k + 2] = r.z; q[4 * k + 3] = r.w;
      const R = this._regOf[k];
      if (R && R.mem.length + R.anc.length >= 3) this._match(R, false, 6);   // a twist only where the neighbours show one
    }
  }

  _skin() {
    const T = this.T, x = this.x, c0 = this.c0, q = this.q, X = this.X, nv = this.nv, out = this.out;
    const sI = this.sI, sW = this.sW, K = this.K;
    // rotation matrices of every particle
    const np = this.np, Rm = this._Rm || (this._Rm = new Float64Array(np * 9));
    for (let k = 0; k < np; k++) {
      const x_ = q[4 * k], y = q[4 * k + 1], z = q[4 * k + 2], w = q[4 * k + 3], o = 9 * k;
      Rm[o] = 1 - 2 * (y * y + z * z); Rm[o + 1] = 2 * (x_ * y - z * w); Rm[o + 2] = 2 * (x_ * z + y * w);
      Rm[o + 3] = 2 * (x_ * y + z * w); Rm[o + 4] = 1 - 2 * (x_ * x_ + z * z); Rm[o + 5] = 2 * (y * z - x_ * w);
      Rm[o + 6] = 2 * (x_ * z - y * w); Rm[o + 7] = 2 * (y * z + x_ * w); Rm[o + 8] = 1 - 2 * (x_ * x_ + y * y);
    }
    const place = (k, px, py, pz, res, off) => {
      const o = 9 * k, rx = px - c0[3 * k], ry = py - c0[3 * k + 1], rz = pz - c0[3 * k + 2];
      res[off] = x[3 * k] + Rm[o] * rx + Rm[o + 1] * ry + Rm[o + 2] * rz;
      res[off + 1] = x[3 * k + 1] + Rm[o + 3] * rx + Rm[o + 4] * ry + Rm[o + 5] * rz;
      res[off + 2] = x[3 * k + 2] + Rm[o + 6] * rx + Rm[o + 7] * ry + Rm[o + 8] * rz;
    };
    const tmp = this._tmp || (this._tmp = new Float64Array(6));
    for (let i = 0; i < nv; i++) {
      let ox = 0, oy = 0, oz = 0;
      for (let n = 0; n < K; n++) {
        const wt = sW[i * K + n]; if (!(wt > 0)) break;
        place(sI[i * K + n], X[3 * i], X[3 * i + 1], X[3 * i + 2], tmp, 0);
        ox += wt * tmp[0]; oy += wt * tmp[1]; oz += wt * tmp[2];
      }
      out[3 * i] = ox; out[3 * i + 1] = oy; out[3 * i + 2] = oz;
    }
    // points that were outside the weapon stay outside it
    if (this.opt.collide) {
      const W = this._curW, Q = W.q, Tt = W.t, o3 = this._o3v || (this._o3v = new Float64Array(3));
      const iq = this._iq || (this._iq = new T.Quaternion()), vv = this._vv || (this._vv = new T.Vector3());
      iq.copy(Q).invert();
      for (let i = 0; i < nv; i++) {
        if (this.vallow[i] < 1) continue;
        vv.set(out[3 * i] - Tt.x, out[3 * i + 1] - Tt.y, out[3 * i + 2] - Tt.z).applyQuaternion(iq);
        o3[0] = vv.x; o3[1] = vv.y; o3[2] = vv.z;
        if (!this._pushOut(o3, this.vmargin, 1)) continue;
        vv.set(o3[0], o3[1], o3[2]).applyQuaternion(Q);
        out[3 * i] = vv.x + Tt.x; out[3 * i + 1] = vv.y + Tt.y; out[3 * i + 2] = vv.z + Tt.z;
      }
    }
    // write into each mesh, in its own space
    const s = this._curW.s, mi = this._mi || (this._mi = new T.Matrix4()), v = this._sv2 || (this._sv2 = new T.Vector3());
    const nm = this._nm || (this._nm = new T.Matrix3());
    for (const M of this.meshes) {
      M.mesh.updateWorldMatrix(true, false);
      mi.copy(M.mesh.matrixWorld).invert(); nm.setFromMatrix4(mi);
      const g = M.mesh.geometry, P = g.attributes.position, N = g.attributes.normal, n = P.count, wid = M.wid;
      for (let i = 0; i < n; i++) {
        const id = wid[i];
        v.set(out[3 * id] * s, out[3 * id + 1] * s, out[3 * id + 2] * s).applyMatrix4(mi);
        P.setXYZ(i, v.x, v.y, v.z);
        if (N) {
          const nx = M.rn[3 * i], ny = M.rn[3 * i + 1], nz = M.rn[3 * i + 2];
          let ex = 0, ey = 0, ez = 0;
          for (let n = 0; n < K; n++) {
            const f = sW[id * K + n]; if (!(f > 0)) break;
            const o = 9 * sI[id * K + n];
            ex += f * (Rm[o] * nx + Rm[o + 1] * ny + Rm[o + 2] * nz);
            ey += f * (Rm[o + 3] * nx + Rm[o + 4] * ny + Rm[o + 5] * nz);
            ez += f * (Rm[o + 6] * nx + Rm[o + 7] * ny + Rm[o + 8] * nz);
          }
          v.set(ex, ey, ez).applyMatrix3(nm).normalize();
          N.setXYZ(i, v.x, v.y, v.z);
        }
      }
      P.needsUpdate = true; if (N) N.needsUpdate = true;
    }
  }
}

// eigenvectors of a symmetric 3x3 matrix given as [xx, yy, zz, xy, xz, yz] (Jacobi rotations)
function eig3(C) {
  const A = [[C[0], C[3], C[4]], [C[3], C[1], C[5]], [C[4], C[5], C[2]]], V = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  for (let sweep = 0; sweep < 12; sweep++) {
    for (const [p, r] of [[0, 1], [0, 2], [1, 2]]) {
      if (Math.abs(A[p][r]) < 1e-18) continue;
      const th = 0.5 * Math.atan2(2 * A[p][r], A[r][r] - A[p][p]), c = Math.cos(th), s = Math.sin(th);
      for (let k = 0; k < 3; k++) { const a = A[k][p], b = A[k][r]; A[k][p] = c * a - s * b; A[k][r] = s * a + c * b; }
      for (let k = 0; k < 3; k++) { const a = A[p][k], b = A[r][k]; A[p][k] = c * a - s * b; A[r][k] = s * a + c * b; }
      for (let k = 0; k < 3; k++) { const a = V[k][p], b = V[k][r]; V[k][p] = c * a - s * b; V[k][r] = s * a + c * b; }
    }
  }
  return [0, 1, 2].map(j => [V[0][j], V[1][j], V[2][j]]);
}
