// A04 · The Hourglass Reliquary (Glass Desert). Mysterious: golden lamplight, glowing amber sand, starlight on brass.
// The stone (bake/hourglass.js): a three-step sundial dais, a drum pedestal carved with hourglasses and eyes, two
// astrolabe stands and two leaning obelisks with sun holes. Here: the great brass hourglass with glowing sand falling
// through it, inside an armillary of brass rings; two big brass astrolabes; glass lamps on the steps and on tall
// stands; little piles of glowing sand; glass flasks of coloured light; a rolled star chart; a sun-bleached horned skull
// half buried in a drift; dunes, and shards of desert glass jutting from the sand.
import { KIT, V3, THREE, tube, lathe, ell, warp, TAU, DEG, GOLD, BRASS, metalFn, mix, n3, sst, R2, pick } from '../dress/common.js';
const { sin, cos, PI, hypot, abs, max, min, pow, atan2 } = Math;

export const LOOK = {
  name: 'The Hourglass Reliquary', land: 'Glass Desert', mood: 'Mysterious', seed: 41,
  pal: { dark: '#4a3220', light: '#eccb92', metal: '#e0b452', moss: '#b8995e', glow: '#ffd890' },
  glowGain: 0.9, self: 0.14,
  candle: { color: '#ffc070', n: 6, dist: 6, k: 0.4 },
  lights: [
    { p: [0, 2.0, 0.3], c: '#ff9a3a', i: 1.9, d: 4.5, flick: 0.04 },     // the glowing sand in the hourglass
    { p: [0.6, 4.6, 2.2], c: '#7c94ff', i: 1.1, d: 8, flick: 0 },       // starlight on brass
    { p: [-2.0, 2.95, -1.2], c: '#ffb050', i: 0.8, d: 3, flick: 0.08 }, // the sun holes in the obelisks
    { p: [2.0, 2.95, -1.2], c: '#ffb050', i: 0.8, d: 3, flick: 0.08 },
  ],
  sky: { hemi: '#34407a', ground: '#3a2a18', hemiI: 0.85, moon: '#94a6f4', moonI: 1.35, fog: '#161a34', top: '#02030a', horizon: '#232a52', grass: '#8a6a42', grass2: '#6a4e3a', dayGrass: '#d0aa6e', dayGrass2: '#e6cc96' },
  view: { target: [0, 1.75, 0], close: [16, 9, 8.6], far: [26, 15, 13.5], fov: 40 },
};

const SAND = ['#8a6a3e', '#d8b47a'], GLOWSAND = '#ffae3c', BR = metalFn(BRASS, '#5a3c12', 70), DARKBR = metalFn('#b8904a', '#3a2408', 50);
const GLASS = '#cfe8ff';

