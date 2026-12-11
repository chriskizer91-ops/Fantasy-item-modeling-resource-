// A01 · The Lovers' Bower (Home Isle). Romantic: rose-gold candlelight, pink star glow, fairy lanterns.
// The stone (bake/bower.js): a two-step star dais, a ten-sided table, two pillars and a pointed arbor arch closing on a
// carved heart. Here: wisteria hanging from the arch, roses climbing the pillars, Kore's red and gold threads with
// bells across the arbor, a glass heart of stars, two goblets leaning together, a sealed love letter, a lover's knot,
// lilac candles, petals, lanterns and glowing orbs.
import { KIT, P, V3, TAU, DEG, WAX, GOLD, BRASS, candleCluster, dishCandle, rose, roseBush, wisteria, petals, flowerRing, goblet, letter, heartGalaxy, loversKnot, hangingOrb, lantern, vine } from '../dress/common.js';
const { sin, cos, PI, hypot } = Math;

export const LOOK = {
  name: "The Lovers' Bower", land: 'Home Isle', mood: 'Romantic', seed: 11,
  pal: { dark: '#3a2834', light: '#c8a8bc', metal: '#d8a850', moss: '#6a7a4a', glow: '#ffb0d0' },
  glowGain: 0.9, self: 0.24,
  candle: { color: '#ffb0c4', n: 5, dist: 6, k: 0.42 },
  lights: [
    { p: [0, 4.35, -0.25], c: '#ff78b0', i: 1.6, d: 5 },      // the carved heart, glowing pink
    { p: [0, 1.75, -0.05], c: '#ff9ad6', i: 0.9, d: 3.5 },    // the glass heart of stars on the table
    { p: [0, 3.1, -0.4], c: '#ffc0e0', i: 0.8, d: 6, flick: 0.12 }, // the hanging orbs
  ],
  sky: { hemi: '#7a58b0', ground: '#2a1e30', moon: '#c8b8ff', fog: '#3a2448', top: '#0a0612', horizon: '#4e2c5c', grass: '#2c3a26', grass2: '#4a2c48' },
  view: { target: [0, 1.95, 0], close: [16, 9, 8.6], far: [28, 15, 13.5], fov: 40 },
};

