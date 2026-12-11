// A05 · The Sun Shrine of the Mesas (Red Mesas). Fierce and grand: hot orange firelight from the cresset, teal glow
// from the turquoise inlay. The stone (bake/sunshrine.js): a three-tier red sandstone ziggurat with a turquoise mosaic
// star on every face, a fire plinth with copper suns, a great rayed sun stele behind it and two fire pillars. Here: a
// black iron cresset roaring on the summit with sparks flying, a hammered copper sun disc on the stele, fire bowls on the
// pillars, clay oil lamps on every step, painted pots, heaps of turquoise, feathered prayer staffs, a bowl of embers,
// red rocks and agaves.
import { KIT, P, V3, THREE, tube, lathe, ell, warp, TAU, DEG, GOLD, metalFn, mix, n3, sst, R2, pick } from '../dress/common.js';
const { sin, cos, PI, hypot, abs, max, min, pow, atan2, floor } = Math;

export const LOOK = {
  name: 'The Sun Shrine of the Mesas', land: 'Red Mesas', mood: 'Fierce and grand', seed: 53,
  pals: [
    { dark: '#4a1a10', light: '#d4825a', metal: '#3cc8b8', moss: '#8a6a3a', glow: '#5af0e0' },   // red sandstone, turquoise
    { dark: '#4a1a10', light: '#d4825a', metal: '#d47a3a', moss: '#8a6a3a', glow: '#ffa040' },   // red sandstone, copper
  ],
  glowGain: 0.9, self: 0.14,
  candle: { color: '#ff9a48', n: 6, dist: 5.5, k: 0.4 },
  lights: [
    { p: [0, 3.75, 0.15], c: '#ff6a1c', i: 3.4, d: 10, flick: 0.16 },   // the cresset
    { p: [0, 3.0, 2.1], c: '#ff8a3a', i: 2.1, d: 9, flick: 0.12 },      // its light thrown down the front
    { p: [-2.85, 2.25, 1.1], c: '#ff7a2a', i: 1.5, d: 5, flick: 0.18 }, // the pillar fires
    { p: [2.85, 2.25, 1.1], c: '#ff7a2a', i: 1.5, d: 5, flick: 0.18 },
    { p: [0, 0.7, 3.0], c: '#2ad8c8', i: 1.0, d: 5.5, flick: 0 },       // teal from the turquoise
  ],
  sky: { hemi: '#2a5a66', ground: '#3a160c', hemiI: 0.9, moon: '#7ac8d0', moonI: 1.2, fog: '#22100c', top: '#06030a', horizon: '#4a1c14', grass: '#8a3418', grass2: '#6a2814', dayGrass: '#b8643a', dayGrass2: '#d08a5a' },
  view: { target: [0, 2.0, 0], close: [18, 11, 10.6], far: [28, 16, 15.8], fov: 40 },
};

const IRONC = v => mix('#0c0808', '#3a2c28', 0.4 + 0.3 * n3(v.x * 40, v.y * 40, v.z * 40));
const COPPER = metalFn('#e08848', '#5a2410', 70), TURQ = ['#2ab8a8', '#5ae0cc', '#1a8a90'], CLAY = ['#8a3a1c', '#c8703a'];

