// A02 · The Moonmere Mirror (Mirrormere, dreamy). A wide round scrying basin of still, star-filled water on a ten-sided
// pedestal, up three shallow ten-sided steps, ringed by ten slender spiral-fluted columns (their silver crescent moons
// are in the dressing). The basin's outer wall carries the moon's ten phases in silver, full at the front, new at the
// back; the bowl underneath is carved as the petals of a water lily; the floor is a pool of silver ripple rings.
import { FX, nBlock, prismSides, ngonFace, lathe, column, strip, plain, all, goldStar, moonBand, runeBand, goldLine, cutLine, grounded, ngonInside, at, rotY, DEG } from './shapes.js';
const { abs, hypot, max, min, sin, cos, atan2, sqrt, PI, floor, round } = Math;
const TAU = 2 * PI;

export const B = {
  steps: [{ R: 2.78, y0: -0.3, y1: 0.1 }, { R: 2.44, y0: 0.1, y1: 0.22 }, { R: 2.1, y0: 0.22, y1: 0.34 }],
  plinth: { R: 0.98, y0: 0.34, y1: 0.48 }, shaft: { R0: 0.64, R1: 0.5, y0: 0.48, y1: 0.84 }, collar: { R0: 0.5, R1: 0.62, y0: 0.84, y1: 0.92 },
  bowl: { r0: 0.5, y0: 0.92, R: 1.22, yb: 1.1, yr: 1.29, ri: 1.08, water: 1.215 },
  cols: { r: 1.78, n: 10, base: [0.34, 0.45, 0.52], shaft: [0.52, 2.5], cap: [2.5, 2.68], aba: [2.68, 2.76], rs: 0.07 },
};
const BW = B.bowl, CL = B.cols;
// copy charts to several places (a ring of columns shares one set of texels)
const multi = (list, places) => { for (const c of list) c.inst = places.flatMap(P => c.inst.map(m => P.clone().multiply(m))); return list; };
const colPlaces = () => Array.from({ length: CL.n }, (_, k) => { const a = (18 + 36 * k) * DEG; return at(sin(a) * CL.r, 0, cos(a) * CL.r).multiply(rotY(a)); });

// a moon at phase: lit fraction f (0 new .. 1 full), waxing (lit on the right) or waning; returns sdf of the lit part
function moonLit(x, y, r, f, waxing) {
  const dd = hypot(x, y) - r; if (f > 0.98) return dd; if (f < 0.02) return 1;
  const q = sqrt(max(0, r * r - y * y)), xt = (1 - 2 * f) * q, xs = waxing ? x : -x;
  return max(dd, (xt - xs) * 0.8);
}