// ------------------------------------------------------------------ pieces
// a glass lamp: brass foot, a glowing glass globe, a short open chimney with its flame
function glassLamp(A, x, y, z, s = 1, col = '#ffcf78') {
  A.add(lathe([[0.001, 0], [0.05 * s, 0], [0.055 * s, 0.01 * s], [0.02 * s, 0.03 * s], [0.014 * s, 0.06 * s], [0.03 * s, 0.07 * s], [0.001, 0.07 * s]], 14), BR, -0.25, [x, y, z]);
  A.add(new THREE.SphereGeometry(0.055 * s, 14, 10), v => [mix('#d8701c', col, 0.5 + 5 * v.y / s), -1.55], 0, [x, y + 0.115 * s, z], [0, 0, 0], [1, 0.9, 1]);
  A.add(new THREE.TorusGeometry(0.056 * s, 0.006 * s, 5, 18), BR, -0.3, [x, y + 0.115 * s, z], [PI / 2, 0, 0]);
  A.add(lathe([[0.024 * s, 0], [0.026 * s, 0.008 * s], [0.02 * s, 0.03 * s], [0.023 * s, 0.036 * s]], 12), BR, -0.3, [x, y + 0.16 * s, z]);
  goldFlame(A, x, y + 0.19 * s, z, 1.35 * s);
}
// a golden flame (the game's candle flame burns lilac; lamp oil here burns gold): a glowing teardrop and a hot core.
// A tiny game flame sits inside it so the altar still hangs a candle light here.
function goldFlame(A, x, y, z, s = 1) {
  const k = 0.75 * s, g = lathe([[0.0005, 0], [0.012 * k, 0.01 * k], [0.016 * k, 0.028 * k], [0.011 * k, 0.05 * k], [0.0005, 0.085 * k]], 10);
  A.add(g, v => [mix('#fff2c8', '#ff9428', sst(0.01 * k, 0.07 * k, v.y)), -1.7], 0, [x, y, z]);
  A.add(new THREE.SphereGeometry(0.006 * k, 6, 4), '#ffffff', -2.4, [x, y + 0.02 * k, z]);
  A.flames.push(KIT.flameGeo(x, y + 0.01, z, 0.02));
}
// a tall brass lamp stand on the ground: tripod, pole, a big glass globe
function lampStand(A, x, y, z, h = 1.3) {
  for (let k = 0; k < 3; k++) { const a = k / 3 * TAU; A.add(tube([V3(x + cos(a) * 0.2, y, z + sin(a) * 0.2), V3(x + cos(a) * 0.1, y + 0.12, z + sin(a) * 0.1), V3(x, y + 0.26, z)], 0.012, 8, 5), DARKBR, -0.15); }
  A.add(new THREE.CylinderGeometry(0.014, 0.018, h - 0.2, 7), DARKBR, -0.15, [x, y + 0.2 + (h - 0.2) / 2, z]);
  glassLamp(A, x, y + h, z, 1.6, '#ffc868');
}
// a heap of glowing sand
function sandPile(A, x, y, z, r = 0.1, h = 0.06) {
  A.add(warp(lathe([[0.001, h], [r * 0.35, h * 0.82], [r * 0.75, h * 0.32], [r, 0]], 14), v => { const a = atan2(v.x, v.z); v.x *= 1 + 0.12 * sin(a * 3 + x * 9); v.z *= 1 + 0.12 * sin(a * 3 + x * 9); }), v => [mix('#9a4410', GLOWSAND, 0.3 + 0.7 * v.y / h + 0.2 * n3(v.x * 90, v.y * 90, v.z * 90)), -(0.4 + 0.5 * sst(0, h, v.y))], 0, [x, y, z]);
  for (let k = 0; k < 6; k++) { const a = A.R() * TAU, d = r * (0.9 + 0.6 * A.R()); A.add(new THREE.OctahedronGeometry(0.005, 0), '#ffd890', 1.4, [x + cos(a) * d, y + 0.003, z + sin(a) * d]); }
}
// a glass flask with coloured light inside. kind: 'round' (long neck), 'cone', 'vial'
function flask(A, x, y, z, kind, liq, s = 1) {
  let prof, lvl;
  if (kind === 'round') { prof = [[0.001, 0], [0.04, 0.005], [0.07, 0.04], [0.075, 0.075], [0.06, 0.12], [0.02, 0.15], [0.016, 0.26], [0.022, 0.27]]; lvl = 0.085; }
  else if (kind === 'cone') { prof = [[0.001, 0], [0.075, 0.002], [0.08, 0.015], [0.03, 0.13], [0.022, 0.18], [0.026, 0.19]]; lvl = 0.07; }
  else { prof = [[0.001, 0], [0.022, 0.003], [0.024, 0.02], [0.024, 0.2], [0.03, 0.21]]; lvl = 0.13; }
  prof = prof.map(([r, h]) => [r * s, h * s]); lvl *= s;
  A.add(lathe(prof, 16), v => (v.y < lvl ? [mix(liq, '#ffffff', 0.15 + 0.3 * sst(lvl * 0.6, lvl, v.y)), 0.95] : [mix('#2a3e4a', GLASS, 0.35), 0.12]), 0, [x, y, z]);
  const top = prof[prof.length - 1];
  A.add(new THREE.CylinderGeometry(top[0] * 0.85, top[0] * 0.75, 0.03 * s, 8), '#6a4428', 0, [x, y + top[1] + 0.01 * s, z]);
  // a glassy highlight down its front
  A.add(KIT.wire(prof.slice(2, -1).map(([r, h]) => V3(x + r * 0.5 + 0.002, y + h, z + r * 0.86 + 0.002)), 0.0025 * s, GLASS, 0.6, 12, 3), null);
}
// a rolled star chart lying on a surface: two rolls and the open middle, dark blue with stars and gold lines
function starChart(A, x, y, z, yaw = 0) {
  const W = 0.3, Lo = 0.26, rr = 0.026, c = cos(yaw), s = sin(yaw), P = (u, v, h = 0) => V3(x + u * c + v * s, y + h, z - u * s + v * c);
  for (const sv of [-1, 1]) {
    const p = P(0, sv * (Lo / 2 + rr * 0.7), rr);
    A.add(new THREE.CylinderGeometry(rr, rr, W, 16), v => mix('#c8b080', '#efe0bc', 0.5 + 0.5 * sin(atan2(v.x, v.z) * 3)), 0.06, [p.x, p.y, p.z], [0, yaw, PI / 2]);
    for (const su of [-1, 1]) { const e = P(su * (W / 2 + 0.01), sv * (Lo / 2 + rr * 0.7), rr); A.add(new THREE.CylinderGeometry(0.012, 0.012, 0.03, 8), BR, -0.3, [e.x, e.y, e.z], [0, yaw, PI / 2]); A.add(new THREE.SphereGeometry(0.014, 8, 6), BR, -0.3, [e.x + su * c * 0.02, e.y, e.z - su * s * 0.02]); }
  }
  const g = new THREE.PlaneGeometry(W * 0.96, Lo, 8, 6).rotateX(-PI / 2);
  A.addThin(g, v => [mix('#0e1638', '#1e2c62', 0.5 + 0.5 * n3(v.x * 20, 0, v.z * 20)), 0.12], 0, [x, y + 0.004, z], [0, yaw, 0]);
  const R = A.R, st = [];
  for (let k = 0; k < 26; k++) { const u = (R() - 0.5) * W * 0.85, v = (R() - 0.5) * Lo * 0.85, p = P(u, v, 0.007); st.push(p); A.add(new THREE.OctahedronGeometry(0.003 + 0.004 * R(), 0), '#f4f0ff', 1.6, [p.x, p.y, p.z]); }
  for (const ch of [[0, 3, 7, 11], [2, 5, 9], [14, 17, 20, 23]]) A.add(KIT.wire(ch.map(i => st[i]), 0.0012, '#e0b452', 0.9, ch.length * 3, 3), null);
  const cc = P(0.06, 0.02, 0.006); A.add(new THREE.TorusGeometry(0.06, 0.0015, 3, 32), '#e0b452', 0.9, [cc.x, cc.y, cc.z], [PI / 2, 0, 0]);
}
// a big brass astrolabe on a stand at (x, y, z), its face turned by yaw
function astrolabe(A, x, y, z, yaw, s = 1) {
  const R0 = 0.27 * s, cy = y + 0.36 * s + R0, c = cos(yaw), sn = sin(yaw), F = (u, v, w = 0) => [x + u * c + w * sn, cy + v, z - u * sn + w * c];
  // the stand: three feet, a turned post, a forked cradle
  A.add(lathe([[0.001, 0], [0.12 * s, 0], [0.13 * s, 0.02 * s], [0.06 * s, 0.05 * s], [0.03 * s, 0.09 * s], [0.025 * s, 0.3 * s], [0.04 * s, 0.33 * s], [0.02 * s, 0.36 * s], [0.001, 0.36 * s]], 18), DARKBR, -0.2, [x, y, z]);
  // the mater: a deep plate with a raised rim, the limb ticked
  A.add(new THREE.CylinderGeometry(R0, R0, 0.03 * s, 40).rotateX(PI / 2), v => mix('#4a3010', '#a07a38', 0.5 + 0.3 * n3(v.x * 30, v.y * 30, v.z * 30)), -0.2, F(0, 0, -0.005), [0, yaw, 0]);
  A.add(new THREE.TorusGeometry(R0, 0.014 * s, 8, 64), BR, -0.45, F(0, 0, 0.012), [0, yaw, 0]);
  A.add(new THREE.TorusGeometry(R0 * 0.82, 0.006 * s, 6, 56), BR, -0.4, F(0, 0, 0.014), [0, yaw, 0]);
  for (let k = 0; k < 36; k++) { const a = k / 36 * TAU, r = R0 * 0.9, p = F(sin(a) * r, cos(a) * r, 0.015); A.add(new THREE.BoxGeometry(0.004 * s, k % 3 ? 0.02 * s : 0.035 * s, 0.004), '#ffe6a8', -0.7, p, [0, yaw, -a]); }
  // the rete: an off-centre ecliptic ring, a tropic circle and ten star pointers, all glowing a little
  A.add(new THREE.TorusGeometry(R0 * 0.5, 0.005 * s, 5, 40), BR, -0.6, F(0, R0 * 0.18, 0.022), [0, yaw, 0]);
  A.add(new THREE.TorusGeometry(R0 * 0.3, 0.004 * s, 5, 32), BR, -0.5, F(0, 0, 0.022), [0, yaw, 0]);
  for (let k = 0; k < 10; k++) { const a = k / 10 * TAU + 0.3, r = R0 * (0.45 + 0.3 * ((k * 7) % 3) / 2), p0 = F(sin(a) * r * 0.55, cos(a) * r * 0.55, 0.024), p1 = F(sin(a) * r, cos(a) * r, 0.024);
    A.add(KIT.wire([V3(...p0), V3(...p1)], 0.003 * s, BRASS, -0.5, 2, 3), null); A.add(new THREE.OctahedronGeometry(0.009 * s, 0), '#cfe0ff', 1.3, p1); }
  // the rule (alidade) across the face, and the throne and ring at the top
  A.add(new THREE.BoxGeometry(R0 * 1.9, 0.016 * s, 0.006 * s), BR, -0.5, F(0, 0, 0.03), [0, yaw, 0.6]);
  A.add(new THREE.SphereGeometry(0.014 * s, 10, 8), GOLD, -0.6, F(0, 0, 0.034));
  A.add(new THREE.BoxGeometry(0.06 * s, 0.05 * s, 0.03 * s), BR, -0.3, F(0, R0 + 0.02 * s, 0), [0, yaw, 0]);
  A.add(new THREE.TorusGeometry(0.035 * s, 0.007 * s, 6, 20), BR, -0.35, F(0, R0 + 0.075 * s, 0), [0, yaw + PI / 2, 0]);
  // the fork that holds it
  for (const su of [-1, 1]) A.add(tube([V3(x, y + 0.34 * s, z), V3(...F(su * R0 * 0.6, -R0 * 0.85, -0.03)), V3(...F(su * (R0 + 0.025), -R0 * 0.2, -0.01)), V3(...F(su * (R0 + 0.02), 0, -0.01))], 0.008 * s, 14, 5), DARKBR, -0.2);
}

