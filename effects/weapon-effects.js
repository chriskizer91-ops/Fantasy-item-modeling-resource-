// weapon-effects.js: live effects layered on top of any weapon model, so one 3D model can have many looks.
//
// Works with three.js (any recent version). Nothing is baked into the model; every effect is drawn by code each frame.
//
//   import * as THREE from 'three';
//   import { WeaponEffects } from './weapon-effects.js';
//   const fx = new WeaponEffects(THREE, weapon, { base: [0, 0.16, 0], tip: [0, 1.1, 0] });
//   fx.setViewport(canvasHeightInPixels, camera.fov);   // once, and again on resize
//   fx.set('fate');                                       // 'none' | 'shadow' | 'fate'
//   fx.setBackdrop(true);                                 // only on a light background (white): see below
//   // every frame:  fx.update(secondsSinceLastFrame);
//
// `weapon` is the loaded model (for example gltf.scene). base and tip are in the model's own metres, as given in each
// collection's models/manifest.json (blade_base, tip); for a curved blade also pass length: blade_curve_length_m. The effects cling to the blade's real surface, so curved and
// hooked blades work too: if the model has a node named "blade" they use that; otherwise they use the part of the
// model that lies between base and tip.
//
// Effects:
//   shadow  dark violet smoke curling off the blade, drifting motes, a cold violet rim on the steel
//   fate    purple-black energy charging up: motes pulled in from the air, arcs crackling over the blade, sparks that
//           come faster and faster, then a release flash with a ring and a burst, and it charges again

const MAX = { smoke: 260, glow: 900, spark: 360 };

export class WeaponEffects {
  constructor(THREE, root, opt) {
    this.T = THREE; this.root = root; this.name = 'none'; this.time = 0;
    const V = THREE.Vector3;
    this.base = new V(...opt.base); this.tip = new V(...opt.tip);
    this.axis = this.tip.clone().sub(this.base); this.L = this.axis.length(); this.axis.normalize();
    if (opt.length) this.L = opt.length;            // a curved blade: its length along the curve
    this.wide = new V().crossVectors(this.axis, new V(0, 0, 1));
    if (this.wide.lengthSq() < 1e-6) this.wide.set(1, 0, 0);
    this.wide.normalize();
    this.thick = new V().crossVectors(this.wide, this.axis).normalize();
    this.group = new THREE.Group(); this.group.name = 'weapon-effects'; root.add(this.group);
    this._sampleBlade();
    this.smoke = this._points(MAX.smoke, THREE.NormalBlending);
    this.glow = this._points(MAX.glow, THREE.AdditiveBlending);
    this.spark = this._points(MAX.spark, THREE.AdditiveBlending);
    this.aura = this._aura();
    this.charge = 0; this.arcTimer = 0; this.ringAge = 9;
    this.set('none');
  }

  // ---------- public ----------
  set(name) {
    this.name = name; this.time = 0; this.ringAge = 9;
    for (const s of [this.smoke, this.glow, this.spark]) { s.P = []; s.obj.geometry.setDrawRange(0, 0); }
    this.group.visible = name !== 'none';
  }

  // Tell the effects how big the screen is, so particle sizes stay right: call on start and on resize.
  setViewport(heightPx, fovDeg) {
    const px = heightPx / (2 * Math.tan(fovDeg * Math.PI / 360));
    for (const s of [this.smoke, this.glow, this.spark]) s.obj.material.uniforms.uPx.value = px;
  }

  // Tell the effects when the background is light (white, pale sky). Glow and sparks are normally added as light,
  // which shows nothing on white; on a light background they are drawn as darker coloured motes instead.
  setBackdrop(light) {
    const T = this.T;
    for (const s of [this.glow, this.spark]) {
      const m = s.obj.material; m.blending = light ? T.NormalBlending : T.AdditiveBlending;
      m.uniforms.uCore.value = light ? 0 : 1; m.uniforms.uTint.value = light ? 0.55 : 1; m.needsUpdate = true;
    }
  }

