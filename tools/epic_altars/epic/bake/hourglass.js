// A04 · The Hourglass Reliquary (Glass Desert, mysterious). A three-step ten-sided sandstone dais with a sundial
// floor (hour ticks, a gold ring of hours, rune bands), a ten-sided drum pedestal carved with gold hourglasses and stars
// that holds the brass hourglass, two small plinths for the astrolabes, and two leaning sandstone obelisks behind,
// each pierced by a round "sun hole" and carved with a column of glyphs, eyes and hourglasses.
import { FX, nBlock, steps, ngonFace, slab, plain, all, goldStar, moonBand, runeBand, goldLine, cutLine, grounded, ngonInside, circlePts, at, rotZ, rotY, DEG } from './shapes.js';
const { abs, hypot, max, min, sin, cos, atan2, PI, round } = Math;

export const B = {
  tiers: [{ R: 2.55, y0: -0.3, y1: 0.12 }, { R: 2.1, y0: 0.12, y1: 0.34 }, { R: 1.62, y0: 0.34, y1: 0.56 }],
  plinth: { R: 0.92, y0: 0.56, y1: 0.68 }, drum: { R: 0.68, R1: 0.62, y0: 0.68, y1: 1.26 }, cap: { R: 0.86, y0: 1.26, y1: 1.4 },
  stand: { R: 0.27, y0: 0.56, y1: 1.02, x: 1.2, z: 0.12, capR: 0.33, capY: 1.1 },
  obelisk: { x: 2.2, z: -1.35, w0: 0.62, w1: 0.38, h: 3.4, tip: 3.78, d: 0.46, lean: 4 * DEG, hole: 0.13, holeY: 2.95 },
};
const T = B.tiers, O = B.obelisk;

// an hourglass emblem: two triangles meeting at a neck (signed distance, negative inside), h tall, w wide
function hourglassD(x, y, w, h) {
  const top = FX.polyD(x, y, [[-w / 2, h / 2], [0, 0.01], [w / 2, h / 2]]), bot = FX.polyD(x, y, [[-w / 2, -h / 2], [w / 2, -h / 2], [0, -0.01]]);
  return min(top, bot);
}
// an eye (almond) with a round pupil
const eyeD = (x, y, w, h) => max(hypot(x, y - (-(w * w / 4 - h * h) / (2 * h))) - (w * w / 4 + h * h) / (2 * h), hypot(x, y + (-(w * w / 4 - h * h) / (2 * h))) - (w * w / 4 + h * h) / (2 * h));

