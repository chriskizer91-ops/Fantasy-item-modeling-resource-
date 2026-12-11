// A02 · The Moonmere Mirror (Mirrormere). Dreamy: cool silver-blue moonlight, the water glowing with stars, pale mist.
// The stone (bake/mirror.js): three ten-sided steps, a ten-sided pedestal, a wide round basin whose wall carries the
// moon's ten phases in silver, and ten slender spiral-fluted columns round it. Here: the still water full of stars,
// white water lilies and lily pads, white candles floating on the water, silver crescent knives laid on the rim, a
// silver ewer and bowl of pearls, pearls strung over the rim, silver crescent moons on the columns with silver chains
// and moonstone drops swung between them, white candles on the steps, a low mist, and still lily pools round about.
import { KIT, P, V3, THREE, tube, lathe, ell, TAU, DEG, WAX, SILVER, mix, metalFn, candleCluster, dishCandle, floatCandle, flowerRing, hangingOrb, lantern, R2, pick } from '../dress/common.js';
const { sin, cos, PI, hypot, atan2, sqrt, abs, max, min } = Math;

const SILV = '#dfe6f0', SILV_LO = '#5a6478', PEARL = '#f2f0f6', PAD = ['#1e4a3a', '#4a7a52'];
const silver = metalFn(SILV, SILV_LO, 70);

export const LOOK = {
  name: 'The Moonmere Mirror', land: 'Mirrormere', mood: 'Dreamy', seed: 23,
  pal: { dark: '#1c3a3a', light: '#a4ccc6', metal: '#e4ecf6', moss: '#587a62', glow: '#a8d4ff' },
  glowGain: 0.9, self: 0.22,
  candle: { color: '#d6e4ff', n: 5, dist: 6, k: 0.38 },
  lights: [
    { p: [0, 1.75, 0], c: '#78b4ff', i: 1.6, d: 4.5 },            // the water's star-glow
    { p: [0, 3.1, 0.2], c: '#c8dcff', i: 0.8, d: 6, flick: 0.08 },  // the moonstone drops on the chains
  ],
  sky: { hemi: '#4a66a6', ground: '#16222c', moon: '#d4e4ff', fog: '#3e5a7c', top: '#040816', horizon: '#3a5a80', grass: '#1c3230', grass2: '#26444a', dayGrass: '#4a7a5a', dayGrass2: '#6a9a8a' },
  view: { target: [0, 1.3, 0], close: [8, 20, 7.6], far: [24, 18, 11], fov: 40 },
};