  update(dt) {
    if (this.name === 'none') return;
    dt = Math.min(dt, 0.05); this.time += dt;
    const sc = new this.T.Vector3(); this.root.getWorldScale(sc);
    for (const s of [this.smoke, this.glow, this.spark]) s.obj.material.uniforms.uScale.value = sc.x * this.L;
    if (this.name === 'shadow') this._shadow(dt);
    if (this.name === 'fate') this._fate(dt);
    for (const s of [this.smoke, this.glow, this.spark]) this._step(s, dt);
  }

  dispose() {
    this.root.remove(this.group);
    this.group.traverse(o => { if (o.material) o.material.dispose(); if (o.isPoints) o.geometry.dispose(); });
  }

  // ---------- the two looks ----------
  _shadow(dt) {
    const t = this.time, R = Math.random;
    this._auraSet(0.75 + 0.2 * Math.sin(t * 2.1), [0.42, 0.16, 0.9], 0.0);
    this._emit(this.smoke, 60 * dt, () => {          // smoke: dark, slow, growing, curling away from the blade
      const s = this._pick(false);
      const v = s.n.clone().multiplyScalar(0.05 + R() * 0.05).add(this._rand3(0.03)).addScaledVector(this.axis, 0.05);
      return { p: s.p.clone(), v, life: 1.6 + R() * 1.4, size: 0.10 + R() * 0.08, grow: 0.9,
               col: [0.13, 0.04, 0.2], a: 0.85, curl: 1.2 };
    });
    this._emit(this.glow, 16 * dt, () => {           // a faint violet haze inside the smoke
      const s = this._pick(false);
      return { p: s.p.clone(), v: s.n.clone().multiplyScalar(0.03).addScaledVector(this.axis, 0.04),
               life: 1.4 + R(), size: 0.16 + R() * 0.1, grow: 0.5, col: [0.35, 0.12, 0.6], a: 0.22 };
    });
    this._emit(this.glow, 32 * dt, () => {           // motes: small violet sparks drifting off
      const s = this._pick(true);
      const v = s.n.clone().multiplyScalar(0.05).add(this._rand3(0.04)).addScaledVector(this.axis, 0.05);
      return { p: s.p.clone(), v, life: 1.2 + R() * 1.2, size: 0.016 + R() * 0.014, col: [0.62, 0.32, 1.0],
               a: 1, flicker: 1 };
    });
  }

  _fate(dt) {
    const R = Math.random, cyc = 3.4, chargeEnd = 2.8;
    const ph = this.time % cyc, prev = Math.max(0, this.time - dt) % cyc;
    const c = ph < chargeEnd ? Math.pow(ph / chargeEnd, 1.6) : 1 - (ph - chargeEnd) / (cyc - chargeEnd);
    this.charge = c;
    if (prev < chargeEnd && ph >= chargeEnd) this._release();
    const flick = 0.85 + 0.3 * R();
    this._auraSet((0.45 + 0.8 * c) * flick, [0.45, 0.1 + 0.08 * c, 1.0], c);
    this._emit(this.smoke, (20 + 30 * c) * dt, () => {  // black mist hugging the blade
      const s = this._pick(false);
      return { p: s.p.clone(), v: s.n.clone().multiplyScalar(0.03).add(this._rand3(0.03)).addScaledVector(this.axis, 0.02),
               life: 1.0 + R() * 0.8, size: 0.08 + R() * 0.06, grow: 0.6, col: [0.05, 0.0, 0.08], a: 0.85, curl: 2.0 };
    });
    this._emit(this.glow, (25 + 140 * c) * dt, () => {  // motes pulled in from the air toward the blade
      const s = this._pick(false), dir = this._rand3(1).normalize(), r = 0.25 + R() * 0.25;
      const life = 0.55 + R() * 0.35;
      return { p: s.p.clone().addScaledVector(dir, r * this.L), v: dir.multiplyScalar(-r / life * 1.15), life,
               size: 0.016 + R() * 0.014, col: R() < 0.25 ? [1.0, 0.75, 1.0] : [0.65, 0.22, 1.0], a: 1, fadeIn: 1 };
    });
    this._emit(this.spark, (6 + 160 * c * c) * dt, () => { // sparks spitting off the edges
      const s = this._pick(true);
      const v = s.n.clone().multiplyScalar(0.35 + R() * 0.6).add(this._rand3(0.3));
      return { p: s.p.clone(), v, life: 0.18 + R() * 0.3, size: 0.013 + R() * 0.01, col: [0.85, 0.5, 1.0], a: 1, drag: 3 };
    });
    this.arcTimer -= dt;                                 // arcs: jagged chains of light, redrawn every 60 ms
    if (this.arcTimer <= 0) { this.arcTimer = 0.06; this._arcs(Math.round(1 + 9 * c)); }
    this.ringAge += dt; this._ring();
  }

