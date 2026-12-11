// A03 · The Bell of Vows (the Heartwood). Tender and solemn: honey-gold candlelight, the bell catching gold, green-gold
// forest dusk. The stone (bake/bells.js): a mossy ten-sided dais, a gothic canopy of four pointed arches with a spire,
// a ten-sided table. Here: the bronze bell on its oak headstock, its rope with a red and gold sally, an ancient oak
// behind whose roots grip the dais, two iron candle trees of tall beeswax tapers, an open book of vows, two oak-leaf
// rings on a velvet cushion, acorns and oak leaves, garlands on the arches, Kore's threads with little bells, fireflies.
import { KIT, P, V3, THREE, tube, lathe, ell, TAU, DEG, GOLD, BRASS, IRON, mix, n3, metalFn, candleCluster, dishCandle, lantern, R2, pick } from '../dress/common.js';
const { sin, cos, PI, hypot, atan2, sqrt, abs, max, min } = Math;

const BEES = ['#a8701e', '#f2cc78'], BRONZE = ['#4a2a10', '#f0b868'], OLDGOLD = '#d8a848';
const OAK = ['#3a5a20', '#6a8a2a', '#a8a038', '#b8862a'], BARK = ['#2c1e12', '#6a5236', '#8e7a58'];
const iron = v => mix('#120e0c', '#5a4a40', 0.45 + 0.35 * sin(v.y * 40 + v.x * 13));
const bronze = v => mix(BRONZE[0], BRONZE[1], 0.5 + 0.32 * sin(v.y * 34) + 0.25 * n3(v.x * 14, v.y * 14, v.z * 14));

export const LOOK = {
  name: 'The Bell of Vows', land: 'The Heartwood', mood: 'Tender and solemn', seed: 37,
  pal: { dark: '#24302a', light: '#96a690', metal: '#d8a848', moss: '#5a7a30', glow: '#ffc874' },
  glowGain: 0.85, self: 0.2,
  candle: { color: '#ffbe6a', n: 5, dist: 6, k: 0.42 },
  lights: [
    { p: [0, 2.05, 0.55], c: '#ffb050', i: 1.3, d: 3.2 },           // the bell catching the candlelight
    { p: [0, 3.4, 0], c: '#ffd890', i: 0.7, d: 4, flick: 0.06 },     // under the vault
    { p: [-2.2, 3.6, 2.4], c: '#c8e070', i: 0.9, d: 8, flick: 0.02 }, // green-gold dusk through the leaves
  ],
  sky: { hemi: '#8a9a52', ground: '#2a2414', moon: '#ffd49a', fog: '#3a4226', top: '#0a1016', horizon: '#3a3a20', grass: '#34501c', grass2: '#5a5a1e', dayGrass: '#5a7a2a', dayGrass2: '#8a8a3a' },
  view: { target: [0, 2.15, 0], close: [14, 10, 9.2], far: [24, 14, 13.5], fov: 40 },
};

// an oak leaf (lobed), flat in its own x-z plane along +x, length L; laid with a yaw and a tilt
const OAKG = (() => { const s = new THREE.Shape(), n = 28, pts = []; for (let i = 0; i <= n; i++) { const q = i / n, w = 0.32 * Math.pow(sin(PI * min(1, q * 1.05 + 0.03)), 0.7) * (0.78 + 0.22 * cos(q * 4 * TAU / 2 * 1.75)); pts.push([q, w]); }
  s.moveTo(0, 0); for (const [x, y] of pts) s.lineTo(x, y); for (let i = pts.length - 1; i >= 0; i--) s.lineTo(pts[i][0], -pts[i][1]); return s; })();