// a white water lily: two rings of pointed petals round a golden heart, on its pad
function waterLily(A, x, y, z, s = 1, col = ['#e8eef8', '#ffffff']) {
  const ph = A.R() * TAU;
  for (let ring = 0; ring < 3; ring++) {
    const n = 8 - ring, L = (0.05 - ring * 0.01) * s, up = 0.35 + ring * 0.4;
    for (let k = 0; k < n; k++) {
      const a = ph + (k + ring * 0.5) / n * TAU, g = new THREE.SphereGeometry(1, 8, 6, 0, PI, 0, PI).scale(0.016 * s, L * 0.5, 0.006 * s);
      g.translate(0, L * 0.5, 0); g.rotateX(PI / 2 - up); // the petal leans out from upright by up
      A.add(g, mix(col[0], col[1], 0.3 + ring * 0.3), 0.32 + ring * 0.1, [x, y + 0.006 * s, z], [0, -a + PI / 2, 0, 'YXZ']);
    }
  }
  A.add(ell(0.012 * s, 0.008 * s, 0.012 * s, 10, 6), '#ffd870', 1.1, [x, y + 0.014 * s, z]);
}
function lilyPad(A, x, y, z, r, yaw) {
  const g = new THREE.CircleGeometry(r, 22, 0.25, TAU - 0.5).rotateX(-PI / 2), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const d = hypot(p.getX(i), p.getZ(i)) / r; p.setY(i, 0.006 * d * d); } g.computeVertexNormals();
  A.addThin(g, v => [mix(PAD[0], PAD[1], 0.35 + 0.4 * sin(atan2(v.x - x, v.z - z) * 9) * 0.5 + 0.3 * KIT.n3(v.x * 30, 0, v.z * 30)), 0.05], 0, [x, y, z], [0, yaw, 0]);
}
// a silver crescent knife lying flat: a curved blade and a dark handle with a moonstone pommel
function crescentKnife(A, x, y, z, yaw, s = 1) {
  const R = 0.1 * s, tx = 0.4 * R, tz = -0.81 * R;
  A.add(KIT.crescent(R, 0.004, 0.0015).rotateX(-PI / 2).translate(0, 0.006, 0), silver, -0.5, [x, y, z], [0, yaw, 0]);
  A.add(new THREE.CylinderGeometry(0.008 * s, 0.01 * s, 0.08 * s, 8).rotateX(PI / 2).translate(tx, 0.011, tz - 0.04 * s), '#2a2230', 0, [x, y, z], [0, yaw, 0]);
  A.add(new THREE.IcosahedronGeometry(0.011 * s, 1).translate(tx, 0.012, tz - 0.085 * s), '#cfe4ff', 0.8, [x, y, z], [0, yaw, 0]);
}
// a tall silver ewer with a long spout and a handle
function ewer(A, x, y, z, s = 1, yaw = 0) {
  const P_ = l => l.map(([a, b]) => [a * s, b * s]);
  A.add(lathe(P_([[0.001, 0], [0.07, 0], [0.075, 0.01], [0.05, 0.03], [0.07, 0.06], [0.11, 0.14], [0.12, 0.2], [0.1, 0.27], [0.05, 0.33], [0.04, 0.38], [0.055, 0.43], [0.07, 0.46], [0.062, 0.465], [0.035, 0.44], [0.001, 0.43]]), 28), silver, -0.35, [x, y, z]);
  A.add(new THREE.TorusGeometry(0.118 * s, 0.006 * s, 5, 32), SILV, -0.5, [x, y + 0.2 * s, z], [PI / 2, 0, 0]);
  const c = cos(yaw), sn = sin(yaw), Pt = (a, b, h) => V3(x + a * c * s + b * sn * s, y + h * s, z - a * sn * s + b * c * s);
  A.add(tube([Pt(0.1, 0, 0.16), Pt(0.17, 0, 0.26), Pt(0.22, 0, 0.38), Pt(0.27, 0, 0.44)], u => 0.022 * s * (1 - 0.6 * u), 14, 8), silver, -0.35);
  A.add(tube([Pt(-0.05, 0, 0.42), Pt(-0.15, 0, 0.42), Pt(-0.17, 0, 0.3), Pt(-0.1, 0, 0.18)], 0.011 * s, 16, 6), silver, -0.35);
  A.add(new THREE.IcosahedronGeometry(0.018 * s, 1), '#a8d0ff', 0.9, [x, y + 0.47 * s, z]);
}
// a shallow silver bowl heaped with pearls
function pearlBowl(A, x, y, z, s = 1) {
  A.add(lathe([[0.001, 0], [0.06 * s, 0], [0.07 * s, 0.015 * s], [0.12 * s, 0.05 * s], [0.115 * s, 0.055 * s], [0.06 * s, 0.025 * s], [0.001, 0.02 * s]], 28), silver, -0.35, [x, y, z]);
  for (let k = 0; k < 26; k++) { const a = A.R() * TAU, r = sqrt(A.R()) * 0.09 * s, h = 0.03 * s + (0.09 * s - r) * 0.35; A.add(new THREE.IcosahedronGeometry(0.011 * s, 1), PEARL, 0.35, [x + cos(a) * r, y + h, z + sin(a) * r]); }
}
// a string of pearls along points (a bead every `gap`)
function pearls(A, pts, gap = 0.024, r = 0.009) {
  const cv = new THREE.CatmullRomCurve3(pts), n = max(2, (cv.getLength() / gap) | 0), p = V3();
  for (let i = 0; i <= n; i++) { cv.getPointAt(i / n, p); A.add(new THREE.IcosahedronGeometry(r * (i % 7 === 3 ? 1.6 : 1), 1), i % 7 === 3 ? '#cfe2ff' : PEARL, i % 7 === 3 ? 0.8 : 0.3, [p.x, p.y, p.z]); }
}
// a sagging silver chain between two points, with moonstone drops
function chain(A, a, b, sag, drops) {
  const pts = []; for (let i = 0; i <= 14; i++) { const t = i / 14; pts.push(a.clone().lerp(b, t).add(V3(0, -sag * 4 * t * (1 - t), 0))); }
  A.add(KIT.wire(pts, 0.004, SILV, -0.4, 40, 4), null);
  for (let j = 0; j < drops; j++) { const t = (j + 0.5) / drops, p = a.clone().lerp(b, t).add(V3(0, -sag * 4 * t * (1 - t), 0)); hangingOrb(A, p, 0.12 + 0.12 * (j % 2), 0.022, '#d4e8ff', SILVER); }
}
// low mist: soft additive ribbons lying on the steps (the game's smoke shader, laid down and flattened)
function mist(A, r, y, a0, a1, w) {
  const pts = []; for (let i = 0; i <= 16; i++) { const a = a0 + (a1 - a0) * i / 16, rr = r + 0.06 * sin(i * 1.3 + a0 * 3); pts.push(V3(sin(a) * rr, y + 0.03 * sin(i * 0.9 + a0), cos(a) * rr)); }
  const g = tube(pts, u => w * (0.4 + 0.6 * sin(min(1, u * 1.9) * PI)), 48, 6); g.scale(1, 0.45, 1); g.translate(0, y * 0.55, 0); A.smokes.push(g);
}