export function charts() {
  const L = [];
  // ---- the dais: three ten-sided steps of warm sandstone, sand drifted into the joints
  const riser = (seed, moon) => v => all(plain(seed + v, { tone: 0.52, var: 0.8, pits: 34, tool: { a: 0.3 + v, pitch: 0.013, depth: 0.0008 }, cuts: 0.58, course: 0.5, moss: 0.6, cracks: 0.9 }), grounded(0, 0.16, 3), moon ? moonBand(0.04, 0.12, 4 + v, 0.19) : null);
  const tread = seed => plain(seed, { tone: 0.56, pits: 30, joint: 0.0035, moss: 0.7, mossOpen: 0.25, tool: { a: 0, pitch: 0.013, depth: 0.0007 } });
  L.push(...nBlock({ n: 10, R: T[0].R, y0: T[0].y0, y1: T[0].y1, side: riser(10, false), variants: 2, top: (f, ctx) => { tread(14)(f, ctx); runeBand(0.12, 0.08, 3)(f, ctx); }, topTo: T[1].R, id: 'd0', tag: 'dais', dens: 0.7 }));
  L.push(...nBlock({ n: 10, R: T[1].R, y0: T[1].y0, y1: T[1].y1, side: (v => all(riser(16, true)(v), goldLine(0.19, 0.012, 0.5))), variants: 2, top: tread(18), topTo: T[2].R, id: 'd1', tag: 'dais', dens: 0.78 }));
  // the top floor: a sundial. Hour ticks round a gold ring, ten numbered stones (dots), rune circle, joints between flags
  const floor = (f, ctx) => {
    const { s, t } = ctx, r = hypot(s, t), an = atan2(s, -t);
    FX.stone(f, ctx, { seed: 21, tone: 0.5, var: 0.7, grain: 0.35, rough: 0.0004, pits: 26, cracks: 0.6, wear: 1, joint: 0.0035, moss: 0.5, mossOpen: 0.15 * FX.sst(1.3, 1.55, r) });
    for (const rr of [0.96, 1.42]) FX.joint(f, abs(r - rr), 0.0035, 0.5, ctx.p);
    { const k = round(an / (36 * DEG)), da = an - k * 36 * DEG; if (r > 0.96) FX.joint(f, abs(sin(da) * r), 0.0035, 0.45, ctx.p); }
    // gold ring of hours and its ticks
    FX.inlay(f, abs(r - 1.05), 0.022, 0.8); FX.engrave(f, abs(r - 1.1), 0.006, 0.0014, 0.5); FX.engrave(f, abs(r - 1.32), 0.006, 0.0014, 0.4);
    if (r > 1.1 && r < 1.32) {
      const k = round(an / (6 * DEG)), da = an - k * 6 * DEG, big = k % 6 === 0, len = big ? 0.2 : 0.09;
      if (r < 1.1 + len) FX.engrave(f, abs(sin(da) * r), big ? 0.012 : 0.006, 0.0016, big ? 0.9 : 0.4);
      // the ten "hours": a small gold star between the big ticks
      const k2 = round((an - 18 * DEG) / (36 * DEG)), a2 = 18 * DEG + k2 * 36 * DEG, cx = sin(a2) * 1.24, cy = -cos(a2) * 1.24;
      const d = FX.starD(s - cx, t - cy, 0.045, 0.02, 5, -a2); if (d < 0.01) FX.inlay(f, max(0, d + 0.006), 0.012, 1);
    }
    // a gold ten-pointed star under the pedestal's foot reaching out to the hours, and a rune circle
    const sd = FX.starD(s, t, 1.0, 0.72, 10, 0); FX.engrave(f, abs(sd), 0.008, 0.0016, 0.6);
    FX.runes(f, an * 1.38, r, 1.36, 0.05, 7, 0.06);
    FX.inlay(f, abs(ngonInside(10, T[2].R, s, t) - 0.07), 0.024, 0.7);
  };
  L.push(...nBlock({ n: 10, R: T[2].R, y0: T[2].y0, y1: T[2].y1, side: v => all(plain(22 + v, { tone: 0.5, pits: 30, margin: 0.025 }), runeBand(0.06, 0.1, 9 + v), cutLine(0.03), cutLine(0.19)), variants: 2, top: floor, id: 'd2', tag: 'dais', dens: 0.85, topDens: 1.1, topSub: 4 }));

  // ---- the pedestal: plinth, a drum carved with hourglasses and stars, a capital that overhangs
  const P0 = B.plinth, D = B.drum, C = B.cap;
  L.push(...nBlock({ n: 10, R: P0.R, y0: P0.y0, y1: P0.y1, side: all(plain(30, { tone: 0.48, margin: 0.02 }), goldLine(0.06, 0.012, 0.6)), top: plain(31, { tone: 0.52, mossOpen: 0.15, joint: 0.003 }), topTo: D.R, id: 'pp', tag: 'ped', dens: 0.9 }));
  const drumF = v => (f, ctx) => {
    const H = hypot(D.y1 - D.y0, (D.R - D.R1) * cos(PI / 10)), w = 2 * D.R * sin(PI / 10), cx = ctx.s - w / 2, cy = ctx.t - H * 0.5;
    plain(32 + v, { tone: 0.54, var: 0.6, pits: 26, margin: 0.022, cracks: 0.5 })(f, ctx);
    FX.engrave(f, abs(ctx.t - 0.05), 0.005, 0.0012); FX.engrave(f, abs(ctx.t - (H - 0.05)), 0.005, 0.0012);
    if (v === 0) { const d = hourglassD(cx, cy, 0.2, 0.32); FX.carve(f, d, 0.004, 0.5, 0.6); FX.inlay(f, abs(d + 0.012), 0.007, 1); FX.inlay(f, abs(cy - 0.17), 0.012, 0.9); FX.inlay(f, abs(cy + 0.17), 0.012, 0.9); }
    else { const d = eyeD(cx, cy, 0.24, 0.07); FX.carve(f, d, 0.004, 0.55, 0.5); FX.inlay(f, abs(d), 0.008, 0.9); FX.inlay(f, max(0, hypot(cx, cy) - 0.03), 0.01, 1.2); goldStar(w / 2, H * 0.5 + 0.17, 0.05, 0.022, { w: 0.008 })(f, ctx); goldStar(w / 2, H * 0.5 - 0.17, 0.05, 0.022, { w: 0.008 })(f, ctx); }
  };
  L.push(...nBlock({ n: 10, R: D.R, R1: D.R1, y0: D.y0, y1: D.y1, side: drumF, variants: 2, top: false, id: 'pd', tag: 'ped', dens: 1.3 }));
  const capTop = (f, ctx) => {
    const { s, t } = ctx, r = hypot(s, t);
    FX.stone(f, ctx, { seed: 45, tone: 0.5, var: 0.5, grain: 0.35, rough: 0.0003, pits: 22, cracks: 0.3, wear: 1.0, moss: 0.2 });
    goldStar(0, 0, 0.74, 0.5, { w: 0.022 })(f, ctx);
    FX.inlay(f, abs(ngonInside(10, C.R, s, t) - 0.04), 0.016); FX.engrave(f, abs(r - 0.6), 0.006, 0.0014, 0.8);
  };
  L.push(...nBlock({ n: 10, R: C.R, y0: C.y0, y1: C.y1, side: all(plain(40, { tone: 0.52 }), moonBand(0.015, 0.11, 6, 0.15)), top: capTop, underTo: D.R1, under: plain(41, { tone: 0.36 }), id: 'pc', tag: 'ped', dens: 1.0, topDens: 1.2, topSub: 3 }));

  // ---- the astrolabe stands: two little ten-sided plinths on the top step
  const S = B.stand;
  for (const sx of [-1, 1]) {
    const pl = at(sx * S.x, 0, S.z);
    L.push(...nBlock({ n: 10, R: S.R, y0: S.y0, y1: S.y1, side: all(plain(50, { tone: 0.5, margin: 0.015 }), runeBand(0.1, 0.07, 11), goldLine(0.32, 0.01, 0.6)), top: false, id: 'st' + (sx < 0 ? 'L' : 'R'), tag: 'stand', dens: 0.9, place: pl }));
    L.push(...nBlock({ n: 10, R: S.capR, y0: S.y1, y1: S.capY, side: plain(52, { tone: 0.52 }), top: (f, ctx) => { plain(53, { tone: 0.55, wear: 1 })(f, ctx); goldStar(0, 0, 0.2, 0.12, { w: 0.012 })(f, ctx); }, underTo: S.R, under: plain(54, { tone: 0.36 }), id: 'sc' + (sx < 0 ? 'L' : 'R'), tag: 'stand', dens: 0.9, place: pl }));
  }

  // ---- two leaning obelisks behind, half sunk in the sand, each pierced by a round sun hole
  const ol = [[-O.w0 / 2, -0.15], [O.w0 / 2, -0.15], [O.w1 / 2, O.h], [0, O.tip], [-O.w1 / 2, O.h]];
  const hole = circlePts(O.hole, 0, O.holeY, 28);
  const obF = (f, ctx) => {
    const { s: x, t: y } = ctx, hw = O.w0 / 2 + (O.w1 - O.w0) / 2 * (y + 0.15) / (O.h + 0.15);
    FX.stone(f, ctx, { seed: 80, tone: 0.5, var: 0.9, grain: 0.4, rough: 0.0006, pits: 30, cracks: 1.0, wear: 1.3, margin: 0.035, moss: 0.4 });
    // a drafted border, a gold ring round the sun hole with rays, then a column of glyphs down the face
    FX.engrave(f, abs(abs(x) - (hw - 0.05)), 0.007, 0.0016, 0.3);
    const r = hypot(x, y - O.holeY); FX.inlay(f, abs(r - O.hole - 0.035), 0.018, 1.1);
    if (r > O.hole + 0.06 && r < O.hole + 0.16) { const a = atan2(x, y - O.holeY), k = round(a / (18 * DEG)); FX.engrave(f, abs(sin(a - k * 18 * DEG) * r), 0.008, 0.0016, 0.9); }
    const glyphs = [[2.42, 'eye'], [2.02, 'hg'], [1.65, 'star'], [1.3, 'moon'], [0.95, 'hg'], [0.6, 'eye']];
    for (const [gy, kind] of glyphs) {
      const cy = y - gy;
      if (abs(cy) > 0.17) continue;
      if (kind === 'eye') { const d = eyeD(x, cy, 0.2, 0.06); FX.carve(f, d, 0.004, 0.55, 0.6); FX.carve(f, hypot(x, cy) - 0.026, 0.003, 0.6, 1); }
      else if (kind === 'hg') { const d = hourglassD(x, cy, 0.16, 0.24); FX.carve(f, d, 0.004, 0.5, 0.5); FX.inlay(f, abs(d + 0.01), 0.006, 0.8); }
      else if (kind === 'star') FX.carve(f, FX.starD(x, cy, 0.1, 0.045, 10, 0), 0.004, 0.5, 0.9);
      else FX.carve(f, max(hypot(x, cy) - 0.09, -(hypot(x - 0.04, cy) - 0.08)), 0.004, 0.5, 0.7);
    }
    grounded(0, 0.5, 5)(f, ctx);
  };
  for (const sx of [-1, 1]) {
    const pl = at(sx * O.x, 0, O.z).multiply(rotY(sx * 22 * DEG)).multiply(rotZ(-sx * O.lean));
    L.push(...slab({ outline: ol, holes: [hole], z0: -O.d / 2, z1: O.d / 2, id: 'ob' + (sx < 0 ? 'L' : 'R'), tag: 'obelisk', dens: 0.75, sideDens: 0.6, place: pl, front: obF,
      side: all(plain(82, { tone: 0.5, wear: 1.3, cracks: 1, course: 0.9 }), grounded(0, 0.5, 6)) }));
  }
  return L;
}

