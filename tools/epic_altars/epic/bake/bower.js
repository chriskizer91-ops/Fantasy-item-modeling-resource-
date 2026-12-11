// A01 · The Lovers' Bower (Home Isle, romantic). A ten-sided rose-lilac table on a two-step star dais, under a stone
// arbor: two leaning half-arches that meet at the top like clasped hands, with a carved heart where they touch.
import { FX, nBlock, steps, ngonFace, arch, archFront, pillar, plain, all, goldStar, moonBand, runeBand, goldLine, cutLine, grounded, slab, heartPts, heartD, ngonInside, at, DEG } from './shapes.js';
const { abs, hypot, max, min, sin, cos, PI } = Math;

export const B = {
  dais: [{ R: 2.45, y0: -0.3, y1: 0.12 }, { R: 2.1, y0: 0.12, y1: 0.32 }],
  plinth: { R: 0.92, y0: 0.32, y1: 0.46 }, body: { R: 0.7, y0: 0.46, y1: 0.98 }, top: { R: 0.88, y0: 0.98, y1: 1.1 },
  arbor: { span: 1.56, w: 0.36, d: 0.34, z: -0.82, c: 0.95, base: [0.32, 0.62], shaft: [0.62, 1.86], cap: [1.86, 2.02], bw: 0.52, pw: 0.34, cw: 0.5 },
};
const A = B.arbor, PX = A.span + A.w / 2;