// ------------------------------------------------------------------ fire
// a tongue of flame: a twisting teardrop. h tall, r wide at its belly
function tongue(A, x, y, z, h, r, lean = [0, 0], ph = 0, hot = 1) {
  const g = lathe([[0.0005, 0], [r * 0.7, h * 0.08], [r, h * 0.22], [r * 0.75, h * 0.5], [r * 0.35, h * 0.78], [0.0005, h]], 10, ph);
  warp(g, v => { const u = v.y / h; v.x += lean[0] * u * u + sin(u * 5 + ph) * r * 0.25 * u; v.z += lean[1] * u * u + cos(u * 4 + ph) * r * 0.25 * u; });
  A.add(g, v => { const u = max(0, v.y / h); return [u < 0.35 ? mix('#fff6d0', '#ffc040', u / 0.35) : mix('#ffa020', '#d8380c', (u - 0.35) / 0.65), -(1.5 + 0.8 * hot) * (1 - 0.35 * u)]; }, 0, [x, y, z]);
}
// a bed of embers in a round bowl of radius r at height y: glowing coals, some dark
function embers(A, x, y, z, r, n = 24, hot = 1) {
  for (let k = 0; k < n; k++) {
    const a = A.R() * TAU, d = r * Math.sqrt(A.R()), s = 0.025 + 0.03 * A.R(), hotc = A.R();
    A.add(KIT.rock(s, s * 0.7, s * 0.9, k + 7, 2.4, 0.25, 7, 5), v => [hotc < 0.25 ? '#1a0c08' : mix('#8a1808', '#ffa030', hotc * 0.8 + 0.2 * n3(v.x * 90, v.y * 90, v.z * 90)), hotc < 0.25 ? 0 : -(0.8 + 1.2 * hot * hotc)], 0, [x + cos(a) * d, y + s * 0.4 + (1 - d / r) * 0.04, z + sin(a) * d], [A.R() * 3, A.R() * 3, 0]);
  }
}
// sparks: little glowing motes rising in a plume from (x, y, z)
function sparks(A, x, y, z, n, H, spread) {
  for (let k = 0; k < n; k++) { const u = pow(A.R(), 0.7), a = A.R() * TAU, d = spread * u * (0.3 + 0.7 * A.R()); A.add(new THREE.OctahedronGeometry(0.008 + 0.01 * (1 - u) * A.R(), 0), mix('#ffe080', '#ff5a10', u), -2.2, [x + cos(a) * d, y + u * H, z + sin(a) * d], [0, 0, 0], [1, 1.8, 1]); }
}
// the cresset: a black iron fire basket on three curled legs, full of coals and a roaring fire
function cresset(A, x, y, z) {
  const yb = y + 0.34, yt = y + 0.68, rb = 0.14, rt = 0.42;
  for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + PI / 6; A.add(tube([V3(x + cos(a) * 0.3, y, z + sin(a) * 0.3), V3(x + cos(a) * 0.36, y + 0.1, z + sin(a) * 0.36), V3(x + cos(a) * 0.22, y + 0.24, z + sin(a) * 0.22), V3(x + cos(a) * rb, yb, z + sin(a) * rb)], u => 0.022 * (1 - 0.3 * u), 18, 6), IRONC, 0);
    A.add(new THREE.SphereGeometry(0.04, 8, 6), IRONC, 0, [x + cos(a) * 0.3, y + 0.02, z + sin(a) * 0.3], [0, 0, 0], [1, 0.6, 1]); }
  // the basket: rings and curved straps, spikes on the rim
  for (const [yy, r, t] of [[yb, rb, 0.02], [y + 0.52, 0.32, 0.014], [yt, rt, 0.024]]) A.add(new THREE.TorusGeometry(r, t, 6, 40), IRONC, 0, [x, yy, z], [PI / 2, 0, 0]);
  for (let k = 0; k < 14; k++) { const a = k / 14 * TAU, pts = []; for (let i = 0; i <= 6; i++) { const u = i / 6, r = rb + (rt - rb) * pow(u, 0.7) + 0.03 * sin(u * PI); pts.push(V3(x + cos(a + 0.25 * u) * r, yb + u * (yt - yb), z + sin(a + 0.25 * u) * r)); } A.add(tube(pts, 0.011, 12, 4), IRONC, 0); }
  for (let k = 0; k < 10; k++) { const a = k / 10 * TAU; A.add(new THREE.ConeGeometry(0.02, 0.1, 5), IRONC, 0, [x + cos(a) * rt, yt + 0.05, z + sin(a) * rt]); }
  // coals heaped in it, glowing through the straps
  A.add(lathe([[rb * 0.9, yb - y], [rt * 0.92, yt - y - 0.04], [rt * 0.6, yt - y + 0.04], [0.001, yt - y + 0.08]], 24), v => [mix('#7a1606', '#ff8a20', 0.5 + 0.5 * n3(v.x * 30, v.y * 30, v.z * 30)), -1.2], 0, [x, y, z]);
  embers(A, x, yt - 0.02, z, rt * 0.75, 30, 1);
  // the fire: a ring of tongues and a tall heart
  tongue(A, x, yt, z, 1.05, 0.15, [0.04, -0.02], 0.3, 1.2);
  for (let k = 0; k < 9; k++) { const a = k / 9 * TAU + A.R() * 0.4, d = 0.12 + 0.14 * A.R(), h = 0.45 + 0.45 * A.R(); tongue(A, x + cos(a) * d, yt - 0.02, z + sin(a) * d, h, 0.07 + 0.05 * A.R(), [cos(a) * 0.12, sin(a) * 0.12], k * 1.7, 0.8); }
  sparks(A, x, yt + 0.4, z, 50, 1.6, 0.6);
}
// a fire bowl on a pillar cap: a copper-rimmed iron bowl with coals and a few flames
function fireBowl(A, x, y, z) {
  A.add(lathe([[0.001, 0], [0.12, 0], [0.16, 0.04], [0.26, 0.14], [0.3, 0.2], [0.28, 0.21], [0.22, 0.15], [0.001, 0.1]], 28), IRONC, 0, [x, y, z]);
  A.add(new THREE.TorusGeometry(0.29, 0.016, 6, 36), COPPER, -0.5, [x, y + 0.205, z], [PI / 2, 0, 0]);
  embers(A, x, y + 0.14, z, 0.2, 14, 0.9);
  tongue(A, x, y + 0.15, z, 0.6, 0.1, [0.02, 0], 1.1, 1);
  for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; tongue(A, x + cos(a) * 0.1, y + 0.14, z + sin(a) * 0.1, 0.25 + 0.2 * A.R(), 0.05, [cos(a) * 0.06, sin(a) * 0.06], k * 2.1, 0.7); }
  sparks(A, x, y + 0.5, z, 14, 0.9, 0.3);
}
// a clay oil lamp: a little boat-shaped dish with a spout and a flame at its tip. yaw points the spout
function oilLamp(A, x, y, z, yaw = 0, s = 1) {
  const c = cos(yaw), sn = sin(yaw);
  A.add(warp(ell(0.045 * s, 0.022 * s, 0.035 * s, 12, 6), v => { if (v.y < 0) v.y *= 0.4; if (v.x > 0) { v.x *= 1 + 0.6 * sst(0, 0.045 * s, v.x); v.z *= 1 - 0.5 * sst(0, 0.045 * s, v.x); } }), v => mix(CLAY[0], CLAY[1], 0.5 + 0.5 * n3(v.x * 60, v.y * 60, v.z * 60) + (abs(v.y - 0.012 * s) < 0.004 * s ? -0.5 : 0)), 0, [x, y + 0.01 * s, z], [0, yaw, 0]);
  A.add(new THREE.CircleGeometry(0.022 * s, 10).rotateX(-PI / 2), '#2a1408', 0.1, [x, y + 0.03 * s, z]);
  const fx = x + c * 0.07 * s, fz = z - sn * 0.07 * s, fy = y + 0.028 * s;
  tongue(A, fx, fy, fz, 0.07 * s, 0.014 * s, [0, 0], x * 7, 0.6);
  A.flames.push(KIT.flameGeo(fx, fy, fz, 0.02));   // invisible: only so the altar hangs a lamp light here
}
// a painted pot (olla): cream slip with black and red bands, zigzags and steps
function paintedPot(A, x, y, z, s = 1, kind = 0) {
  const prof = (kind ? [[0.001, 0], [0.07, 0.004], [0.14, 0.06], [0.16, 0.13], [0.13, 0.2], [0.09, 0.23], [0.1, 0.26], [0.085, 0.262], [0.075, 0.22], [0.001, 0.2]] : [[0.001, 0], [0.06, 0.003], [0.15, 0.08], [0.17, 0.16], [0.14, 0.26], [0.08, 0.31], [0.085, 0.34], [0.07, 0.342], [0.065, 0.3], [0.001, 0.28]]).map(([r, h]) => [r * s, h * s]);
  const H = prof[prof.length - 4][1], ph = A.R() * 6;
  // resample the outside of the profile finely, so the painted bands have corners to sit on
  const outN = prof.length - 3, fine = [];
  for (let i = 0; i < outN - 1; i++) for (let k = 0; k < 6; k++) { const u = k / 6, [r0, h0] = prof[i], [r1, h1] = prof[i + 1]; fine.push([r0 + (r1 - r0) * u, h0 + (h1 - h0) * u]); }
  fine.push(...prof.slice(outN - 1));
  A.add(lathe(fine, 44), v => {
    const u = v.y / H, a = atan2(v.x, v.z) + ph, k = 7, slip = mix('#d8bc90', '#efdcb6', 0.5 + 0.5 * n3(v.x * 40, v.y * 40, v.z * 40));
    if (u > 0.93 || u < 0.12) return mix('#7a2c14', '#a8441c', 0.5 + 0.5 * n3(v.x * 50, v.y * 50, 2));
    if (abs(u - 0.32) < 0.014 || abs(u - 0.72) < 0.014 || abs(u - 0.9) < 0.01) return '#1a100c';
    if (u > 0.34 && u < 0.7) { const fr = ((a / TAU * k) % 1 + 1) % 1, uu = (u - 0.34) / 0.36, st = floor(fr * 4) / 3;   // stepped terraces, black, with a red heart
      if (abs(uu - (fr < 0.5 ? fr * 2 : 2 - fr * 2)) < 0.07) return '#1a100c'; if (uu < 0.5 * (fr < 0.5 ? fr * 2 : 2 - fr * 2) && abs(fr - 0.5) < 0.12) return kind ? '#b8481c' : '#9a2a16'; void st; }
    if (u > 0.74 && u < 0.88) { const fr = ((a / TAU * 20) % 1 + 1) % 1; if (fr < 0.18 && abs(u - 0.81) < 0.035) return '#1a100c'; }
    return slip;
  }, 0, [x, y, z], [0, 0, 0]);
}
// a heap of turquoise stones
function turquoise(A, x, y, z, n = 7, s = 1) {
  for (let k = 0; k < n; k++) { const a = A.R() * TAU, d = 0.07 * s * Math.sqrt(A.R()), r = (0.018 + 0.018 * A.R()) * s; A.add(warp(new THREE.IcosahedronGeometry(r, 1), v => { v.y *= 0.65; v.x *= 1 + 0.2 * n3(v.x * 90, v.y * 90, 1); }), v => [mix(pick(A, TURQ), '#1a2a20', 0.25 * sst(0.4, 0.8, abs(n3(v.x * 200, v.y * 200, v.z * 200)))), -0.45], 0, [x + cos(a) * d, y + r * 0.55 + (k > n / 2 ? r * 0.7 : 0), z + sin(a) * d]); }
}
// a feather hung from point p, dir down-ish, length L: a vane with a dark tip
function feather(A, p, L, yaw, tilt = 0.2, col = ['#f0e4cc', '#5a3a22']) {
  const g = new THREE.PlaneGeometry(0.06 * L / 0.22, L, 2, 6), q = g.attributes.position;
  for (let i = 0; i < q.count; i++) { const yy = q.getY(i), u = 0.5 - yy / L; q.setX(i, q.getX(i) * (1 - 0.55 * sst(0.55, 1, u)) * (0.4 + 0.6 * sst(0, 0.2, u))); q.setZ(i, 0.02 * sin(u * 3)); }
  g.translate(0, -L / 2, 0); g.computeVertexNormals();
  A.addThin(g, v => [v.y < -L * 0.78 ? col[1] : mix(col[0], '#c8b090', 0.4 + 0.4 * sin(v.y * 160)), 0], 0, [p.x, p.y, p.z], [tilt, yaw, 0]);
  A.add(KIT.wire([p, V3(p.x, p.y - L * 0.3, p.z)], 0.0018, '#e8d8b0', 0, 3, 3), null);
}
// a fan of feathers standing in a little clay foot with a turquoise bead
function featherFan(A, x, y, z, yaw = 0) {
  A.add(lathe([[0.001, 0], [0.035, 0], [0.04, 0.02], [0.025, 0.04], [0.001, 0.04]], 12), v => mix(CLAY[0], CLAY[1], 0.6), 0, [x, y, z]);
  A.add(new THREE.IcosahedronGeometry(0.016, 1), TURQ[1], -0.6, [x, y + 0.045, z + 0.02]);
  for (let k = 0; k < 3; k++) feather(A, V3(x, y + 0.03, z), 0.24 + 0.04 * (k === 1), yaw + (k - 1) * 0.5, PI - 0.25 * (k - 1) * (k - 1) - 0.12, k === 1 ? ['#f4ecd8', '#3a2418'] : ['#c8a070', '#2a1a10']);
}
// a prayer staff: a peeled pole wrapped in red cloth near the top, a turquoise bead, three feathers hanging
function prayerStaff(A, x, y, z, h = 1.7) {
  KIT.bough(A, [V3(x, y - 0.05, z), V3(x + 0.02, y + h * 0.5, z), V3(x, y + h, z + 0.01)], u => 0.024 * (1 - 0.35 * u), 11, 12, 5, { pal: ['#5a3a22', '#a07a52', '#c8a878'] });
  A.add(new THREE.CylinderGeometry(0.034, 0.034, 0.16, 10), v => (abs(v.y) < 0.02 ? '#e0b048' : '#a8201a'), 0.05, [x, y + h - 0.18, z + 0.008]);
  A.add(new THREE.IcosahedronGeometry(0.03, 1), TURQ[0], -0.6, [x, y + h + 0.02, z + 0.01]);
  for (let k = 0; k < 3; k++) { const a = k / 3 * TAU + 0.4; feather(A, V3(x + cos(a) * 0.045, y + h - 0.06, z + sin(a) * 0.045), 0.3 + 0.06 * k, -a + PI / 2, 0.25, k === 1 ? ['#3a2a22', '#f0e8d8'] : ['#f4ecd8', '#3a2418']); }
}
// an agave: stiff blue-green blades in a rosette
function agave(A, x, y, z, s = 1) {
  const n = 14;
  for (let k = 0; k < n; k++) { const a = k / n * TAU + A.R() * 0.3, up = 0.5 + 0.8 * (k % 3) / 2, L = (0.3 + 0.2 * A.R()) * s, w = 0.045 * s, ca = cos(a), sa = sin(a);
    const b = V3(x, y + 0.02, z), tip = V3(x + ca * L * cos(up), y + L * sin(up), z + sa * L * cos(up)), m = b.clone().lerp(tip, 0.4);
    A.soup.quad(b, V3(m.x - sa * w, m.y, m.z + ca * w), tip, V3(m.x + sa * w, m.y, m.z - ca * w), mix('#3a5a4a', '#7a9a80', A.R()), 0); }
}
export function dress(A, M) {
  const T = M.tiers;
  // ---------------------------------------------------------------- the summit: the cresset, the copper sun
  A.sec('summit');
  cresset(A, 0, M.plinth.y, 0);
  const S = M.sun, sz = S.z + 0.025;
  A.add(new THREE.CylinderGeometry(0.43, 0.43, 0.04, 56).rotateX(PI / 2), v => [mix('#5a2410', '#f09858', 0.5 + 0.3 * sin(hypot(v.x, v.y) * 90) + 0.15 * n3(v.x * 30, v.y * 30, 3)), -0.55], 0, [0, S.cy, sz]);
  for (const [r, t] of [[0.43, 0.02], [0.3, 0.012], [0.18, 0.01]]) A.add(new THREE.TorusGeometry(r, t, 6, 56), COPPER, -0.7, [0, S.cy, sz + 0.022]);
  A.add(KIT.star5(0.15, 0.03, 10, 0.5), v => [mix('#c86a30', '#ffc070', 0.5 + 0.5 * v.y / 0.15), -0.9], 0, [0, S.cy, sz + 0.03]);
  A.add(new THREE.IcosahedronGeometry(0.05, 2), TURQ[1], -1.2, [0, S.cy, sz + 0.05]);
  for (let k = 0; k < 16; k++) { const a = k / 16 * TAU, r0 = 0.32, r1 = k % 2 ? 0.4 : 0.42; A.add(KIT.wire([V3(sin(a) * r0, S.cy + cos(a) * r0, sz + 0.03), V3(sin(a) * r1, S.cy + cos(a) * r1, sz + 0.03)], 0.006, '#f0a060', -0.7, 2, 4), null); }
  // four oil lamps on the summit's corners and turquoise at the plinth's foot
  const hw2 = T[2].hw - 0.14;
  for (const [sx, sz2] of [[-1, 1], [1, 1], [-1, -1], [1, -1]]) oilLamp(A, sx * hw2, T[2].y, sz2 * hw2, atan2(-sz2, sx), 1.35);
  for (const sx of [-1, 1]) { turquoise(A, sx * 0.62, T[2].y, 0.55, 6, 0.9); paintedPot(A, sx * 0.62, T[2].y, -0.25, 0.85, 1); }

  // ---------------------------------------------------------------- the treads: oil lamps all round, pots, turquoise, feathers
  A.sec('steps');
  for (const i of [0, 1]) {
    const mid = (T[i].hw + T[i + 1].foot) / 2, y = T[i].y, n = i === 0 ? 6 : 4;
    for (let side = 0; side < 4; side++) {
      const yaw = side * PI / 2;
      for (let k = 0; k < n; k++) {
        const u = -mid + (k + 0.5) * 2 * mid / n, lx = u, lz = mid, x = lx * cos(yaw) + lz * sin(yaw), z = -lx * sin(yaw) + lz * cos(yaw);
        if (side === 0 && i === 0 && abs(u) < 0.35) continue;   // the bowl of embers sits there
        oilLamp(A, x, y, z, yaw - PI / 2, 1.35);
      }
    }
    // pots and turquoise at the front corners of each tread, feathers between
    for (const sx of [-1, 1]) {
      paintedPot(A, sx * (mid - 0.05), y, mid - 0.02, i === 0 ? 1.15 : 0.95, (i + (sx > 0 ? 1 : 0)) % 2);
      turquoise(A, sx * (mid - 0.32), y, mid + 0.04, 7, 1);
      featherFan(A, sx * (mid * 0.55), y, mid + 0.02, 0);
      paintedPot(A, sx * (mid - 0.02), y, -mid * 0.4, 0.85, 1);
    }
  }
  // the bowl of embers on the front of the lowest tread
  { const y = T[0].y, z = (T[0].hw + T[1].foot) / 2;
    A.add(lathe([[0.001, 0], [0.1, 0], [0.18, 0.05], [0.24, 0.12], [0.25, 0.15], [0.23, 0.15], [0.17, 0.08], [0.001, 0.07]], 30), v => mix(CLAY[0], '#d89060', 0.4 + 0.3 * n3(v.x * 40, v.y * 40, v.z * 40) + (abs(v.y - 0.12) < 0.012 ? 0.5 : 0)), 0, [0, y, z]);
    embers(A, 0, y + 0.09, z, 0.18, 18, 1.1); tongue(A, 0, y + 0.1, z, 0.22, 0.05, [0.01, 0], 2, 0.8); tongue(A, 0.06, y + 0.1, z + 0.03, 0.14, 0.035, [0.02, 0.01], 4, 0.7);
    A.flames.push(KIT.flameGeo(0, y + 0.12, z, 0.02)); sparks(A, 0, y + 0.25, z, 10, 0.6, 0.2); }

  // ---------------------------------------------------------------- the fire pillars
  A.sec('pillars');
  for (const [x, y, z] of M.pillars) { fireBowl(A, x, y, z); for (const s of [-1, 1]) oilLamp(A, x + s * 0.2, 0.34, z + 0.22, -PI / 2, 1); }

  // ---------------------------------------------------------------- the ground: staffs, pots, turquoise, rocks, agave
  A.sec('ground');
  const F = T[0].foot;
  for (const [x, z] of [[-1.3, F + 0.45], [1.3, F + 0.45], [-F - 0.5, -1.4], [F + 0.5, -1.4], [-F - 0.45, 0.2], [F + 0.45, 0.2]]) prayerStaff(A, x, 0, z, 1.55 + 0.3 * A.R());
  for (const [x, z, s, k] of [[-0.75, F + 0.35, 1.3, 0], [-0.5, F + 0.55, 0.9, 1], [0.85, F + 0.4, 1.2, 1], [-F - 0.4, 1.3, 1.25, 0], [F + 0.4, 1.4, 1.0, 1], [F + 0.35, -0.7, 1.3, 0]]) paintedPot(A, x, 0, z, s, k);
  for (const [x, z] of [[0.45, F + 0.5], [-1.0, F + 0.7], [-F - 0.7, 0.8], [F + 0.75, 0.75]]) turquoise(A, x, 0, z, 9, 1.4);
  P.TOUCH.turquoise(A, [[-F - 0.35, 0, -0.5], [F + 0.4, 0, -2.0]]);
  for (const [x, z] of [[0.2, F + 0.95], [-0.25, F + 1.0], [1.8, F + 0.8], [-1.9, F + 0.85]]) oilLamp(A, x, 0, z, -PI / 2, 1.1);
  for (let k = 0; k < 14; k++) { const a = (k * 26 + 8) * DEG, r = 3.6 + A.R() * 1.4; A.add(KIT.rock(0.14 + A.R() * 0.3, 0.1 + A.R() * 0.2, 0.12 + A.R() * 0.25, k + 9, 3, 0.18), v => mix('#4a1a10', '#b8583a', 0.4 + 0.3 * sin(v.y * 30) * 0.5 + 0.3 * n3(v.x * 6, v.y * 6, v.z * 6)), 0, [sin(a) * r, 0.03, cos(a) * r], [0, A.R() * 3, 0]); }
  for (const [a, r, s] of [[40, 3.5, 1.2], [-38, 3.7, 1.0], [75, 4.2, 1.4], [-80, 4.0, 1.3], [140, 3.9, 1.1], [-150, 4.2, 1.2], [110, 3.6, 0.9], [-115, 3.6, 1.0]]) agave(A, sin(a * DEG) * r, 0, cos(a * DEG) * r, s);
  for (let k = 0; k < 30; k++) { const a = A.R() * TAU, r = 3.2 + A.R() * 1.8; KIT.flower(A, sin(a) * r, 0, cos(a) * r, 0.05 + A.R() * 0.12, { col: pick(A, ['#f0a030', '#e85030', '#f8d070']), s: 0.8 + A.R() * 0.5 }); }
}