// ------------------------------------------------------------------ the great hourglass in its armillary
const HG = { y0: 1.52, y1: 2.98, neck: 0.03 };
const bulbR = d => { const P = [[0, 0.03], [0.07, 0.05], [0.18, 0.15], [0.32, 0.26], [0.48, 0.33], [0.64, 0.345], [0.8, 0.3], [0.92, 0.21], [1, 0.14]]; for (let i = 1; i < P.length; i++) if (d <= P[i][0]) { const u = (d - P[i - 1][0]) / (P[i][0] - P[i - 1][0]); return P[i - 1][1] + (P[i][1] - P[i - 1][1]) * (u * u * (3 - 2 * u)); } return 0.14; };
function hourglass(A, M, camAz) {
  const yc = (HG.y0 + HG.y1) / 2, hh = (HG.y1 - HG.y0) / 2, y0 = M.capY;
  // base and top plates, turned and moulded
  A.add(lathe([[0.001, 0], [0.58, 0], [0.6, 0.025], [0.55, 0.04], [0.52, 0.07], [0.5, 0.1], [0.4, 0.12], [0.001, 0.12]], 48), BR, -0.3, [0, y0, 0]);
  A.add(lathe([[0.001, 0], [0.4, 0], [0.5, 0.02], [0.52, 0.05], [0.55, 0.08], [0.6, 0.095], [0.58, 0.12], [0.001, 0.12]], 48), BR, -0.3, [0, HG.y1, 0]);
  for (const yy of [y0 + 0.03, HG.y1 + 0.09]) for (let k = 0; k < 20; k++) { const a = k / 20 * TAU; A.add(new THREE.OctahedronGeometry(0.014, 0), GOLD, -0.9, [sin(a) * 0.575, yy, cos(a) * 0.575]); }
  // five twisted columns with a knop half way
  for (let k = 0; k < 5; k++) {
    const a = k / 5 * TAU + 18 * DEG, r = 0.47, pts = [];
    for (let i = 0; i <= 16; i++) { const t = i / 16, w = 0.012 * sin(t * PI * 6); pts.push(V3(sin(a) * r + cos(a) * w, HG.y0 - 0.01 + t * (HG.y1 - HG.y0 + 0.02), cos(a) * r - sin(a) * w)); }
    A.add(tube(pts, u => 0.022 + 0.008 * sst(0.85, 1, abs(u - 0.5) * 2), 48, 7), BR, -0.3);
    A.add(new THREE.SphereGeometry(0.04, 12, 8), BR, -0.35, [sin(a) * r, yc, cos(a) * r], [0, 0, 0], [1, 1.4, 1]);
    for (const sy of [-1, 1]) A.add(new THREE.CylinderGeometry(0.03, 0.036, 0.04, 10), BR, -0.3, [sin(a) * r, yc + sy * (hh - 0.02), cos(a) * r]);
  }
  // a crown on the top plate: ten-pointed gold star upright, a small orb, ten little spikes
  A.add(lathe([[0.001, 0], [0.16, 0], [0.12, 0.05], [0.05, 0.1], [0.035, 0.2], [0.001, 0.2]], 24), BR, -0.3, [0, HG.y1 + 0.12, 0]);
  A.add(KIT.star5(0.15, 0.03, 10, 0.5), GOLD, -1.0, [0, HG.y1 + 0.47, 0], [0, camAz, 0]);
  A.add(new THREE.SphereGeometry(0.035, 12, 8), '#fff0c0', 1.4, [0, HG.y1 + 0.47, 0]);
  // the glass: a dark smoky back half (so the sand shows against it) and pale glints on the front
  const prof = []; for (let i = 0; i <= 40; i++) { const u = i / 40, y = HG.y0 + u * (HG.y1 - HG.y0), d = abs(y - yc) / hh; prof.push([bulbR(d), y]); }
  const back = lathe(prof, 28, camAz + PI / 2 + 0.1, PI - 0.2);
  A.addThin(back, v => { const d = abs(v.y - yc) / hh; return [mix('#10263a', '#3a6a80', 0.25 + 0.6 * sst(0.1, 0.7, d)), 0.22]; }, 0);
  for (let k = 0; k < 9; k++) {
    const a = camAz - 1.25 + k * 2.5 / 8, pts = prof.filter((_, i) => i % 2 === 0).map(([r, y]) => V3(sin(a) * (r + 0.004), y, cos(a) * (r + 0.004)));
    A.add(KIT.wire(pts, k === 3 || k === 4 ? 0.004 : 0.002, GLASS, k === 3 || k === 4 ? 0.9 : 0.35, 40, 3), null);
  }
  for (const yy of [yc - hh * 0.6, yc + hh * 0.6]) A.add(new THREE.TorusGeometry(bulbR(0.6) + 0.004, 0.0025, 4, 48), GLASS, 0.3, [0, yy, 0], [PI / 2, 0, 0]);
  // the sand above: a dimpled funnel, half the bulb full
  const lvlD = 0.5, lvl = yc + lvlD * hh, up = [[0.001, yc + 0.035]];
  for (let i = 1; i <= 8; i++) { const r = (bulbR(lvlD) - 0.008) * i / 8; up.push([r, yc + 0.035 + (lvl - yc - 0.035) * pow(i / 8, 0.55)]); }
  for (let i = 8; i >= 0; i--) { const d = lvlD * i / 8; up.push([bulbR(d) - 0.008, yc + d * hh]); }
  A.addThin(lathe(up, 32), v => [mix('#a8400c', '#ffa83a', 0.25 + 0.75 * sst(yc, lvl, v.y) + 0.15 * n3(v.x * 80, v.y * 80, v.z * 80)), -(0.45 + 0.35 * sst(lvl - 0.08, lvl, v.y))], 0);
  // the sand below: a heap
  const yb = HG.y0, pk = yb + 0.36, lo = [[0.001, pk]];
  for (let i = 1; i <= 10; i++) { const u = i / 10, d = (yc - (pk - (pk - yb - 0.05) * pow(u, 0.75))) / hh, r = (bulbR(min(1, d)) - 0.008) * u; lo.push([r, pk - (pk - yb - 0.05) * pow(u, 0.75)]); }
  lo.push([bulbR(0.98) - 0.008, yb + 0.012], [0.001, yb + 0.012]);
  A.addThin(lathe(lo, 32), v => [mix('#9a380a', '#ffa83a', 0.25 + 0.75 * sst(yb, pk, v.y) + 0.15 * n3(v.x * 80, v.y * 80, v.z * 80)), -(0.45 + 0.45 * sst(pk - 0.15, pk, v.y))], 0);
  // the falling thread of sand, and a few grains in the air
  A.add(new THREE.CylinderGeometry(0.0055, 0.004, yc + 0.035 - pk, 8), '#ffe0a0', 2.6, [0, (yc + pk) / 2, 0]);
  for (let k = 0; k < 14; k++) A.add(new THREE.OctahedronGeometry(0.004, 0), '#ffe8b0', 2.2, [(A.R() - 0.5) * 0.02, pk + A.R() * (yc - pk), (A.R() - 0.5) * 0.02]);
  // a glow of sand round the neck
  A.add(new THREE.SphereGeometry(0.028, 12, 8), '#ffc060', -1.3, [0, yc, 0], [0, 0, 0], [1, 0.8, 1]);
  return { yc };
}
function armillary(A, yc, yaw) {
  const C = [0, yc, 0], R = 0.84;
  // two meridian rings standing upright, a horizon ring, the turning ecliptic with its zodiac stars
  A.add(new THREE.TorusGeometry(R, 0.022, 8, 120), BR, -0.4, C, [0, yaw, 0]);
  A.add(new THREE.TorusGeometry(R - 0.03, 0.014, 6, 110), BR, -0.35, C, [0, yaw + PI / 2, 0]);
  A.add(new THREE.TorusGeometry(R + 0.02, 0.026, 8, 120), BR, -0.4, C, [PI / 2, 0, 0]);
  for (let k = 0; k < 40; k++) { const a = k / 40 * TAU; A.add(new THREE.BoxGeometry(0.008, 0.01, k % 4 ? 0.04 : 0.08), '#ffe6a8', -0.8, [sin(a) * (R + 0.05), yc + 0.026, cos(a) * (R + 0.05)], [0, a, 0]); }
  KIT.movingPart(A, C, { axis: 'y', speed: 0.12 }, () => {
    A.add(new THREE.TorusGeometry(R - 0.07, 0.03, 6, 110), v => [mix('#8a6a2a', '#f0cc78', 0.5 + 0.4 * sin(atan2(v.x, v.z) * 24)), -0.6], 0, C, [PI / 2 - 0.41, yaw, 0]);
    for (let k = 0; k < 12; k++) { const a = k / 12 * TAU, p = V3(cos(a) * (R - 0.07), 0, sin(a) * (R - 0.07)).applyAxisAngle(V3(1, 0, 0), -0.41).applyAxisAngle(V3(0, 1, 0), yaw); A.add(KIT.star5(0.028, 0.008, 5, 0.45), '#fff0c8', 1.4, [C[0] + p.x, C[1] + p.y, C[2] + p.z], [0, a, 0]); }
    // a tiny sun riding the ecliptic
    const p = V3(cos(1.1) * (R - 0.07), 0, sin(1.1) * (R - 0.07)).applyAxisAngle(V3(1, 0, 0), -0.41).applyAxisAngle(V3(0, 1, 0), yaw); A.add(new THREE.IcosahedronGeometry(0.045, 2), '#ffcf6a', 1.6, [p.x, yc + p.y, p.z]);
  });
  // two tropic rings, thin
  for (const sy of [-1, 1]) A.add(new THREE.TorusGeometry(R * 0.92, 0.008, 5, 96), BR, -0.3, [0, yc + sy * R * 0.39, 0], [PI / 2, 0, 0]);
  // arms from the base plate to the horizon ring
  for (let k = 0; k < 4; k++) { const a = k / 4 * TAU + PI / 4; A.add(tube([V3(sin(a) * 0.5, 1.5, cos(a) * 0.5), V3(sin(a) * 0.72, 1.62, cos(a) * 0.72), V3(sin(a) * 0.84, 1.95, cos(a) * 0.84), V3(sin(a) * (R + 0.02), yc, cos(a) * (R + 0.02))], 0.016, 24, 6), DARKBR, -0.2); }
  // the pole through the top, with a star finial
  A.add(new THREE.CylinderGeometry(0.01, 0.01, 0.2, 6), BR, -0.3, [0, yc + R + 0.08, 0]);
}