export function charts() {
  const L = [];
  // ---- the dais: two ten-sided steps, the top one a single floor with the great gold star
  const riser = v => all(plain(10 + v, { tone: 0.5, pits: 50, tool: { a: 0.9, pitch: 0.011, depth: 0.0007 }, cuts: 0.62, moss: 0.8 }), grounded(0, 0.14, 3));
  const tread = plain(14, { tone: 0.52, pits: 50, joint: 0.0035, moss: 0.9, mossOpen: 0.3, tool: { a: 0, pitch: 0.012, depth: 0.0008 } });
  L.push(...nBlock({ n: 10, R: B.dais[0].R, y0: B.dais[0].y0, y1: B.dais[0].y1, side: riser, variants: 2, top: tread, topTo: B.dais[1].R, id: 'd0', tag: 'dais', dens: 0.75 }));
  const floor = (f, ctx) => {
    const { s, t } = ctx, r = hypot(s, t);
    FX.stone(f, ctx, { seed: 21, tone: 0.42, var: 0.6, grain: 0.35, rough: 0.00035, pits: 26, cracks: 0.6, wear: 1, joint: 0.0035, moss: 0.5, mossOpen: 0.2 * FX.sst(1.6, 1.95, r) });
    // slab rings and ten wedge joints
    for (const rr of [0.98, 1.6]) FX.joint(f, abs(r - rr), 0.0035, 0.5, ctx.p);
    { const an = Math.atan2(s, -t), k = Math.round(an / (36 * DEG)), da = an - k * 36 * DEG; if (r > 0.98) FX.joint(f, abs(sin(da) * r), 0.0035, 0.45, ctx.p); }
    // the great star, gold, with gold rays and a ring of engraved roses (five-petal stars) round it
    const sd = FX.starD(s, t, 1.72, 1.02, 10, 18 * DEG);
    FX.engrave(f, abs(sd + 0.07), 0.006, 0.0014, 0.6); FX.inlay(f, abs(sd), 0.05);
    FX.engrave(f, abs(r - 1.86), 0.008, 0.0014, 1); FX.inlay(f, abs(ngonInside(10, B.dais[1].R, s, t) - 0.09), 0.06);
    for (let k = 0; k < 20; k++) { const an = (k + 0.5) * 18 * DEG, cx = sin(an) * 1.86, cy = -cos(an) * 1.86; if (k % 2) FX.carve(f, heartD(s - cx, t - cy, 0.07), 0.002, 0.45, 0.9); else FX.carve(f, FX.starD(s - cx, t - cy, 0.04, 0.018, 5, 0), 0.0018, 0.4, 1); }
    if (r < 0.95) { f.glow = 0; f.metal *= 0.3; }
  };
  L.push(...nBlock({ n: 10, R: B.dais[1].R, y0: B.dais[1].y0, y1: B.dais[1].y1, side: v => all(plain(12 + v, { tone: 0.48, pits: 40, margin: 0.03 }), moonBand(0.03, 0.14, 5 + v, 0.21)), variants: 2, top: floor, id: 'd1', tag: 'dais', dens: 0.8, topDens: 1.0, topSub: 4 }));

  // ---- the table: plinth, body (moons above, a carved heart in every other side, runes), overhanging slab
  const P0 = B.plinth, Bd = B.body, T = B.top;
  L.push(...nBlock({ n: 10, R: P0.R, y0: P0.y0, y1: P0.y1, side: plain(30, { tone: 0.46, margin: 0.02 }), top: plain(31, { tone: 0.5, mossOpen: 0.2, joint: 0.003 }), topTo: Bd.R, id: 'tp', tag: 'table', dens: 0.9 }));
  const bodyF = v => (f, ctx) => {
    const H = Bd.y1 - Bd.y0, w = 2 * Bd.R * sin(PI / 10);
    plain(32 + v, { tone: 0.5, var: 0.55, pits: 30, margin: 0.02, cracks: 0.4 })(f, ctx);
    FX.engrave(f, abs(ctx.t - 0.06), 0.005, 0.0012); FX.engrave(f, abs(ctx.t - (H - 0.06)), 0.005, 0.0012);
    if (v === 0) { const d = heartD(ctx.s - w / 2, ctx.t - H * 0.45, 0.2); FX.carve(f, d, 0.005, 0.5, 0.9); FX.inlay(f, abs(d + 0.012), 0.006, 1); }
    else { FX.carve(f, FX.starD(ctx.s - w / 2, ctx.t - H * 0.45, 0.11, 0.05, 10, 0), 0.004, 0.5, 0.9); FX.engrave(f, abs(hypot(ctx.s - w / 2, ctx.t - H * 0.45) - 0.14), 0.005, 0.0012, 0.7); }
    FX.runes(f, ctx.s, ctx.t, H - 0.13, 0.05, 3 + v, 0.04);
  };
  L.push(...nBlock({ n: 10, R: Bd.R, y0: Bd.y0, y1: Bd.y1, side: bodyF, variants: 2, top: false, id: 'tb', tag: 'table', dens: 1.25 }));
  const topF = (f, ctx) => {
    const { s, t } = ctx, r = hypot(s, t);
    FX.stone(f, ctx, { seed: 45, tone: 0.36, var: 0.5, grain: 0.35, rough: 0.0003, pits: 22, cracks: 0.35, wear: 1.0, moss: 0.25 });
    goldStar(0, 0, 0.62, 0.38, { w: 0.026 })(f, ctx);
    FX.inlay(f, abs(ngonInside(10, T.R, s, t) - 0.05), 0.02);
    FX.engrave(f, abs(r - 0.17), 0.006, 0.0014, 1);
    { const d = heartD(s, t - 0.02, 0.2); FX.engrave(f, abs(d), 0.007, 0.0016, 1); }
  };
  L.push(...nBlock({ n: 10, R: T.R, y0: T.y0, y1: T.y1, side: all(plain(40, { tone: 0.5 }), goldLine(0.06, 0.012)), top: topF, underTo: Bd.R, under: plain(41, { tone: 0.32 }), id: 'tt', tag: 'table', dens: 1.0, topDens: 1.4, topSub: 3 }));

  // ---- the arbor: two pillars and a pointed arch whose halves meet in a carved heart
  const ar0 = arch({ span: A.span, c: A.c, spring: A.cap[1], w: A.w, d: A.d, z: A.z });
  const ar = arch({ span: A.span, c: A.c, spring: A.cap[1], w: A.w, d: A.d, z: A.z, id: 'ar', dens: 0.85, front: archFront(60, ar0.S_mid, A.w, 6, { points: 10 }), under: plain(62, { tone: 0.38, moss: 0.4 }), over: plain(63, { tone: 0.5, mossOpen: 0.5, moss: 1 }) });
  L.push(...ar.charts);
  const ashlar = (seed, course = 0.42) => v => all(plain(seed + v, { tone: 0.5, course, cuts: 0, tool: { a: 0.7 + v, pitch: 0.012, depth: 0.0007 } }));
  for (const sx of [-1, 1]) {
    L.push(...pillar({ bw: A.bw, pw: A.pw, cw: A.cw, y0: A.base[0], yb: A.base[1], yc: A.cap[0], y1: A.cap[1], place: at(sx * PX, 0, A.z), id: 'p' + (sx < 0 ? 'L' : 'R'),
      base: all(plain(50, { tone: 0.48 }), cutLine(0.22, 0.016, 0.004), cutLine(0.26)), shaft: (f, ctx) => { ashlar(52)(0)(f, ctx); FX.carve(f, FX.starD(ctx.s - A.pw / 2, ctx.t - 0.55, 0.06, 0.028, 10, 0), 0.003, 0.45, 0.8); },
      cap: all(plain(55, { tone: 0.5 }), moonBand(0.02, 0.12, 3, 0.125)), ledge: plain(57, { tone: 0.48, mossOpen: 0.4 }), tag: 'arbor' }));
  }
  // the heart where the halves meet: a heart-shaped stone, its face carved with a gold-lined heart and a star
  const hy = ar.top - 0.1, hz0 = A.z - A.d / 2 - 0.04, hz1 = A.z + A.d / 2 + 0.06;
  L.push(...slab({ outline: heartPts(0.8, 0, hy), z0: hz0, z1: hz1, smooth: true, id: 'heart', tag: 'arbor', dens: 1.4, sideDens: 0.9,
    front: (f, ctx) => { FX.stone(f, ctx, { seed: 70, tone: 0.55, var: 0.5, grain: 0.35, pits: 26, wear: 1.2, margin: 0.03, cracks: 0.3 }); const d = heartD(ctx.s, ctx.t - hy, 0.8); FX.inlay(f, abs(d + 0.045), 0.018, 1); FX.carve(f, FX.starD(ctx.s, ctx.t - hy + 0.02, 0.12, 0.06, 10, 0), 0.004, 0.4, 1); FX.engrave(f, abs(d + 0.08), 0.005, 0.0012, 0.6); },
    side: plain(71, { tone: 0.5, wear: 1.2 }) }));
  return L;
}