export function dress(A, M) {
  const wy = M.waterY, wr = M.waterR, rimY = M.rimY, rimR = M.rimR, fl = M.floorY;
  // ---------------------------------------------------------------- the water: still, and full of stars
  A.sec('water');
  A.galaxy(new THREE.CircleGeometry(wr, 72).rotateX(-PI / 2).translate(0, wy, 0), [0, wy, 0], 1.05);
  A.add(new THREE.TorusGeometry(wr - 0.005, 0.005, 4, 90), SILV, -0.7, [0, wy + 0.002, 0], [PI / 2, 0, 0]);
  // lily pads in drifts, some with a white lily on them
  const pads = [[0.62, 0.35, 0.13, 1], [0.78, 0.05, 0.09, 0], [0.45, 0.62, 0.08, 0], [-0.68, 0.3, 0.12, 1], [-0.5, 0.58, 0.07, 0], [-0.82, -0.05, 0.08, 0], [0.32, -0.72, 0.11, 1], [0.6, -0.5, 0.07, 0], [-0.35, -0.7, 0.09, 1], [-0.7, -0.45, 0.07, 0], [0.12, 0.85, 0.06, 0], [0.88, -0.28, 0.06, 0]];
  for (const [x, z, r, lily] of pads) { lilyPad(A, x, wy + 0.004, z, r, A.R() * TAU); if (lily) waterLily(A, x + (A.R() - 0.5) * r * 0.5, wy + 0.008, z + (A.R() - 0.5) * r * 0.5, 1.5 + A.R() * 0.4); }
  // white candles floating on the water, and the reflection of the moon: a pale disc of light at the middle
  for (const [x, z, h] of [[0.0, 0.0, 0.07], [0.26, 0.18, 0.05], [-0.24, 0.16, 0.045], [0.05, -0.32, 0.055], [-0.42, -0.12, 0.04], [0.44, -0.16, 0.045], [-0.1, 0.42, 0.04]]) floatCandle(A, x, wy + 0.003, z, h, WAX.bone);
  // ---------------------------------------------------------------- on the rim: crescent knives, pearls, candles
  A.sec('rim');
  for (const [a, flip] of [[-30, 0], [-17, 1], [28, 0]]) { const an = a * DEG, r = rimR - 0.07; crescentKnife(A, sin(an) * r, rimY, cos(an) * r, an + PI / 2 + flip * PI, 1.1); }
  for (let k = 0; k < 18; k++) { const an = (A.R() - 0.5) * 1.6 * PI, r = rimR - 0.03 - A.R() * 0.1; if (abs(an) < 0.6) continue; A.add(new THREE.IcosahedronGeometry(0.011, 1), PEARL, 0.35, [sin(an) * r, rimY + 0.01, cos(an) * r]); }
  // a strand of pearls draped over the front of the rim, swinging down the moon wall
  { const pts = []; for (let i = 0; i <= 12; i++) { const u = i / 12, an = (-14 + 28 * u) * DEG, dr = sin(u * PI); pts.push(V3(sin(an) * (rimR + 0.012 + 0.012 * dr), rimY - 0.004 - 0.12 * dr, cos(an) * (rimR + 0.012 + 0.012 * dr))); } pearls(A, pts); }
  { const pts = []; for (let i = 0; i <= 10; i++) { const u = i / 10, an = (150 + 30 * u) * DEG, dr = sin(u * PI); pts.push(V3(sin(an) * (rimR + 0.012 + 0.012 * dr), rimY - 0.004 - 0.09 * dr, cos(an) * (rimR + 0.012 + 0.012 * dr))); } pearls(A, pts); }
  // small white candles in silver dishes round the rim's back half
  for (let k = 0; k < 7; k++) { const an = (110 + k * 23) * DEG, r = rimR - 0.07; dishCandle(A, sin(an) * r, rimY, cos(an) * r, 0.05 + A.R() * 0.08, WAX.bone, SILV); }

  // ---------------------------------------------------------------- the columns: silver crescent moons, chains between
  A.sec('columns');
  const cols = M.cols;
  for (const [x, y, z, a] of cols) {
    // a silver crescent standing on a little silver boss, horns up, facing outward; a moonstone held between the horns
    A.add(lathe([[0.001, 0], [0.07, 0], [0.075, 0.015], [0.04, 0.035], [0.02, 0.06], [0.001, 0.065]], 16), silver, -0.35, [x, y, z]);
    A.add(KIT.crescent(0.16, 0.018, 0.004), silver, -0.12, [x, y + 0.2, z], [0, a, PI / 2, 'YXZ']);
    A.add(new THREE.IcosahedronGeometry(0.03, 2), '#cfe6ff', 0.9, [x, y + 0.235, z]);
  }
  // chains swung between the column tops all the way round but the front gap
  for (let k = 0; k < cols.length; k++) {
    const c0 = cols[k], c1 = cols[(k + 1) % cols.length]; if (k === cols.length - 1) continue;
    const a = V3(c0[0] * 0.97, c0[1] - 0.03, c0[2] * 0.97), b = V3(c1[0] * 0.97, c1[1] - 0.03, c1[2] * 0.97);
    chain(A, a, b, 0.32, 2);
  }
  // morning-glory-pale vines up two of the back columns, white flowers on them
  for (const k of [3, 6]) { const [x, , z, a] = cols[k], pts = []; for (let i = 0; i <= 10; i++) { const t = i / 10, q = t * 9 + k; pts.push(V3(x + cos(q) * 0.085, M.colBase + t * (M.colTop - M.colBase - 0.25), z + sin(q) * 0.085)); }
    const g = KIT.bough(A, pts, u => 0.009 * (1 - u * 0.5), k, 60, 4, { pal: ['#24342a', '#46604a', '#6a8a6a'] }); KIT.leavesAlong(A, g.userData.curve, 26, 0.06, ['#2e5a46', '#6a9a7a']);
    for (let i = 0; i < 6; i++) { const p = g.userData.curve.getPointAt(0.15 + i * 0.14); KIT.flower(A, p.x + sin(a) * 0.04, p.y, p.z + cos(a) * 0.04, 0, { col: '#eef4ff', s: 1.4, tilt: 0.5 }); } }

  // ---------------------------------------------------------------- the floor and steps: candles, ewer, pearls, mist
  A.sec('floor');
  // the silver ewer and a bowl of pearls on the floor, front right; a stack of lily pads and a cut lily beside them
  { const an = 34 * DEG, r = 1.5; ewer(A, sin(an) * r, fl, cos(an) * r, 1.15, -0.9); pearlBowl(A, sin(an + 0.2) * (r - 0.06), fl, cos(an + 0.2) * (r - 0.06), 1.1); }
  { const an = -40 * DEG, r = 1.48; pearlBowl(A, sin(an) * r, fl, cos(an) * r, 0.9); waterLily(A, sin(an - 0.14) * r, fl, cos(an - 0.14) * r, 1.3); }
  // candle clusters at the foot of some columns
  for (const k of [0, 9, 2, 7, 4, 5]) { const [x, , z] = cols[k], s = 0.82; candleCluster(A, x * s, fl, z * s, 3 + (k % 2), WAX.bone, { spread: 0.09, hmin: 0.05, hmax: k < 1 || k > 8 ? 0.32 : 0.24, smoke: k === 9 ? 1.6 : 0 }); }
  // white candles in silver dishes on the two lower steps, in an arc round the front
  for (const [st, R] of [[0, 2.6], [1, 2.27]]) for (let k = -6; k <= 6; k++) { if (A.R() < 0.18) continue; const a = k * (st ? 11 : 9.5) * DEG + (A.R() - 0.5) * 0.05; dishCandle(A, sin(a) * R, M.steps[st].y, cos(a) * R, 0.05 + A.R() * 0.09, WAX.bone, SILV); }
  // pearls scattered on the steps
  for (let k = 0; k < 30; k++) { const a = (A.R() - 0.5) * 1.6 * PI, st = k % 3, R = [2.6, 2.28, 1.96][st] - A.R() * 0.08; A.add(new THREE.IcosahedronGeometry(0.01, 1), PEARL, 0.3, [sin(a) * R, M.steps[st].y + 0.01, cos(a) * R]); }
  // pale mist lying on the steps
  mist(A, 2.62, 0.16, -1.5, 0.1, 0.3); mist(A, 2.6, 0.16, -0.1, 1.5, 0.3); mist(A, 3.1, 0.05, 1.3, 3.0, 0.34); mist(A, 3.1, 0.05, -3.0, -1.3, 0.34);

  // ---------------------------------------------------------------- round about: still lily pools, reeds, white flowers
  A.sec('ground');
  P.TOUCH.lilies(A, [[3.4, 0, 1.4], [-3.3, 0, 1.7], [2.6, 0, -2.9], [-3.0, 0, -2.4]], ['#f4f8ff']);
  for (let k = 0; k < 30; k++) { const a = PI * 0.15 + A.R() * PI * 1.7, d = 3.2 + A.R() * 1.0, x = sin(a) * d, z = cos(a) * d, h = 0.5 + A.R() * 0.6, lean = (A.R() - 0.5) * 0.25;
    A.soup.quad(V3(x - 0.012, 0, z), V3(x + 0.012, 0, z), V3(x + lean + 0.004, h, z), V3(x + lean - 0.004, h, z), mix('#2a4a3a', '#7a9a7a', A.R()));
    if (A.R() < 0.3) { A.add(KIT.wire([V3(x, 0, z), V3(x + lean * 0.5, h * 0.6, z), V3(x + lean * 0.9, h * 0.92, z)], 0.005, '#4a6a4a', 0, 6, 3)); A.add(ell(0.02, 0.07, 0.02, 8, 6), '#4a3a30', 0, [x + lean * 0.9, h * 0.92 + 0.035, z]); } }
  flowerRing(A, 3.0, 4.6, 70, ['#eef4ff', '#d8e6ff', '#c8e0f0', '#f8f8ff'], (x, z) => !(z > 1.6 && abs(x) < 1.2));
  for (const a of [22, -22, 62, -62]) lantern(A, sin(a * DEG) * 3.15, 0, cos(a * DEG) * 3.15, 1.15, SILVER);
  for (let k = 0; k < 5; k++) { const a = (k * 72 + 36) * DEG; KIT.fern(A, sin(a) * 3.3, 0, cos(a) * 3.3, 0.8, '#2e5a4a'); }
}