// ------------------------------------------------------------------ the sand: dunes and drifts, glass shards
function dune(A, x, z, rx, rz, h, yaw = 0, y = 0) {
  const NR = 10, NA = 32, pos = [], idx = [], sd = x * 3.1 + z * 1.7;
  for (let i = 0; i <= NR; i++) for (let j = 0; j < NA; j++) {
    const q = i / NR, a = j / NA * TAU, wob = 1 + 0.16 * sin(a * 3 + sd) + 0.08 * sin(a * 5 + sd * 2), px = cos(a) * q * rx * wob, pz = sin(a) * q * rz * wob;
    const crest = 1 + 0.35 * sst(-0.2, 0.9, cos(a - 0.6)) * (1 - q);   // one side steeper, like a wind-built drift
    pos.push(px, i === NR ? -0.01 : h * pow(1 - q * q, 1.6) * crest * (1 + 0.15 * n3(px * 2 + sd, 0, pz * 2)), pz);
  }
  for (let i = 0; i < NR; i++) for (let j = 0; j < NA; j++) { const a = i * NA + j, b = i * NA + (j + 1) % NA, c = a + NA, d = b + NA; if (i === 0) { idx.push(a, d, c); } else idx.push(a, b, c, b, d, c); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  A.add(g.toNonIndexed(), v => mix(SAND[0], SAND[1], 0.5 + 0.22 * sin((v.x * 0.7 + v.z) * 24 + 3 * n3(v.x * 2, 0, v.z * 2)) * sst(0, 0.06, v.y) + 0.22 * n3(v.x * 3 + sd, v.y * 3, v.z * 3)), 0, [x, y, z], [0, yaw, 0]);
}
function shards(A, x, y, z, n = 5, s = 1, cols = ['#9ef0d8', '#b8d8ff', '#e8fff4']) {
  for (let k = 0; k < n; k++) {
    const h = (0.18 + A.R() * 0.42) * s * (k === 0 ? 1.5 : 1), a = A.R() * TAU, d = k === 0 ? 0 : 0.05 + A.R() * 0.12 * s;
    const g = warp(new THREE.OctahedronGeometry(1, 0), v => { v.x *= 0.05 * s * (1 + 0.4 * A.R()); v.z *= 0.04 * s; v.y = v.y > 0 ? v.y * h : v.y * 0.05; });
    const c = pick(A, cols); A.add(g, v => [mix('#2a5a5a', c, 0.35 + 0.65 * sst(0, h, v.y)), -0.55], 0, [x + cos(a) * d, y, z + sin(a) * d], [(A.R() - 0.5) * 0.7, A.R() * 3, (A.R() - 0.5) * 0.7]);
  }
}

export function dress(A, M) {
  const fl = M.floorY, camAz = 18 * DEG;
  // ---------------------------------------------------------------- the hourglass and its armillary
  A.sec('hourglass');
  const { yc } = hourglass(A, M, camAz);
  armillary(A, yc, 30 * DEG);
  // motes of glowing sand and star-dust drifting round the armillary in a slow spiral
  for (let k = 0; k < 70; k++) { const u = k / 70, a = u * TAU * 3.2 + A.R() * 0.4, r = 1.0 + 0.5 * A.R() + 0.3 * sin(u * 9), y = 1.5 + u * 2.1 + (A.R() - 0.5) * 0.2;
    A.add(new THREE.OctahedronGeometry(0.006 + 0.008 * A.R(), 0), A.R() < 0.65 ? '#ffc870' : '#c8d8ff', -(1.2 + A.R()), [sin(a) * r, y, cos(a) * r]); }

  // ---------------------------------------------------------------- the astrolabes on their stands
  A.sec('astrolabes');
  for (const [x, y, z] of M.stands) { astrolabe(A, x, y, z, -Math.sign(x) * 24 * DEG, 1.05); for (let k = 0; k < 3; k++) { const a = k * 2.1 + 0.4; glassLamp(A, x + cos(a) * 0.24, y, z + sin(a) * 0.24 + 0.02, 0.7); } }

  // ---------------------------------------------------------------- the top step: flasks, star chart, sand piles, lamps
  A.sec('floor');
  const ap = M.steps[2].ap;
  flask(A, -0.62, fl, 0.92, 'round', '#3ee0c8', 1.15); flask(A, -0.42, fl, 1.08, 'cone', '#ffb040', 1.0); flask(A, -0.78, fl, 1.1, 'vial', '#b070ff', 1.0); flask(A, -0.3, fl, 0.86, 'vial', '#ff6a4a', 0.8);
  starChart(A, 0.5, fl, 0.98, -0.35);
  sandPile(A, 0.05, fl, 1.08, 0.14, 0.07); sandPile(A, 0.92, fl, 0.68, 0.1, 0.05); sandPile(A, -0.98, fl, 0.55, 0.09, 0.05); sandPile(A, 0.2, fl, 1.3, 0.06, 0.03);
  for (const [x, z] of [[-0.18, 1.2], [0.86, 1.0], [-1.0, 0.95], [1.12, -0.5], [-1.12, -0.5], [0.6, -1.1], [-0.6, -1.1]]) glassLamp(A, x, fl, z, 1.0);
  // a trail of glowing sand spilling from the pedestal's foot down the front steps
  for (let k = 0; k < 18; k++) { const t = k / 17, z = 0.9 + t * 1.5, y = z < ap ? fl : z < M.steps[1].ap ? M.steps[1].y : M.steps[0].y; if (abs(z - ap) < 0.06 || abs(z - M.steps[1].ap) < 0.06) continue; sandPile(A, 0.12 + 0.08 * sin(t * 7), y, z, 0.035 + 0.02 * A.R(), 0.012); }

  // ---------------------------------------------------------------- the lower steps: lamps and sand
  A.sec('steps');
  for (let k = -6; k <= 6; k++) { if (abs(k) < 1) continue; const a = k * 15 * DEG + (A.R() - 0.5) * 0.06, r = (M.steps[0].ap + M.steps[1].ap) / 2 + 0.02; if (k % 3 === 0) sandPile(A, sin(a) * r, M.steps[0].y, cos(a) * r, 0.08, 0.04); else glassLamp(A, sin(a) * r, M.steps[0].y, cos(a) * r, 0.9); }
  for (let k = -3; k <= 3; k++) { if (k === 0) continue; const a = k * 24 * DEG, r = (M.steps[1].ap + M.steps[2].ap) / 2 + 0.02; if (abs(k) === 2) glassLamp(A, sin(a) * r, M.steps[1].y, cos(a) * r, 0.85); else sandPile(A, sin(a) * r, M.steps[1].y, cos(a) * r, 0.06, 0.03); }

  // ---------------------------------------------------------------- the obelisks: an orb of sand-light in each sun hole
  A.sec('obelisks');
  for (const O of M.obelisks) {
    const [x, y, z] = O.hole; A.add(new THREE.IcosahedronGeometry(0.075, 2), '#ffc060', 1.8, [x, y, z]);
    A.add(new THREE.TorusGeometry(0.1, 0.008, 6, 32), BR, -0.6, [x, y, z], [0, O.yaw, 0]);
    dune(A, O.base[0], O.base[2] + 0.1, 0.95, 0.75, 0.32, O.yaw);
  }

  // ---------------------------------------------------------------- the ground: dunes, the skull, shards, lamp stands
  A.sec('ground');
  dune(A, -2.6, -0.2, 1.1, 0.8, 0.3, 0.4); dune(A, 2.9, 0.5, 0.9, 0.7, 0.22, -0.3); dune(A, 0.4, -2.9, 1.6, 0.7, 0.28, 0.1); dune(A, -1.6, 2.6, 0.9, 0.6, 0.16, 0.6);
  // the horned skull, sun-bleached, half buried in a drift by the front left
  dune(A, -2.1, 1.85, 0.7, 0.55, 0.2, 0.5);
  KIT.placeSkull(A, -2.08, 0.1, 1.82, 0.9, 0.75);
  dune(A, -2.14, 1.66, 0.34, 0.26, 0.1, 0.3, 0.06);
  for (const [a, r, n, s] of [[-58, 3.3, 7, 1.4], [62, 3.6, 6, 1.2], [128, 3.4, 5, 1.6], [-130, 3.2, 6, 1.3], [-20, 3.9, 4, 0.9], [25, 3.5, 3, 0.8], [170, 3.8, 6, 1.5], [95, 3.0, 4, 1.0], [-95, 3.1, 4, 1.1]]) shards(A, sin(a * DEG) * r, 0, cos(a * DEG) * r, n, s);
  for (const a of [68, -68, 135, -135]) lampStand(A, sin(a * DEG) * 3.2, 0, cos(a * DEG) * 3.2, 1.4);
  for (let k = 0; k < 9; k++) { const a = (k * 40 + 15) * DEG, r = 2.8 + A.R() * 1.1; A.add(KIT.rock(0.12 + A.R() * 0.14, 0.07 + A.R() * 0.08, 0.1 + A.R() * 0.12, k + 3), v => mix('#5a4428', '#b8945e', 0.4 + 0.4 * n3(v.x * 8, v.y * 8, v.z * 8)), 0, [sin(a) * r, 0.02, cos(a) * r], [0, A.R() * 3, 0]); }
  // small desert flowers in the sand
  for (let k = 0; k < 26; k++) { const a = A.R() * TAU, r = 2.75 + A.R() * 1.4; KIT.flower(A, sin(a) * r, 0, cos(a) * r, 0.05 + A.R() * 0.1, { col: pick(A, ['#f8e070', '#f09040', '#ffffff']), s: 0.8 + A.R() * 0.4 }); }
}