export function charts() {
  const L = [];
  // ---- three shallow ten-sided steps; the top one a floor of silver ripple rings round the basin
  const riser = v => all(plain(10 + v, { tone: 0.5, pits: 50, tool: { a: 0.9, pitch: 0.011, depth: 0.0007 }, cuts: 0.6, moss: 0.7 }), grounded(0, 0.14, 3));
  const tread = v => plain(14 + v, { tone: 0.55, pits: 44, joint: 0.0035, moss: 0.8, mossOpen: 0.25, tool: { a: 0, pitch: 0.012, depth: 0.0007 } });
  const S0 = B.steps[0], S1 = B.steps[1], S2 = B.steps[2];
  L.push(...nBlock({ n: 10, R: S0.R, y0: S0.y0, y1: S0.y1, side: riser, variants: 2, top: tread(0), topTo: S1.R, id: 'd0', tag: 'dais', dens: 0.7 }));
  L.push(...nBlock({ n: 10, R: S1.R, y0: S1.y0, y1: S1.y1, side: v => all(plain(16 + v, { tone: 0.5, pits: 40, margin: 0.025 }), moonBand(0.012, 0.096, 7 + v, 0.15)), variants: 2, top: tread(1), topTo: S2.R, id: 'd1', tag: 'dais', dens: 0.75 }));
  const floor_ = (f, ctx) => {
    const { s, t } = ctx, r = hypot(s, t), an = atan2(s, -t);
    FX.stone(f, ctx, { seed: 21, tone: 0.5, var: 0.55, grain: 0.3, rough: 0.0003, pits: 24, cracks: 0.45, wear: 1, joint: 0.0035, moss: 0.5, mossOpen: 0.25 * FX.sst(1.75, 2.0, r) });
    // flagstones: rings and ten wedge joints, the columns standing on the joints between them
    for (const rr of [1.32, 2.0]) FX.joint(f, abs(r - rr), 0.0035, 0.5, ctx.p);
    { const k = round(an / (36 * DEG)), da = an - k * 36 * DEG; if (r > 1.32) FX.joint(f, abs(sin(da) * r), 0.0035, 0.45, ctx.p); }
    // the ripples: silver rings spreading out from the basin, broken where the columns stand
    for (const [rr, w] of [[1.2, 0.022], [1.46, 0.012], [1.6, 0.008]]) FX.inlay(f, abs(r - rr - 0.012 * sin(an * 10)), w, 0.8);
    FX.engrave(f, abs(r - 1.27), 0.006, 0.0014, 0.4); FX.engrave(f, abs(r - 1.53), 0.005, 0.0012, 0.3);
    // round each column's foot, a silver ten-pointed star
    for (let k = 0; k < 10; k++) { const a = (18 + 36 * k) * DEG, cx = sin(a) * CL.r, cy = -cos(a) * CL.r; const d = FX.starD(s - cx, t - cy, 0.34, 0.24, 10, -a); FX.inlay(f, abs(d), 0.014, 0.9); }
    // a little moon carved between each pair, and a silver line round the floor's edge
    for (let k = 0; k < 10; k++) { const a = 36 * k * DEG, cx = sin(a) * 1.86, cy = -cos(a) * 1.86, lx = (s - cx) * cos(a) - (t - cy) * sin(a) * -1, ly = (s - cx) * sin(a) * -1 + (t - cy) * cos(a);
      const d = max(hypot(s - cx, t - cy) - 0.07, -(hypot(s - cx - 0.035 * sin(a), t - cy + 0.035 * cos(a)) - 0.062)); FX.carve(f, d, 0.003, 0.5, 0.8); void lx; void ly; }
    FX.inlay(f, abs(ngonInside(10, S2.R, s, t) - 0.07), 0.02, 0.7);
    if (r < 0.9) { f.glow = 0; f.metal *= 0.3; }
  };
  L.push(...nBlock({ n: 10, R: S2.R, y0: S2.y0, y1: S2.y1, side: v => all(plain(18 + v, { tone: 0.52, pits: 40, margin: 0.025 }), goldLine(0.06, 0.01, 0.6)), variants: 2, top: floor_, id: 'd2', tag: 'dais', dens: 0.8, topDens: 1.0, topSub: 4 }));

  // ---- the pedestal: a plinth, a tapering ten-sided shaft carved with crescents and runes, a flaring collar
  const P0 = B.plinth, SH = B.shaft, CO = B.collar;
  L.push(...nBlock({ n: 10, R: P0.R, y0: P0.y0, y1: P0.y1, side: all(plain(30, { tone: 0.48, margin: 0.02 }), cutLine(0.03), cutLine(0.11)), top: plain(31, { tone: 0.52, mossOpen: 0.2 }), topTo: SH.R0, id: 'pp', tag: 'ped', dens: 0.9 }));
  const shaftF = v => (f, ctx) => {
    const H = SH.y1 - SH.y0, w0 = 2 * SH.R0 * sin(PI / 10), cs = w0 / 2;
    plain(32 + v, { tone: 0.52, var: 0.5, pits: 30, margin: 0.02, cracks: 0.3 })(f, ctx);
    FX.engrave(f, abs(ctx.t - 0.04), 0.005, 0.0012); FX.engrave(f, abs(ctx.t - (H - 0.04)), 0.005, 0.0012);
    const cy = H * 0.52, x = ctx.s - cs, y = ctx.t - cy;
    if (v === 0) { const d = max(hypot(x, y) - 0.1, -(hypot(x - 0.045, y + 0.01) - 0.09)); FX.carve(f, d, 0.005, 0.5, 0.9); FX.inlay(f, abs(d + 0.01), 0.006, 1); }
    else { FX.carve(f, FX.starD(x, y, 0.09, 0.04, 10, 0), 0.004, 0.5, 0.9); FX.engrave(f, abs(hypot(x, y) - 0.12), 0.005, 0.0012, 0.7); }
    FX.runes(f, ctx.s, ctx.t, H - 0.12, 0.05, 3 + v, 0.04);
  };
  L.push(...prismSides({ n: 10, R0: SH.R0, R1: SH.R1, y0: SH.y0, y1: SH.y1, field: shaftF, variants: 2, id: 'ps', tag: 'ped', dens: 1.25 }));
  L.push(...nBlock({ n: 10, R0: CO.R0, R1: CO.R1, y0: CO.y0, y1: CO.y1, side: all(plain(36, { tone: 0.5 }), goldLine(0.04, 0.012, 0.8)), top: plain(37, { tone: 0.46 }), topTo: BW.r0 - 0.02, id: 'pc', tag: 'ped', dens: 1.0 }));

  // ---- the basin. Underneath: a lily's petals, two to each tenth, in low relief
  const bowlProf = [[BW.r0, BW.y0], [0.66, 0.95], [0.84, 1.0], [1.0, 1.045], [1.13, 1.08], [BW.R, BW.yb]];
  const SEGB = 10, Sseg = TAU * BW.R / SEGB;
  const petalF = (f, ctx) => {
    FX.stone(f, ctx, { seed: 50, tone: 0.56, var: 0.5, grain: 0.3, rough: 0.0003, pits: 22, cracks: 0.25, wear: 0.6, moss: 0.3 });
    const T = 0.82, u = ctx.s / Sseg, v = ctx.t / T;   // u 0..1 across the tenth, v 0..1 from the pedestal out to the rim
    for (const [c0, big] of [[0.25, 0], [0.75, 1], [0, 0], [1, 0]]) {
      const half = (big ? 0.27 : 0.2) * (0.25 + 0.75 * sin(min(1, v * 1.05) * PI * 0.92)), x = (u - c0) * Sseg;
      const len = big ? 0.98 : 0.8, d = abs(x) - half * Sseg * (v < len ? 1 : 0) + (v > len ? (v - len) * 2 : 0);
      if (v < len + 0.02) { FX.relief(f, d, big ? 0.004 : 0.003); FX.engrave(f, abs(d), 0.004, 0.001, 0.25); if (abs(x) < 0.004 && v > 0.15 && v < len - 0.08) FX.engrave(f, abs(x), 0.003, 0.0008); }
    }
  };
  L.push(...lathe({ profile: bowlProf, seg: SEGB, field: petalF, id: 'bw', tag: 'basin', dens: 1.1, edges: { t0: 'inner', t1: 'seam' } }));
  // the outer wall: the moon's ten phases, full at the front (+z) and new at the back, each in a silver ring
  const yb = BW.yb, H = BW.yr - BW.yb;
  const bandP = (s, t) => { const th = s / BW.R; return [BW.R * sin(th), yb + t, BW.R * cos(th)]; };
  const bandF = (f, ctx) => {
    FX.stone(f, ctx, { seed: 60, tone: 0.55, var: 0.5, grain: 0.3, rough: 0.0003, pits: 20, cracks: 0.25, wear: 1.0, moss: 0.2, margin: 0.015 });
    let th = ctx.s / BW.R; th = ((th + PI) % TAU + TAU) % TAU - PI;            // -pi..pi, 0 at the front
    const k = round(th / (36 * DEG)), dth = th - k * 36 * DEG, x = dth * BW.R, y = ctx.t - H * 0.5, r = 0.058;
    const kk = ((k % 10) + 10) % 10, ph = [1, 0.8, 0.5, 0.25, 0.08, 0, 0.08, 0.25, 0.5, 0.8][kk], waxing = kk >= 5;
    // the disc: its dark part recessed, its lit part silver, a silver ring round it
    const disc = hypot(x, y) - r;
    if (disc < 0) { FX.carve(f, disc, 0.002, 0.35, 0); const lit = moonLit(x, y, r, ph, waxing); if (lit < 0) { f.d -= 0.0015 * FX.sst(0, -0.003, lit); f.metal = max(f.metal, FX.sst(0.0005, -0.0015, lit)); f.glow = max(f.glow, 0.9 * FX.sst(0.0005, -0.002, lit)); } }
    FX.inlay(f, abs(disc - 0.014), 0.008, 0.8);
    // between the moons: a five-pointed star above and below a ripple line
    const xm = (dth - (dth > 0 ? 18 : -18) * DEG) * BW.R;
    FX.carve(f, FX.starD(xm, y - 0.035, 0.018, 0.008, 5, 0), 0.002, 0.4, 0.7);
    FX.engrave(f, abs(y + 0.03 + 0.006 * sin(ctx.s * 60)), 0.005, 0.0012, 0.4);
    FX.engrave(f, abs(ctx.t - 0.012), 0.005, 0.0012); FX.inlay(f, abs(ctx.t - (H - 0.014)), 0.008, 0.7);
  };
  // ten pieces (one per moon), so the atlas packs them well; each keeps the angle it covers
  const Sb = TAU * BW.R / 10;
  for (let k = 0; k < 10; k++) { const s0 = (k - 0.5) * Sb; L.push(...strip({ S: Sb, T: H, nu: 8, nv: 1, P: (s, t) => bandP(s0 + s, t), field: (f, ctx) => bandF(f, { ...ctx, s: ctx.s + s0, ed: ctx.ed }), id: 'bb' + k, tag: 'basin', dens: 1.5, edges: { s0: 'seam', s1: 'seam', t0: 'seam', t1: 'edge' } })); }
  // the rim: a flat ring with a silver line and a ring of runes, and the short wall inside down to the water
  const rimP = (s, t) => { const th = s / BW.R, rr = BW.R - t; return [rr * sin(th), BW.yr, rr * cos(th)]; };
  const RW = BW.R - BW.ri;
  const rimF = (f, ctx) => {
    FX.stone(f, ctx, { seed: 64, tone: 0.58, var: 0.45, grain: 0.3, rough: 0.0003, pits: 20, cracks: 0.2, wear: 1.2, moss: 0.25, mossOpen: 0.15 });
    FX.inlay(f, abs(ctx.t - 0.03), 0.01, 0.8); FX.runes(f, ctx.s, ctx.t, 0.055, 0.05, 11, 0.045);
    let th = ctx.s / BW.R; th = ((th + PI) % TAU + TAU) % TAU - PI; const k = round(th / (36 * DEG)), x = (th - k * 36 * DEG) * BW.R;
    FX.carve(f, FX.starD(x, ctx.t - 0.08, 0.03, 0.013, 10, 0), 0.002, 0.4, 0.9);
  };
  { const Sr = TAU * BW.R / 10; L.push(...strip({ S: Sr, T: RW, nu: 8, nv: 1, P: (s, t) => rimP(s - Sr / 2, t), field: (f, ctx) => rimF(f, { ...ctx, s: ctx.s - Sr / 2 }), id: 'br', tag: 'basin', dens: 1.4, inst: Array.from({ length: 10 }, (_, k) => rotY(k * 36 * DEG)), edges: { s0: 'seam', s1: 'seam', t0: 'edge', t1: 'edge' } })); }
  L.push(...lathe({ profile: [[BW.ri, BW.yr], [BW.ri - 0.01, BW.yr - 0.05], [BW.ri - 0.02, BW.water - 0.03]], seg: 10, field: (f, ctx) => { plain(66, { tone: 0.42, moss: 0.6, mossOpen: 0.3, wear: 0.4 })(f, ctx); f.moss = max(f.moss, 0.6 * FX.sst(0.06, 0.1, ctx.t)); }, id: 'bi', tag: 'basin', dens: 0.6, edges: { t0: 'edge', t1: 'inner' } }));

  // ---- ten slender columns, spiral-fluted, on stepped bases with lily capitals
  const places = colPlaces();
  const cb = CL.base;
  multi(nBlock({ n: 10, R: 0.19, y0: cb[0], y1: cb[1], side: all(plain(70, { tone: 0.5, margin: 0.012 }), cutLine(0.05, 0.005, 0.001)), top: plain(71, { tone: 0.5, mossOpen: 0.3 }), topTo: 0.15, id: 'cb0', tag: 'cols', dens: 1.2 }), places).forEach(c => L.push(c));
  multi(nBlock({ n: 10, R: 0.15, y0: cb[1], y1: cb[2], side: all(plain(72, { tone: 0.52 }), goldLine(0.035, 0.008, 0.8)), top: plain(73, { tone: 0.5 }), topTo: CL.rs + 0.01, id: 'cb1', tag: 'cols', dens: 1.2 }), places).forEach(c => L.push(c));
  // the column's lathe measures s at its widest radius: match the flute period to it so the flutes meet at the seams
  const SEGC = 6, Rref = max(...Array.from({ length: 9 }, (_, i) => CL.rs * (1 + 0.05 * sin(i / 8 * PI)) * (1 - 0.1 * i / 8))), Sc = TAU * Rref / SEGC;
  const shaftC = (f, ctx) => {
    FX.stone(f, ctx, { seed: 74, tone: 0.56, var: 0.45, grain: 0.3, rough: 0.0003, pits: 20, cracks: 0.3, wear: 0.4, moss: 0.4, mossOpen: 0.15 * FX.sst(0.4, 0, ctx.t) });
    // one spiral flute to each sixth, so the flutes wind round the shaft; a silver thread in every other one
    const q = ((ctx.s + ctx.t * 0.22) % Sc + Sc) % Sc, d = abs(q - Sc / 2);
    FX.engrave(f, d, Sc * 0.62, 0.003, 0, 0.4);
    FX.inlay(f, min(q, Sc - q), 0.0035, 0.6);
  };
  const colProf = Array.from({ length: 9 }, (_, i) => [CL.rs * (1 + 0.05 * sin(i / 8 * PI)) * (1 - 0.1 * i / 8), CL.shaft[0] + (CL.shaft[1] - CL.shaft[0]) * i / 8]);
  multi(lathe({ profile: colProf, seg: SEGC, nu: 2, nv: 4, field: shaftC, id: 'cs', tag: 'cols', dens: 1.2, edges: { t0: 'inner', t1: 'inner' } }), places).forEach(c => L.push(c));
  const cp = CL.cap;
  multi(lathe({ profile: [[CL.rs * 0.9, cp[0]], [CL.rs * 1.05, cp[0] + 0.04], [0.11, cp[0] + 0.1], [0.15, cp[0] + 0.15], [0.17, cp[1]]], seg: 10, nu: 1, nv: 3, id: 'cc', tag: 'cols', dens: 1.2, edges: { t0: 'inner', t1: 'seam' },
    field: (f, ctx) => { FX.stone(f, ctx, { seed: 76, tone: 0.56, var: 0.4, rough: 0.0003, pits: 18, wear: 0.4, moss: 0.2 }); const Sx = TAU * 0.17 / 10, u = ctx.s / Sx; const d = abs(u - 0.5) * Sx - 0.045 * FX.sst(0, 0.18, ctx.t); FX.relief(f, d, 0.003); FX.engrave(f, abs(d), 0.003, 0.001, 0.3); } }), places).forEach(c => L.push(c));
  multi(nBlock({ n: 10, R: 0.2, y0: CL.aba[0], y1: CL.aba[1], side: all(plain(78, { tone: 0.54 }), goldLine(0.04, 0.008, 0.9)), top: plain(79, { tone: 0.55, mossOpen: 0.4 }), underTo: 0.16, under: plain(80, { tone: 0.4 }), id: 'ca', tag: 'cols', dens: 1.2, topSub: 0 }), places).forEach(c => L.push(c));
  return L;
}

export const SIZE = [2048, 2048], GROUND = 0, AO_FAR = 2.4, HI_STEP = 0.0028;
export const META = {
  floorY: B.steps[2].y1, floorR: B.steps[2].R * cos(PI / 10) - 0.12,
  steps: B.steps.map(t => ({ R: t.R, y: t.y1 })),
  rimY: BW.yr, rimR: BW.R, rimIn: BW.ri, waterY: BW.water, waterR: BW.ri - 0.02,
  cols: Array.from({ length: CL.n }, (_, k) => { const a = (18 + 36 * k) * DEG; return [sin(a) * CL.r, CL.aba[1], cos(a) * CL.r, a]; }),
  colR: CL.r, colTop: CL.aba[1], colBase: CL.base[2], colShaftR: CL.rs,
  corners: Array.from({ length: 10 }, (_, k) => { const an = (18 + 36 * k) * DEG, R = B.steps[2].R - 0.22; return [sin(an) * R, B.steps[2].y1, cos(an) * R]; }),
};