export function dress(A, M) {
  const top = M.topY, fl = M.floorY, ar = M.arbor, zF = ar.z + ar.d / 2;   // the arch's front face
  // ---------------------------------------------------------------- on the table
  A.sec('table');
  KIT.runner(A, { w: 0.46, back: 0.86, drop: 0.5, top, edge: 0.84, cols: ['#5a0e24', '#a8284c'], trim: GOLD });
  heartGalaxy(A, 0, top + 0.01, -0.4, 1.6);
  goblet(A, -0.24, top + 0.012, 0.12, 1.05, GOLD, { lean: 0.0, wine: '#4a0614' });
  goblet(A, -0.08, top + 0.012, 0.16, 1.0, GOLD, { wine: '#4a0614', gem: '#7a2ad8' });
  letter(A, 0.24, top + 0.01, 0.36, -0.35);
  loversKnot(A, -0.22, top + 0.01, 0.46, 1.1);
  candleCluster(A, -0.52, top, -0.3, 5, [WAX.lilac, WAX.plum], { spread: 0.13, hmin: 0.07, hmax: 0.36, smoke: 2.0 });
  candleCluster(A, 0.5, top, -0.32, 4, WAX.lilac, { spread: 0.12, hmin: 0.07, hmax: 0.3 });
  candleCluster(A, 0.46, top, 0.2, 3, WAX.bone, { spread: 0.06, hmin: 0.05, hmax: 0.14 });
  for (const [x, z, s] of [[0.2, -0.1, 0.9], [-0.42, 0.3, 0.8], [0.62, -0.02, 0.85], [-0.6, 0.02, 0.75]]) rose(A, x, top + 0.005, z, s);
  petals(A, 0, top, 0.05, 0.7, 40, undefined, (x, z) => hypot(x, z) < 0.76);

  // ---------------------------------------------------------------- the arbor: wisteria, roses, threads, orbs
  A.sec('arbor');
  const pts = M.archPts;   // the left half's middle line, from the springing to the apex
  for (const sx of [-1, 1]) {
    for (let i = 3; i < pts.length - 1; i++) {
      const [x, y] = pts[i], u = i / (pts.length - 1), n = 2 + (A.R() < 0.6 ? 1 : 0);
      for (let k = 0; k < n; k++) {
        const zz = zF + 0.03 - k * (ar.d + 0.06) / (n - 1 || 1) + (A.R() - 0.5) * 0.06, len = 0.25 + 0.55 * u * (0.6 + 0.5 * A.R());
        wisteria(A, V3(-sx * (x + (A.R() - 0.5) * 0.08), y - ar.w * 0.42, zz), len, 1.0 + 0.3 * A.R());
      }
    }
    // a vine up the pillar's front and along the arch
    const vp = [V3(sx * (ar.x - 0.12), fl + 0.02, zF + 0.06), V3(sx * (ar.x + 0.1), 0.9, zF + 0.04), V3(sx * (ar.x - 0.14), 1.6, zF + 0.05), V3(sx * (ar.x + 0.05), ar.capY + 0.05, zF + 0.06)];
    for (let i = 1; i < pts.length; i += 3) vp.push(V3(-sx * pts[i][0], pts[i][1] + (i % 2 ? 0.1 : -0.1), zF + 0.05));
    vine(A, vp, 0.014, 90, sx > 0 ? 3 : 5);
    // climbing roses on the pillar
    KIT.briar(A, [V3(sx * (ar.x + 0.2), fl, zF + 0.04), V3(sx * (ar.x - 0.05), 0.8, zF + 0.05), V3(sx * (ar.x + 0.18), 1.4, zF + 0.04), V3(sx * (ar.x - 0.1), 1.95, zF + 0.05)], 0.018, 6, sx > 0 ? 2 : 4);
    for (let k = 0; k < 7; k++) { const y = 0.6 + k * 0.2 + A.R() * 0.1; rose(A, sx * (ar.x + (A.R() - 0.5) * 0.3), y, zF + 0.07, 1.3 + A.R() * 0.5); }
    roseBush(A, sx * (ar.x + 0.1), fl, zF + 0.32, 1.3);
    // glowing orbs hanging from the arch
    for (const i of [6, 11, 16]) { const [x, y] = pts[i]; hangingOrb(A, V3(-sx * x, y - ar.w * 0.45, ar.z + 0.05), 0.35 + 0.5 * A.R(), 0.035 + 0.01 * A.R(), '#ffc4dc'); }
  }
  // Kore's red and gold threads with bells, swung between the pillar caps
  P.threads(A, V3(-ar.x + 0.18, ar.capY - 0.04, zF + 0.04), V3(ar.x - 0.18, ar.capY - 0.04, zF + 0.04), 0.55, 6);
  // a big orb under the heart
  hangingOrb(A, V3(0, M.heart.y - 0.32, ar.z + 0.1), 0.6, 0.06, '#ff9ccc', GOLD);

  // ---------------------------------------------------------------- the dais: candles on the steps, lanterns, bushes
  A.sec('dais');
  for (let k = -5; k <= 5; k++) { if (A.R() < 0.15) continue; const a = k * 11 * DEG + (A.R() - 0.5) * 0.05, r = 2.27; dishCandle(A, sin(a) * r, 0.12, cos(a) * r, 0.06 + A.R() * 0.09, A.R() < 0.5 ? WAX.bone : WAX.lilac); }
  for (const k of [0, 9]) { const [x, y, z] = M.corners[k]; candleCluster(A, x * 0.95, y, z * 0.95, 5, [WAX.lilac, WAX.plum], { spread: 0.15, hmin: 0.06, hmax: 0.4 }); rose(A, x * 0.82, y, z * 0.82, 1.2); }
  for (const k of [1, 8]) { const [x, y, z] = M.corners[k]; lantern(A, x, y, z, 1.25, BRASS); }
  for (const k of [4, 5]) { const [x, y, z] = M.corners[k]; P.lilacBush(A, x, y, z, 1.25); }
  for (const k of [2, 7]) { const [x, y, z] = M.corners[k]; roseBush(A, x * 0.97, y, z * 0.97, 1.1); }
  petals(A, 0, fl, 0.6, 1.75, 140, undefined, (x, z) => hypot(x, z) > 0.98 && hypot(x, z) < 1.82);

  // ---------------------------------------------------------------- the ground round it
  A.sec('ground');
  flowerRing(A, 2.75, 4.4, 70, ['#f6d6e4', '#e8b0c8', '#f4eaf4', '#d890b8']);
  for (const [a, r] of [[40, 3.2], [-40, 3.3], [150, 3.0], [-150, 3.1], [95, 3.4], [-95, 3.5]]) roseBush(A, sin(a * DEG) * r, 0, cos(a * DEG) * r, 1.2);
  for (const [a, r] of [[120, 3.1], [-120, 3.2]]) P.lilacBush(A, sin(a * DEG) * r, 0, cos(a * DEG) * r, 1.5);
  for (const a of [20, -20, 70, -70]) lantern(A, sin(a * DEG) * 3.0, 0, cos(a * DEG) * 3.0, 1.1);
  for (let k = 0; k < 4; k++) { const a = (k * 90 + 45) * DEG; KIT.fern(A, sin(a) * 2.9, 0, cos(a) * 2.9, 0.8); }
}