function oakLeaf(A, x, y, z, L, yaw, tilt = 0, col) {
  const g = new THREE.ShapeGeometry(OAKG, 1).rotateX(-PI / 2); g.scale(L, 1, L);
  const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, 0.12 * L * sin(p.getX(i) / L * PI) * 0.4 - 0.08 * L * abs(p.getZ(i)) / L); g.computeVertexNormals();
  A.addThin(g, col || mix(pick(A, OAK), OAK[1], 0.3), 0.04, [x, y, z], [tilt, yaw, 0, 'YXZ']);
}
function acorn(A, x, y, z, s = 1) {
  A.add(ell(0.013 * s, 0.018 * s, 0.013 * s, 8, 6), '#9a6a2a', 0.02, [x, y + 0.016 * s, z]);
  A.add(ell(0.015 * s, 0.009 * s, 0.015 * s, 8, 4), '#5a4022', 0, [x, y + 0.03 * s, z]);
}
// the bronze bell, its oak headstock and iron straps; returns the headstock's ends
function theBell(A, x, mouthY, z, s) {
  const h = 1.15 * s, crown = mouthY + h, hy = crown + 0.06;
  KIT.movingPart(A, [x, hy, z], { axis: 'z', swing: 0.05, speed: 1.3, ph: 0.4 }, () => {
    A.add(KIT.bellGeo(s), v => [bronze(v), -0.18], 0, [x, mouthY, z]);
    // gold bands, a raised band of runes, a ten-pointed star on the front and back, a lip of gold
    for (const [yy, r] of [[0.12, 0.6], [0.2, 0.53], [0.8, 0.37], [0.86, 0.35]]) A.add(new THREE.TorusGeometry(s * r * 0.985, 0.006, 4, 48), OLDGOLD, -0.55, [x, mouthY + yy * h, z], [PI / 2, 0, 0]);
    for (let k = 0; k < 22; k++) { const a = k / 22 * TAU, r = s * 0.385, yy = mouthY + 0.71 * h; A.add(new THREE.BoxGeometry(0.008, 0.03, 0.006), OLDGOLD, -0.45, [x + sin(a) * r, yy, z + cos(a) * r], [0, a, (k % 3 - 1) * 0.4]); }
    for (const sd of [1, -1]) A.add(KIT.star5(0.07 * s / 0.5, 0.008, 10, 0.5), OLDGOLD, -0.7, [x, mouthY + 0.43 * h, z + sd * s * 0.405], [0.1 * sd, sd > 0 ? 0 : PI, 0]);
    A.add(new THREE.TorusGeometry(s * 0.6, 0.012, 5, 48), OLDGOLD, -0.5, [x, mouthY + 0.012, z], [PI / 2, 0, 0]);
    // crown loops, headstock (oak) and the iron straps over it
    for (const a of [0, PI / 2]) A.add(new THREE.TorusGeometry(0.06, 0.016, 6, 16, PI), bronze, -0.1, [x, crown - 0.005, z], [0, a, 0]);
    A.add(KIT.block(0.82, 0.13, 0.16, { bevel: 0.02, rough: 0.008, seed: 5, seg: 0.05 }), v => mix('#2e1c12', '#8a6040', 0.35 + 0.45 * n3(v.x * 3, v.y * 40, v.z * 40)), 0, [x, hy + 0.03, z]);
    for (const sx of [-0.14, 0.14]) A.add(new THREE.BoxGeometry(0.03, 0.2, 0.17), iron, 0, [x + sx, hy, z]);
    for (const sx of [-0.4, 0.4]) A.add(new THREE.CylinderGeometry(0.035, 0.035, 0.18, 10).rotateX(PI / 2), iron, 0, [x + sx, hy + 0.03, z]);
    // the clapper inside: an iron rod with a ball, seen from below
    A.add(new THREE.CylinderGeometry(0.012, 0.012, h * 0.7, 6), iron, 0, [x, mouthY + h * 0.45, z]);
    A.add(new THREE.SphereGeometry(0.05 * s / 0.5, 12, 8), iron, 0, [x, mouthY + 0.1, z]);
    // the lever on the headstock's right end, which the rope pulls
    A.add(KIT.block(0.06, 0.06, 0.34, { bevel: 0.01, seed: 7 }), v => mix('#2e1c12', '#7a5236', 0.5 + 0.3 * n3(v.x * 20, v.y * 20, v.z * 20)), 0, [x + 0.36, hy + 0.03, z + 0.12]);
  });
  return { hy, crown };
}
// a bell rope: plain hemp from the lever down, a red-and-gold striped woollen sally, then the tail, coiled on the floor
function bellRope(A, top, sallyY, tail) {
  const hemp = v => mix('#8a6a40', '#d8c098', 0.5 + 0.4 * sin(v.y * 220 + atan2(v.x - top.x, v.z - top.z) * 3));
  const r1 = V3(top.x + 0.02, sallyY + 0.32, top.z + 0.02);
  A.add(tube([top, V3(top.x + 0.01, (top.y + r1.y) / 2, top.z + 0.01), r1], 0.011, 24, 6), hemp, 0);
  // the red and gold threads wound round the upper rope
  for (const [c, ph, gl] of [['#a8182c', 0, 0.1], [OLDGOLD, PI, -0.5]]) { const pts = []; for (let i = 0; i <= 60; i++) { const u = i / 60, p = top.clone().lerp(r1, u), a = u * 26 + ph; pts.push(V3(p.x + cos(a) * 0.0125, p.y, p.z + sin(a) * 0.0125)); } A.add(KIT.wire(pts, 0.0032, c, gl, 160, 3), null); }
  const s0 = sallyY, s1 = sallyY + 0.32;
  A.add(tube([V3(r1.x, s1, r1.z), V3(r1.x + 0.005, (s0 + s1) / 2, r1.z), V3(r1.x + 0.01, s0, r1.z + 0.005)], u => 0.034 * (0.75 + 0.25 * sin(min(1, u * 1.1) * PI)), 20, 10),
    v => { const k = Math.floor((v.y - s0) / 0.04) % 3; return k === 0 ? ['#a8182c', 0.05] : k === 1 ? [OLDGOLD, -0.35] : ['#e8d8b0', 0.02]; }, 0);
  const pts = [V3(r1.x + 0.01, s0, r1.z + 0.005), ...tail]; A.add(tube(pts, 0.011, 60, 6), hemp, 0);
}
// an iron candle tree: a twisted stem on three feet with three tiers of arms, a drip pan and a tall beeswax taper on each
function candleTree(A, x, y, z, H = 1.45, tiers = [[0.85, 4, 0.26], [1.12, 3, 0.18], [1.4, 1, 0]], seed = 0) {
  for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + seed; A.add(tube([V3(x, y + 0.18, z), V3(x + cos(a) * 0.12, y + 0.08, z + sin(a) * 0.12), V3(x + cos(a) * 0.2, y + 0.01, z + sin(a) * 0.2)], 0.012, 10, 5), iron, 0); A.add(ell(0.025, 0.01, 0.025, 8, 4), iron, 0, [x + cos(a) * 0.21, y + 0.008, z + sin(a) * 0.21]); }
  const stem = []; for (let i = 0; i <= 12; i++) { const u = i / 12; stem.push(V3(x + 0.006 * sin(u * 40), y + 0.18 + (H - 0.18) * u, z + 0.006 * cos(u * 40))); }
  A.add(tube(stem, u => 0.018 * (1 - 0.35 * u), 40, 6), iron, 0);
  for (let i = 1; i < 6; i++) A.add(new THREE.TorusGeometry(0.024, 0.007, 5, 12), iron, 0, [x, y + 0.18 + (H - 0.18) * i / 6, z], [PI / 2, 0, 0]);
  const flames = [];
  for (const [ty, n, R] of tiers) {
    for (let k = 0; k < n; k++) {
      const a = k / n * TAU + seed + ty * 2, ex = x + cos(a) * R, ez = z + sin(a) * R, ey = y + ty;
      if (R > 0) { A.add(tube([V3(x, ey - 0.1, z), V3(x + cos(a) * R * 0.4, ey - 0.12, z + sin(a) * R * 0.4), V3(x + cos(a) * R * 0.85, ey - 0.06, z + sin(a) * R * 0.85), V3(ex, ey - 0.005, ez)], 0.008, 16, 5), iron, 0);
        A.add(new THREE.TorusGeometry(0.03, 0.006, 4, 12), iron, 0, [x + cos(a) * R * 0.55, ey - 0.06, z + sin(a) * R * 0.55], [0, -a, 0]); }
      A.add(lathe([[0.001, 0], [0.05, 0], [0.055, 0.012], [0.02, 0.01], [0.018, 0.03], [0.001, 0.03]], 14), iron, 0, [ex, ey - 0.03, ez]);
      flames.push(KIT.candle(A, ex, ey, ez, 0.22 + A.R() * 0.14 + (R === 0 ? 0.08 : 0), 0.017, BEES, { drips: 4 }));
    }
  }
  return flames;
}
// an open book of vows lying on the table, tipped towards the front, with a ribbon
function openBook(A, x, y, z, yaw = 0, s = 1) {
  const W = 0.15 * s, D = 0.21 * s;
  const leather = v => mix('#3a0a12', '#7a1a26', 0.5 + 0.3 * n3(v.x * 40, v.y * 40, v.z * 40));
  for (const sd of [-1, 1]) {
    A.add(new THREE.BoxGeometry(W + 0.01, 0.012, D + 0.012).translate(sd * (W / 2 + 0.003), 0, 0), leather, 0, [x, y + 0.006, z], [0, yaw, sd * 0.1]);
    // the pages: a stack, then the top page curving up from the spine, ruled with lines of writing
    const g = new THREE.PlaneGeometry(W, D, 10, 2).rotateX(-PI / 2), p = g.attributes.position;
    for (let i = 0; i < p.count; i++) { const u = (p.getX(i) + W / 2) / W; p.setX(i, sd * (u * W * 0.98 + 0.004)); p.setY(i, 0.016 + 0.028 * sin(min(1, u * 1.6) * PI / 2) * (1 - u * 0.4)); }
    g.computeVertexNormals();
    A.addThin(g, v => [mix('#e8dcc0', '#fff4dc', 0.6), 0.1], 0, [x, y, z], [0, yaw, 0]);
    A.add(new THREE.BoxGeometry(W * 0.96, 0.018, D * 0.96).translate(sd * (W / 2), 0.009, 0), '#d8c8a8', 0.05, [x, y + 0.006, z], [0, yaw, sd * 0.1]);
    for (let l = 0; l < 9; l++) { const u = 0.15 + (l % 1) * 0.0, zz = -D * 0.38 + l * D * 0.085, len = W * (0.55 + 0.25 * ((l * 7) % 3) / 2);
      const lx = sd * (W * 0.12 + len / 2 + 0.01), ly = 0.016 + 0.028 * sin(min(1, ((abs(lx) / W)) * 1.6) * PI / 2) * (1 - abs(lx) / W * 0.4) + 0.002;
      const c = cos(yaw), sn = sin(yaw); A.add(new THREE.BoxGeometry(len, 0.001, 0.005), l === 0 ? '#8a1a20' : '#3a2a20', l === 0 ? 0.2 : 0, [x + lx * c + zz * sn, y + ly, z - lx * sn + zz * c], [0, yaw, 0]); void u; }
    // gold corners
    for (const dz of [-1, 1]) A.add(new THREE.BoxGeometry(0.03, 0.014, 0.03), OLDGOLD, -0.3, [x + (sd * (W + 0.002)) * cos(yaw) + dz * D / 2 * sin(yaw), y + 0.006 + 0.012 * 0, z - (sd * (W + 0.002)) * sin(yaw) + dz * D / 2 * cos(yaw)], [0, yaw, 0]);
  }
  // the ribbon down the middle and over the front edge
  const c = cos(yaw), sn = sin(yaw), Pp = (a, h, b) => V3(x + a * c + b * sn, y + h, z - a * sn + b * c);
  A.add(KIT.wire([Pp(0, 0.03, -D * 0.4), Pp(0, 0.022, 0), Pp(0.005, 0.02, D * 0.5), Pp(0.01, 0.0, D * 0.56), Pp(0.012, -0.05, D * 0.58)], 0.004, '#a8182c', 0.1, 20, 3), null);
}
// a velvet cushion with tassels, and two oak-leaf rings standing in its cleft
function ringCushion(A, x, y, z, yaw = 0) {
  const vel = v => mix('#3a0818', '#8a1a3a', 0.55 + 0.35 * n3(v.x * 50, v.y * 50, v.z * 50));
  const g = new THREE.SphereGeometry(1, 20, 12); const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const X = p.getX(i), Y = p.getY(i), Z = p.getZ(i); p.setXYZ(i, Math.sign(X) * Math.pow(abs(X), 0.55) * 0.1, Y * 0.035 * (1 - 0.35 * Math.exp(-X * X * 40) * (Y > 0 ? 1 : 0)) + 0.035, Math.sign(Z) * Math.pow(abs(Z), 0.55) * 0.08); }
  g.computeVertexNormals(); A.add(g, vel, 0, [x, y, z], [0, yaw, 0]);
  const c = cos(yaw), sn = sin(yaw), Pp = (a, h, b) => [x + a * c + b * sn, y + h, z - a * sn + b * c];
  for (const [a, b] of [[-1, -1], [-1, 1], [1, -1], [1, 1]]) { const q = Pp(a * 0.1, 0.035, b * 0.08); A.add(new THREE.ConeGeometry(0.012, 0.045, 8), OLDGOLD, -0.3, [q[0], q[1] - 0.02, q[2]]); A.add(new THREE.SphereGeometry(0.008, 6, 4), OLDGOLD, -0.3, q); }
  // the rings: gold, each wreathed in tiny gold oak leaves
  for (const [a, tilt] of [[-0.025, 0.25], [0.025, -0.25]]) {
    const q = Pp(a, 0.072, 0); A.add(new THREE.TorusGeometry(0.024, 0.0045, 8, 28), metalFn(GOLD, '#6a4410', 90), -0.6, q, [0, yaw + PI / 2 + tilt, 0]);
    const w = yaw + PI / 2 + tilt; for (let k = 0; k < 8; k++) { const t = k / 8 * TAU, rx = cos(t) * 0.024, ry = sin(t) * 0.024; A.add(new THREE.OctahedronGeometry(0.006, 0).scale(1, 0.6, 1.6), OLDGOLD, -0.6, [q[0] + rx * cos(w), q[1] + ry, q[2] - rx * sin(w)], [0, w, t]); }
  }
}