export const SIZE = [2048, 2048], GROUND = 0, AO_FAR = 2.4, HI_STEP = 0.0028;
const ARCH = arch({ span: A.span, c: A.c, spring: A.cap[1], w: A.w, d: A.d, z: A.z });
export const META = {
  floorY: B.dais[1].y1, floorR: B.dais[1].R * cos(PI / 10) - 0.15, topY: B.top.y1, topR: B.top.R * cos(PI / 10) - 0.06,
  arbor: { x: PX, z: A.z, spring: A.cap[1], top: ARCH.top, span: A.span, w: A.w, d: A.d, c: A.c, capY: A.cap[1] },
  heart: { y: ARCH.top - 0.1, z: A.z + A.d / 2 + 0.06 },
  corners: Array.from({ length: 10 }, (_, k) => { const an = (18 + 36 * k) * DEG, R = B.dais[1].R - 0.3; return [sin(an) * R, B.dais[1].y1, cos(an) * R]; }),
  steps: B.dais.map(t => ({ R: t.R, y: t.y1 })),
  // the arch's middle line, for hanging things along it: u 0..1 from the left springing to the apex
  archPts: Array.from({ length: 21 }, (_, i) => { const [x, y] = ARCH.pt(i / 20, A.w / 2); return [x, y]; }),
};