export const SIZE = [2048, 2048], GROUND = 0, AO_FAR = 2.4, HI_STEP = 0.0028;
const obAt = (sx, y) => { const a = -sx * O.lean, yaw = sx * 22 * DEG, lx = -sin(a) * y, ly = cos(a) * y; return [sx * O.x + lx * cos(yaw), ly, O.z - lx * sin(yaw)]; };
export const META = {
  floorY: T[2].y1, floorR: T[2].R * cos(PI / 10) - 0.12, capY: B.cap.y1, capR: B.cap.R * cos(PI / 10) - 0.04, drumR: B.drum.R,
  hgY0: B.cap.y1, stands: [-1, 1].map(sx => [sx * B.stand.x, B.stand.capY, B.stand.z]),
  steps: T.map(t => ({ R: t.R, y: t.y1, ap: t.R * cos(PI / 10) })),
  corners: Array.from({ length: 10 }, (_, k) => { const an = (18 + 36 * k) * DEG, R = T[2].R - 0.25; return [sin(an) * R, T[2].y1, cos(an) * R]; }),
  obelisks: [-1, 1].map(sx => ({ hole: obAt(sx, O.holeY), top: obAt(sx, O.tip), base: obAt(sx, 0), yaw: sx * 22 * DEG, lean: -sx * O.lean, d: O.d })),
};