export function dress(A, M) {
  const top = M.topY, fl = M.floorY, PX = M.PX;
  // ---------------------------------------------------------------- the bell, its rope
  A.sec('bell');
  const S = 0.5, mouth = 1.86, { hy } = theBell(A, 0, mouth, 0, S);
  // two iron rods from the vault to the headstock's ends, with rings
  for (const sx of [-0.4, 0.4]) { A.add(new THREE.CylinderGeometry(0.016, 0.016, M.ceil - hy, 8), iron, 0, [sx, (M.ceil + hy) / 2, 0]); A.add(new THREE.TorusGeometry(0.045, 0.012, 5, 14), iron, 0, [sx, M.ceil - 0.06, 0], [0, PI / 2, 0]); }
  bellRope(A, V3(0.36, hy - 0.02, 0.27), 1.32, [V3(0.4, 1.12, 0.36), V3(0.46, top + 0.06, 0.5), V3(0.52, top + 0.012, 0.56), V3(0.6, top + 0.012, 0.5), V3(0.56, top + 0.014, 0.42), V3(0.48, top + 0.016, 0.46)]);
  // ---------------------------------------------------------------- on the table
  A.sec('table');
  openBook(A, -0.16, top, 0.24, 0.12, 1.1);
  ringCushion(A, 0.2, top, 0.08, -0.4);
  // tall beeswax tapers in iron prickets at the back corners, small candles at the front
  for (const sx of [-1, 1]) { const x = sx * 0.4, z = -0.32; A.add(lathe([[0.001, 0], [0.06, 0], [0.065, 0.01], [0.02, 0.03], [0.014, 0.12], [0.05, 0.13], [0.055, 0.145], [0.001, 0.14]], 14), iron, 0, [x, top, z]); KIT.candle(A, x, top + 0.14, z, 0.5, 0.022, BEES, { drips: 6, smoke: sx > 0 ? 1.7 : 0 }); }
  candleCluster(A, -0.48, top, 0.06, 3, BEES, { spread: 0.06, hmin: 0.06, hmax: 0.16, r: 0.02 });
  candleCluster(A, 0.5, top, -0.08, 3, BEES, { spread: 0.06, hmin: 0.05, hmax: 0.14, r: 0.02 });
  for (const [x, z, s] of [[0.32, 0.4, 1.1], [-0.42, 0.42, 0.9], [0.04, -0.4, 1.0]]) { acorn(A, x, top, z, s); acorn(A, x + 0.03, top, z + 0.01, s * 0.9); oakLeaf(A, x - 0.02, top + 0.004, z, 0.09, A.R() * TAU); }
  for (let k = 0; k < 8; k++) { const a = A.R() * TAU, r = 0.3 + A.R() * 0.3; oakLeaf(A, sin(a) * r, top + 0.003 + k * 0.0004, cos(a) * r, 0.07 + A.R() * 0.04, A.R() * TAU, 0, mix(OAK[2], OAK[3], A.R())); }
  // ---------------------------------------------------------------- the candle trees
  A.sec('trees');
  candleTree(A, -0.82, fl, 0.62, 1.45, [[0.85, 4, 0.24], [1.14, 3, 0.16], [1.42, 1, 0]], 0.3);
  candleTree(A, 0.84, fl, -0.6, 1.25, [[0.8, 3, 0.2], [1.22, 1, 0]], 1.1);
  // ---------------------------------------------------------------- the canopy: garlands, threads with little bells
  A.sec('canopy');
  const zF = PX + M.d / 2 + 0.03, pts = M.archPts;
  for (const sx of [-1, 1]) {
    const gp = []; for (let i = 0; i < pts.length; i += 2) gp.push(V3(-sx * pts[i][0] * 1.0, pts[i][1] + 0.16 + 0.04 * sin(i), zF + 0.02));
    gp.unshift(V3(sx * (PX - 0.05), M.spring - 0.1, zF + 0.06));
    const g = KIT.bough(A, gp, u => 0.012 * (1 - 0.4 * u), 3 + sx, 60, 4, { pal: ['#2a2016', '#5a4a30', '#7a6a48'] });
    const cv = g.userData.curve, q = V3();
    for (let k = 0; k < 60; k++) { cv.getPointAt(A.R(), q); oakLeaf(A, q.x + (A.R() - 0.5) * 0.06, q.y + (A.R() - 0.5) * 0.06, q.z + 0.02, 0.1 + A.R() * 0.06, A.R() * TAU, -1.2 + A.R() * 0.5); }
    for (let k = 0; k < 5; k++) { cv.getPointAt(0.12 + k * 0.18, q); acorn(A, q.x, q.y - 0.05, q.z + 0.03, 1.2); acorn(A, q.x + 0.02, q.y - 0.055, q.z + 0.02, 1.1); }
  }
  P.threads(A, V3(-PX + 0.18, M.spring - 0.06, zF), V3(PX - 0.18, M.spring - 0.06, zF), 0.26, 5);
  // a gold ten-pointed star finial on the spire, and little gold balls on the pinnacles
  A.add(new THREE.CylinderGeometry(0.012, 0.02, 0.22, 8), OLDGOLD, -0.4, [0, M.spireTop + 0.1, 0]);
  A.add(KIT.star5(0.13, 0.03, 10, 0.5), metalFn(GOLD, '#6a4410', 50), -0.8, [0, M.spireTop + 0.3, 0]);
  for (const [x, z] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) A.add(new THREE.SphereGeometry(0.035, 10, 8), OLDGOLD, -0.5, [x * (PX + 0.06), M.pinTop + 0.03, z * (PX + 0.06)]);
  // ---------------------------------------------------------------- the dais: candles, acorns, leaves
  A.sec('dais');
  for (let k = -6; k <= 6; k++) { if (A.R() < 0.2) continue; const a = k * 10 * DEG + (A.R() - 0.5) * 0.05, r = 2.55; dishCandle(A, sin(a) * r, 0.12, cos(a) * r, 0.08 + A.R() * 0.14, BEES, BRASS); }
  for (const k of [0, 9]) { const [x, y, z] = M.corners[k]; candleCluster(A, x * 0.98, y, z * 0.98, 4, BEES, { spread: 0.12, hmin: 0.1, hmax: 0.42, r: 0.024 }); }
  P.TOUCH.acorns(A, [[1.6, fl, 1.2], [-1.65, fl, 1.15], [0.6, fl, 1.85], [-0.5, 0.12, 2.45]]);
  for (let k = 0; k < 70; k++) { const a = A.R() * TAU, r = 1.0 + A.R() * 1.6, x = sin(a) * r, z = cos(a) * r, onTop = r < 2.1; if (abs(abs(x) - PX) < 0.3 && abs(abs(z) - PX) < 0.3) continue; oakLeaf(A, x, (onTop ? fl : 0.12) + 0.004 + (k % 5) * 0.0005, z, 0.07 + A.R() * 0.05, A.R() * TAU, 0, mix(pick(A, OAK), OAK[3], 0.4)); }
  // ---------------------------------------------------------------- the old oak behind, its roots gripping the dais
  A.sec('oak');
  const T0 = V3(-0.9, -0.2, -3.6);
  KIT.bough(A, [T0, V3(-0.95, 1.4, -3.7), V3(-1.1, 2.9, -3.55), V3(-0.9, 4.3, -3.3)], u => 0.66 * (1 - 0.5 * u) * (1 + 0.55 * Math.pow(1 - u, 6)), 11, 40, 14, { pal: BARK, moss: 0.7, ridges: 6 });
  const tips = [];
  for (const [a, el, L, y0] of [[-2.3, 0.45, 3.0, 3.0], [-1.2, 0.6, 3.0, 3.6], [0.2, 0.5, 3.4, 3.4], [1.4, 0.42, 3.4, 3.1], [0.9, 0.85, 2.4, 4.1], [-1.9, 0.85, 2.2, 4.0], [-0.4, 0.3, 3.0, 4.2], [2.4, 0.3, 2.6, 2.7]]) {
    const b0 = V3(-1.0 + sin(a) * 0.2, y0, -3.5 + cos(a) * 0.2), d = V3(sin(a) * cos(el), sin(el), cos(a) * cos(el) * 0.6 + 0.45).normalize();
    const bp = [b0, b0.clone().addScaledVector(d, L * 0.4).add(V3(0, 0.25, 0)), b0.clone().addScaledVector(d, L * 0.75).add(V3(0, 0.2, 0)), b0.clone().addScaledVector(d, L).add(V3(0, -0.1, 0))];
    KIT.bough(A, bp, u => 0.22 * (1 - 0.8 * u), 20 + a * 3, 24, 8, { pal: BARK, moss: 0.5 });
    // twigs from the outer half
    for (const u of [0.55, 0.85]) { const p0 = new THREE.CatmullRomCurve3(bp).getPointAt(u), tw = V3(p0.x + (A.R() - 0.5) * 1.2, p0.y + 0.3 + A.R() * 0.5, p0.z + (A.R() - 0.3) * 0.9); KIT.bough(A, [p0, p0.clone().lerp(tw, 0.5).add(V3(0, 0.1, 0)), tw], v => 0.06 * (1 - 0.8 * v), 40 + u * 9 + a, 8, 5, { pal: BARK }); tips.push(tw); }
    tips.push(bp[2], bp[3]);
  }
  // leaf clumps on the branch tips and twigs: a dark leafy mass, oak leaves laid over its skin in green and gold
  for (const c of tips) for (let m = 0; m < 3; m++) {
    const cc = V3(c.x + (A.R() - 0.5) * 0.7, c.y + (A.R() - 0.2) * 0.5, c.z + (A.R() - 0.5) * 0.6), R = 0.36 + A.R() * 0.16, sd = A.R() * 9;
    const blob = new THREE.IcosahedronGeometry(1, 1), bp = blob.attributes.position;
    for (let i = 0; i < bp.count; i++) { const v = V3(bp.getX(i), bp.getY(i), bp.getZ(i)), k = 1 + 0.32 * n3(v.x * 2 + sd, v.y * 2, v.z * 2 + sd); bp.setXYZ(i, v.x * R * k, v.y * R * 0.72 * k, v.z * R * k); }
    blob.computeVertexNormals(); A.add(blob, v => mix('#14260c', '#3a5a16', 0.5 + 0.5 * (v.y / R)), 0.03, [cc.x, cc.y, cc.z]);
    for (let k = 0; k < 72; k++) {
      const u = A.R() * TAU, w = Math.acos(2 * A.R() - 1) * 0.85, n = V3(sin(w) * cos(u), cos(w), sin(w) * sin(u)), p = V3(cc.x + n.x * R * 1.02, cc.y + n.y * R * 0.74, cc.z + n.z * R * 1.02);
      const rnd = V3(A.R() - 0.5, A.R() - 0.5, A.R() - 0.5), d = n.clone().cross(rnd).normalize(), sv = n.clone().cross(d).normalize(), L = 0.15 + A.R() * 0.09, wd = L * 0.3;
      const col = mix(mix('#2a4a10', '#7a9a20', 0.35 + 0.5 * n.y + 0.2 * A.R()), '#d8a830', A.R() < 0.14 ? 0.75 : 0.05), lift = n.clone().multiplyScalar(0.02);
      const q0 = p.clone().add(lift), q1 = p.clone().addScaledVector(d, L * 0.45).addScaledVector(sv, wd).addScaledVector(n, 0.03), q2 = p.clone().addScaledVector(d, L).addScaledVector(n, 0.015), q3 = p.clone().addScaledVector(d, L * 0.45).addScaledVector(sv, -wd).addScaledVector(n, 0.03);
      A.soup.quad(q0, q1, q2, q3, col, 0.1);
    }
  }
  // roots: from the trunk round both sides of the dais, climbing over the steps and gripping the back pillars
  const rootSet = [];
  for (const sx of [-1, 1]) {
    // gripping the back pillars' bases
    rootSet.push([[V3(T0.x + sx * 0.45, 0.15, T0.z + 0.25), V3(T0.x * 0.5 + sx * 1.2, 0.18, -3.0), V3(sx * 2.0, 0.14, -2.1), V3(sx * 1.75, 0.33, -1.75), V3(sx * (PX + 0.28), 0.52, -PX - 0.1), V3(sx * (PX + 0.2), 0.75, -PX + 0.24)], 0.13]);
    // round the side and up over the steps, holding the dais' flank
    rootSet.push([[V3(T0.x + sx * 0.5, 0.12, T0.z + 0.35), V3(T0.x * 0.5 + sx * 1.6, 0.15, -2.8), V3(sx * 2.6, 0.12, -1.6), V3(sx * 2.85, 0.05, -0.6), V3(sx * 2.55, 0.2, 0.1), V3(sx * 2.2, 0.34, 0.45), V3(sx * 1.9, 0.36, 0.75)], 0.12]);
    // out along the ground towards the front
    rootSet.push([[V3(T0.x + sx * 0.4, 0.1, T0.z + 0.3), V3(T0.x * 0.5 + sx * 1.9, 0.12, -3.1), V3(sx * 3.1, 0.08, -2.0), V3(sx * 3.4, 0.0, -0.4), V3(sx * 3.3, -0.08, 1.2)], 0.1]);
    rootSet.push([[V3(T0.x + sx * 0.3, 0.1, T0.z - 0.1), V3(T0.x + sx * 1.4, 0.05, -4.3), V3(sx * 2.8, -0.05, -4.6)], 0.11]);
  }
  rootSet.forEach(([rp, th], i) => { const g = KIT.bough(A, rp, u => th * (1 - 0.72 * u) * (1 + 0.15 * sin(u * 19 + i)), 30 + i * 3, 48, 8, { pal: ['#2e2216', '#6e5638', '#94805c'], moss: 0.9 }); KIT.mossOn(A, g, 160, 0.03, 7 + i); });
  // ---------------------------------------------------------------- the forest floor
  A.sec('ground');
  for (let k = 0; k < 160; k++) { const a = A.R() * TAU, r = 2.8 + A.R() * 2.2, x = sin(a) * r, z = cos(a) * r; oakLeaf(A, x, 0.006, z, 0.08 + A.R() * 0.05, A.R() * TAU, 0, mix(pick(A, OAK), '#7a5a2a', A.R() * 0.6)); }
  for (const [a, r, s] of [[50, 3.2, 1.0], [-50, 3.3, 0.9], [100, 3.4, 1.1], [-105, 3.2, 1.0], [140, 3.0, 0.9], [-140, 3.1, 1.0], [20, 3.6, 0.7], [-20, 3.7, 0.8]]) KIT.fern(A, sin(a * DEG) * r, 0, cos(a * DEG) * r, s, '#3a5a2a');
  for (const [a, r] of [[75, 3.0], [-80, 3.1], [160, 2.9]]) KIT.glowcapCluster(A, sin(a * DEG) * r, 0, cos(a * DEG) * r, 4, 1.0, '#ffc070');
  for (const a of [28, -28, 68, -68]) lantern(A, sin(a * DEG) * 3.1, 0, cos(a * DEG) * 3.1, 1.15, BRASS);
  // fireflies in the dusk
  for (let k = 0; k < 46; k++) { const a = A.R() * TAU, r = 1.6 + A.R() * 3.0, y = 0.4 + A.R() * 3.4; A.add(new THREE.OctahedronGeometry(0.012 + A.R() * 0.008, 0), A.R() < 0.6 ? '#e8ff8a' : '#ffd870', 2.0, [sin(a) * r, y, cos(a) * r]); }
}