  _release() {                                          // the charge lets go: flash, ring and burst
    const R = Math.random;
    this._push(this.glow, { p: this.mid.clone(), v: new this.T.Vector3(), life: 0.45, size: 0.45, grow: 2.0,
                            col: [0.7, 0.35, 1.0], a: 0.9 });
    for (let i = 0; i < 90; i++) {
      const s = this._pick(false);
      const v = this._rand3(1).normalize().multiplyScalar(0.6 + R() * 0.9);
      this._push(this.spark, { p: s.p.clone(), v, life: 0.35 + R() * 0.35, size: 0.016 + R() * 0.012,
                               col: [1.0, 0.75, 1.0], a: 1, drag: 2 });
    }
    this.ringAge = 0;
  }

  _ring() {                                             // a ring of light spreading out in the blade's plane
    if (this.ringAge > 0.6) return;
    const k = this.ringAge / 0.6, n = 56, rad = (0.1 + 0.7 * k) * this.L;
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2;
      const p = this.mid.clone().addScaledVector(this.wide, Math.cos(a) * rad).addScaledVector(this.axis, Math.sin(a) * rad);
      this._push(this.glow, { p, v: new this.T.Vector3(), life: 0.05, size: 0.04 * (1 - k) + 0.012,
                              col: [0.75, 0.45, 1.0], a: 1 - k });
    }
  }

  _arcs(count) {
    const R = Math.random;
    for (let k = 0; k < count; k++) {
      const a0 = this._pick(R() < 0.7), b0 = this._near(a0.p, 0.12 + R() * 0.25);
      const a = a0.p, b = b0.p, steps = 14, side = a0.n.clone().add(b0.n).normalize();
      let last = a.clone();
      for (let i = 1; i <= steps; i++) {
        const u = i / steps, p = a.clone().lerp(b, u);
        if (i < steps) p.addScaledVector(side, (0.02 + R() * 0.05) * this.L * Math.sin(u * Math.PI))
          .add(this._rand3(0.018 * this.L));
        for (let j = 0; j < 4; j++) {                   // fill the segment with dots so it reads as a thick line
          this._push(this.glow, { p: last.clone().lerp(p, j / 4), v: new this.T.Vector3(), life: 0.07, size: 0.02,
                                  col: R() < 0.3 ? [1.0, 0.85, 1.0] : [0.65, 0.28, 1.0], a: 1 });
        }
        last = p;
      }
    }
  }

  // ---------- the blade's surface ----------
  _sampleBlade() {                                      // points spread over the blade, each with an outward direction
    const T = this.T, root = this.root;
    let blade = null; root.traverse(o => { if (o.name === 'blade' && !blade) blade = o; });
    this.bladeNode = blade;
    root.updateMatrixWorld(true);
    const inv = new T.Matrix4().copy(root.matrixWorld).invert(), all = [];
    const v = new T.Vector3(), n = new T.Vector3();
    (blade || root).traverse(o => {
      if (!o.isMesh || o.parent === this.group) return;
      const rel = new T.Matrix4().multiplyMatrices(inv, o.matrixWorld), nm = new T.Matrix3().getNormalMatrix(rel);
      const P = o.geometry.attributes.position, N = o.geometry.attributes.normal;
      for (let i = 0; i < P.count; i++) {
        v.fromBufferAttribute(P, i).applyMatrix4(rel);
        const t = v.clone().sub(this.base).dot(this.axis) / this.L;
        if (!blade && (t < 0.03 || t > 1.02)) continue;
        if (N) n.fromBufferAttribute(N, i).applyMatrix3(nm).normalize(); else n.copy(this.wide);
        all.push({ p: v.clone(), n: n.clone() });
      }
    });
    if (!all.length) all.push({ p: this.base.clone().lerp(this.tip, 0.5), n: this.wide.clone() });
    const step = Math.max(1, Math.floor(all.length / 3000));
    this.S = all.filter((_, i) => i % step === 0);
    this.edge = this.S.filter(s => Math.abs(s.n.dot(this.thick)) < 0.55);   // faces looking sideways: the edges
    if (this.edge.length < 20) this.edge = this.S;
    this.mid = this.S.reduce((m, s) => m.add(s.p), new T.Vector3()).multiplyScalar(1 / this.S.length);
  }
  _pick(edge) { const A = edge ? this.edge : this.S; return A[(Math.random() * A.length) | 0]; }
  _near(p, r) {                                         // another blade point roughly r blade-lengths away
    let best = null, bd = 1e9;
    for (let i = 0; i < 14; i++) {
      const s = this._pick(false), d = Math.abs(s.p.distanceTo(p) - r * this.L);
      if (d < bd) { bd = d; best = s; }
    }
    return best;
  }
  _rand3(r) { const R = Math.random; return new this.T.Vector3((R() - .5) * 2 * r, (R() - .5) * 2 * r, (R() - .5) * 2 * r); }

  // ---------- particles ----------
  _points(max, blending) {
    const T = this.T, g = new T.BufferGeometry();
    g.setAttribute('position', new T.BufferAttribute(new Float32Array(max * 3), 3).setUsage(T.DynamicDrawUsage));
    g.setAttribute('aColor', new T.BufferAttribute(new Float32Array(max * 4), 4).setUsage(T.DynamicDrawUsage));
    g.setAttribute('aSize', new T.BufferAttribute(new Float32Array(max), 1).setUsage(T.DynamicDrawUsage));
    g.setDrawRange(0, 0);
    const m = new T.ShaderMaterial({
      uniforms: { uScale: { value: 1 }, uPx: { value: 800 }, uCore: { value: blending === T.NormalBlending ? 0 : 1 },
                  uTint: { value: 1 } },
      vertexShader: `attribute vec4 aColor; attribute float aSize; uniform float uScale; uniform float uPx;
        varying vec4 vC;
        void main(){ vC = aColor; vec4 mv = modelViewMatrix * vec4(position, 1.0);
          gl_PointSize = max(1.5, aSize * uScale * uPx / max(0.001, -mv.z)); gl_Position = projectionMatrix * mv; }`,
      fragmentShader: `varying vec4 vC; uniform float uCore; uniform float uTint;
        void main(){ float d = length(gl_PointCoord - 0.5) * 2.0; float a = smoothstep(1.0, 0.0, d);
          float core = smoothstep(0.4, 0.0, d) * uCore;
          vec3 c = mix(vC.rgb, vec3(1.0), core * 0.55) * uTint;
          gl_FragColor = vec4(c, vC.a * (a * a * (1.0 - 0.3 * uCore) + core * 0.7)); }`,
      transparent: true, depthWrite: false, blending });
    const obj = new T.Points(g, m); obj.frustumCulled = false; obj.renderOrder = blending === T.NormalBlending ? 2 : 3;
    this.group.add(obj);
    return { obj, max, P: [], acc: 0 };
  }
  _push(s, q) { if (s.P.length >= s.max) s.P.shift(); q.age = 0; s.P.push(q); }
  _emit(s, rate, make) { s.acc += rate; while (s.acc >= 1) { s.acc -= 1; this._push(s, make()); } }
  _step(s, dt) {
    const g = s.obj.geometry, pos = g.attributes.position.array, col = g.attributes.aColor.array,
          size = g.attributes.aSize.array, L = this.L;
    s.P = s.P.filter(q => (q.age += dt) < q.life);
    let n = 0;
    for (const q of s.P) {
      if (q.drag) q.v.multiplyScalar(Math.max(0, 1 - q.drag * dt));
      if (q.curl) {                                       // a gentle swirl so smoke curls instead of drifting straight
        q.v.addScaledVector(this.wide, Math.sin(q.age * q.curl * 3 + q.life * 9) * 0.05 * dt)
           .addScaledVector(this.thick, Math.cos(q.age * 3) * 0.05 * dt);
      }
      q.p.addScaledVector(q.v, dt * L);
      const k = q.age / q.life;
      let a = q.a * (1 - k) * (q.fadeIn ? Math.min(1, k * 4) : Math.min(1, (1 - k) * 3 + 0.4));
      if (q.flicker) a *= 0.6 + 0.4 * Math.sin(q.age * 25 + q.life * 50);
      pos[n * 3] = q.p.x; pos[n * 3 + 1] = q.p.y; pos[n * 3 + 2] = q.p.z;
      col[n * 4] = q.col[0]; col[n * 4 + 1] = q.col[1]; col[n * 4 + 2] = q.col[2]; col[n * 4 + 3] = Math.max(0, a);
      size[n] = q.size * (1 + (q.grow || 0) * q.age);
      n++;
    }
    g.setDrawRange(0, n);
    g.attributes.position.needsUpdate = g.attributes.aColor.needsUpdate = g.attributes.aSize.needsUpdate = true;
  }

  // ---------- the glow on the steel ----------
  _aura() {
    const T = this.T, root = this.root, grp = new T.Group(), meshes = [];
    (this.bladeNode || root).traverse(o => { if (o.isMesh && o.parent !== this.group) meshes.push(o); });
    const inv = new T.Matrix4().copy(root.matrixWorld).invert();
    const proto = new T.ShaderMaterial({
      uniforms: { uI: { value: 0 }, uC: { value: new T.Color(0.5, 0.2, 1) }, uBase: { value: this.base.clone() },
                  uAxis: { value: this.axis.clone() }, uLen: { value: this.L }, uMask: { value: this.bladeNode ? 0 : 1 },
                  uTime: { value: 0 }, uCharge: { value: 0 }, uRootFromMesh: { value: new T.Matrix4() } },
      vertexShader: `uniform mat4 uRootFromMesh; uniform vec3 uBase; uniform vec3 uAxis; uniform float uLen;
        varying vec3 vN; varying vec3 vV; varying float vT; varying vec3 vP;
        void main(){ vec4 rp = uRootFromMesh * vec4(position, 1.0); vT = dot(rp.xyz - uBase, uAxis) / uLen; vP = rp.xyz;
          vec4 mv = modelViewMatrix * vec4(position + normal * 0.0008, 1.0);
          vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
      fragmentShader: `uniform float uI; uniform vec3 uC; uniform float uMask; uniform float uTime; uniform float uCharge;
        uniform float uLen; varying vec3 vN; varying vec3 vV; varying float vT; varying vec3 vP;
        void main(){ float m = uMask > 0.5 ? smoothstep(0.0, 0.08, vT) * (1.0 - smoothstep(1.0, 1.06, vT)) : 1.0;
          float rim = pow(1.0 - abs(dot(vN, vV)), 2.5);
          vec3 q = vP / uLen;
          float w = sin(q.x * 31.0 + q.y * 17.0 - uTime * 7.0 + sin(q.y * 23.0 + uTime * 2.0) * 2.0);
          float veins = pow(1.0 - abs(w), 26.0) * smoothstep(0.35, 1.0, uCharge);
          float body = 0.06 + 0.18 * uCharge + 1.1 * veins;
          gl_FragColor = vec4(uC * uI * (rim + body) * m, 1.0); }`,
      transparent: true, depthWrite: false, blending: T.AdditiveBlending });
    this.auraMats = [];
    for (const m of meshes) {
      const mat = proto.clone(); this.auraMats.push(mat);
      const o = new T.Mesh(m.geometry, mat); o.renderOrder = 1;
      const rel = new T.Matrix4().multiplyMatrices(inv, m.matrixWorld);
      o.matrixAutoUpdate = false; o.matrix.copy(rel); mat.uniforms.uRootFromMesh.value.copy(rel);
      grp.add(o);
    }
    proto.dispose();
    this.group.add(grp);
    return grp;
  }
  _auraSet(i, c, charge) {
    for (const m of this.auraMats) {
      const u = m.uniforms; u.uI.value = i; u.uC.value.setRGB(c[0], c[1], c[2]);
      u.uTime.value = this.time; u.uCharge.value = charge;
    }
  }
}
