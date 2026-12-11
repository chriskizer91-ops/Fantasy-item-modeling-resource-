// A05 · The Sun Shrine of the Mesas (Red Mesas, fierce and grand). A square three-tier ziggurat of red sandstone with
// battered walls, every face set with a turquoise mosaic ten-pointed star and topped by a carved step-fret band; a fire
// plinth with copper suns on the top; behind it a great rayed sun stele with copper rings; two square fire pillars
// flanking the front.
import { FX, nBlock, box, slab, pillar, plain, all, goldStar, runeBand, goldLine, cutLine, grounded, at, DEG } from './shapes.js';
const { abs, hypot, max, min, sin, cos, atan2, PI, round, floor, SQRT2 } = Math;

// half-widths (hw) at the foot and the top of each tier's wall; R is the corner radius nBlock wants
const tier = (hw0, hw1, y0, y1) => ({ hw0, hw1, R: hw0 * SQRT2, R1: hw1 * SQRT2, y0, y1 });
export const B = {
  tiers: [tier(2.2, 2.08, -0.15, 0.95), tier(1.55, 1.46, 0.95, 1.85), tier(0.98, 0.9, 1.85, 2.7)],
  plinth: { hw: 0.42, y0: 2.7, y1: 3.0 },
  sun: { cy: 3.88, z0: -0.9, z1: -0.66, R: 0.98, R2: 0.8, r: 0.66, foot: { w: 0.56, d: 0.3, y1: 2.98, z: -0.78 } },
  pil: { x: 2.85, z: 1.05, bw: 0.62, pw: 0.44, cw: 0.6, y0: 0, yb: 0.34, yc: 1.6, y1: 1.82 },
};
const T = B.tiers, S = B.sun;

// a turquoise mosaic ten-pointed star, centred at (cs, ct): the stone set with small tiles, dark matrix between them,
// a deep groove round it and a ring of turquoise dots
function mosaicStar(cs, ct, R, r) {
  return (f, ctx) => {
    const x = ctx.s - cs, y = ctx.t - ct, sd = FX.starD(x, y, R, r, 10, 0), rr = hypot(x, y);
    if (sd < 0.004) {
      FX.inlay(f, max(0, sd + 0.004), 0.008, 0.75);
      // tiles: rings and spokes, offset each ring, so the star reads as many small stones
      const ring = 0.034, k = floor(rr / ring), a = atan2(x, y), seg = max(6, round(TAU_ * (k + 0.5) * ring / 0.034)), q = (a / TAU_ * seg + (k % 2) * 0.5);
      const dr = abs(rr - (k + 0.5) * ring) - ring / 2, da = abs(q - round(q)) * TAU_ * rr / seg;
      const line = min(-dr, da); if (line < 0.0028 && rr > 0.02) { f.metal *= 0.25; f.d += 0.0012; f.ink *= 0.7; f.glow *= 0.4; }
      if (rr < 0.05) { f.metal = 1; f.glow = 1.1; }
      f.tone += 0.25 * FX.noise(ctx.p[0] * 60, ctx.p[1] * 60, ctx.p[2] * 60);
    }
    FX.engrave(f, abs(sd - 0.014), 0.01, 0.0022, 0.5);
    for (let i = 0; i < 10; i++) { const an = (i + 0.5) * PI / 5, d = hypot(x - sin(an) * (r + 0.05), y - cos(an) * (r + 0.05)); if (d < 0.02) FX.inlay(f, d, 0.026, 0.9); }
  };
}
const TAU_ = 2 * PI;
// a step-fret (stepped zigzag) band between t0 and t0 + h, engraved; s along it, one rise and fall every `pitch`
const fretBand = (t0, h, pitch = 0.24) => {
  const lv = [0, 1, 2, 2, 1, 0], seg = [];
  for (let j = 0; j < 6; j++) { const x0 = j / 6, x1 = (j + 1) / 6, y = 0.15 + 0.35 * lv[j], yn = 0.15 + 0.35 * lv[(j + 1) % 6]; seg.push([x0, y, x1, y]); if (yn !== y) seg.push([x1, y, x1, yn]); }
  return (f, ctx) => {
    const v = ctx.t - t0; if (v < -0.01 || v > h + 0.01) return;
    FX.engrave(f, abs(v), 0.008, 0.0016, 0.2); FX.engrave(f, abs(v - h), 0.008, 0.0016, 0.2);
    const u = ((ctx.s / pitch) % 1 + 1) % 1; let d = 9;
    for (const [x0, y0, x1, y1] of seg) for (const sh of [-1, 0, 1]) d = min(d, FX.segD((u + sh) * pitch, v, x0 * pitch, y0 * h, x1 * pitch, y1 * h));
    FX.engrave(f, d, 0.008, 0.0018, 0.45);
  };
};

export function charts() {
  const L = [];
  // ---- the three tiers: battered ashlar walls, a turquoise star on every face, a step-fret band up top
  T.forEach((ti, i) => {
    const H = hypot(ti.y1 - ti.y0, ti.hw0 - ti.hw1), w = 2 * ti.hw0, nxt = T[i + 1], sR = min(0.4, H * 0.36);
    const wall = (f, ctx) => {
      const cs = w / 2, ct = H * 0.44, inStar = hypot(ctx.s - cs, ctx.t - ct) < sR + 0.08;
      FX.stone(f, ctx, { seed: 10 + i, tone: 0.5, var: 0.9, grain: 0.5, rough: 0.0007, pits: 34, margin: 0.03, cracks: 0.9, wear: 1.2, moss: 0.5, tool: { a: 0.25 + i, pitch: 0.013, depth: 0.0008 } });
      // ashlar courses, broken round the star
      if (!inStar && ctx.t < H - 0.2) {
        const course = 0.3, row = floor(ctx.t / course), jt = abs(ctx.t - round(ctx.t / course) * course); if (ctx.t > 0.03) FX.joint(f, jt, 0.004, 0.4, ctx.p);
        const off = (row % 2) * 0.33, js = abs(ctx.s + off - round((ctx.s + off) / 0.66) * 0.66); FX.joint(f, js, 0.004, 0.4, ctx.p);
      }
      FX.joint(f, abs(ctx.t - (H - 0.2)), 0.004, 0.3, ctx.p);
      mosaicStar(cs, ct, sR, sR * 0.48)(f, ctx);
      fretBand(H - 0.17, 0.12)(f, ctx);
      if (i === 0) grounded(0, 0.22, 4)(f, ctx);
    };
    const tread = (f, ctx) => { plain(30 + i, { tone: 0.56, pits: 30, joint: 0.0035, moss: 0.5, mossOpen: 0.2, cracks: 0.8, tool: { a: 0, pitch: 0.014, depth: 0.0007 } })(f, ctx); FX.engrave(f, abs(ctx.t - 0.05), 0.006, 0.0014, 0.4); };
    if (nxt) L.push(...nBlock({ n: 4, R: ti.R, R1: ti.R1, y0: ti.y0, y1: ti.y1, side: wall, top: tread, topTo: nxt.R, id: 't' + i, tag: 'tier' + i, dens: 0.75 + i * 0.08, topDens: 0.8 }));
    else {
      // the summit: a sun of engraved rays round the fire plinth, and a turquoise border
      const top = (f, ctx) => {
        const { s, t } = ctx, r = hypot(s, t), a = atan2(s, t);
        FX.stone(f, ctx, { seed: 40, tone: 0.55, var: 0.7, grain: 0.4, rough: 0.0005, pits: 26, cracks: 0.6, wear: 1, joint: 0.0035, moss: 0.3 });
        FX.engrave(f, abs(r - 0.66), 0.01, 0.0018, 0.5); FX.inlay(f, abs(r - 0.72), 0.02, 0.8);
        if (r > 0.74) { const k = round(a / (15 * DEG)); FX.engrave(f, abs(sin(a - k * 15 * DEG) * r), 0.008, 0.0016, 0.4); }
        FX.inlay(f, abs(max(abs(s), abs(t)) - (ti.hw1 - 0.06)), 0.022, 0.7);
      };
      L.push(...nBlock({ n: 4, R: ti.R, R1: ti.R1, y0: ti.y0, y1: ti.y1, side: wall, top, id: 't' + i, tag: 'tier' + i, dens: 0.95, topDens: 1.0, topSub: 3 }));
    }
  });

  // ---- the fire plinth on the summit: copper suns in its faces (the copper palette)
  const Pl = B.plinth, Pw = 2 * Pl.hw;
  L.push(...nBlock({ n: 4, R: Pl.hw * SQRT2, y0: Pl.y0, y1: Pl.y1, pal: 1, id: 'fp', tag: 'plinth', dens: 1.2, topDens: 1.0,
    side: (f, ctx) => { plain(50, { tone: 0.5, margin: 0.02 })(f, ctx); const x = ctx.s - Pw / 2, y = ctx.t - (Pl.y1 - Pl.y0) / 2, r = hypot(x, y); FX.inlay(f, abs(r - 0.07), 0.018, 1); FX.inlay(f, max(0, r - 0.035), 0.01, 1.2); if (r > 0.09 && r < 0.13) { const a = atan2(x, y), k = round(a / (30 * DEG)); FX.inlay(f, abs(sin(a - k * 30 * DEG) * r), 0.01, 0.9); } FX.inlay(f, abs(ctx.t - 0.03), 0.01, 0.6); },
    top: (f, ctx) => { plain(51, { tone: 0.35, wear: 1, cracks: 0.6 })(f, ctx); const r = hypot(ctx.s, ctx.t); f.tone -= 0.25 * FX.sst(0.3, 0.05, r); FX.inlay(f, abs(r - 0.33), 0.014, 0.8); } }));

  // ---- the great sun stele behind the fire: a rayed slab, copper rings, a sunken disc for the copper sun
  const sunPts = []; for (let i = 0; i < 48; i++) { const a = PI / 2 + i * 2 * PI / 48, r = i % 2 ? S.r : (i % 4 ? S.R2 : S.R); sunPts.push([cos(a) * r, S.cy + sin(a) * r]); }
  const sunF = (f, ctx) => {
    const x = ctx.s, y = ctx.t - S.cy, r = hypot(x, y), a = atan2(x, y);
    FX.stone(f, ctx, { seed: 60, tone: 0.52, var: 0.8, grain: 0.45, rough: 0.0006, pits: 30, cracks: 0.8, wear: 1.3, margin: 0.03, moss: 0.3 });
    FX.carve(f, r - 0.46, 0.006, 0.6, 0);
    FX.inlay(f, abs(r - 0.5), 0.022, 1.1); FX.inlay(f, abs(r - 0.62), 0.014, 0.8);
    FX.runes(f, a * 0.56, r, 0.53, 0.06, 21, 0.06);
    if (r > 0.64) { const k = round(a / (7.5 * DEG)), da = a - k * 7.5 * DEG; FX.engrave(f, abs(sin(da) * r), k % 2 ? 0.008 : 0.014, 0.002, k % 2 ? 0.3 : 0.7); }
  };
  L.push(...slab({ outline: sunPts, z0: S.z0, z1: S.z1, id: 'sun', tag: 'sun', pal: 1, dens: 1.0, sideDens: 0.55, front: sunF, back: plain(62, { tone: 0.45, wear: 1.3, cracks: 0.9 }), side: plain(63, { tone: 0.5, wear: 1.3 }) }));
  L.push(...box({ w: S.foot.w, d: S.foot.d, y0: Pl.y0, y1: S.foot.y1, place: at(0, 0, S.foot.z), id: 'sfoot', tag: 'sun', pal: 1, front: all(plain(64, { tone: 0.48 }), goldLine(0.2, 0.014, 0.7)), top: plain(65, { tone: 0.5 }) }));

  // ---- two square fire pillars flanking the front, each with a turquoise star and a step-fret band
  const P = B.pil;
  for (const sx of [-1, 1]) {
    L.push(...pillar({ bw: P.bw, pw: P.pw, cw: P.cw, y0: P.y0 - 0.1, yb: P.yb, yc: P.yc, y1: P.y1, place: at(sx * P.x, 0, P.z), id: 'pl' + (sx < 0 ? 'L' : 'R'), tag: 'pillar',
      base: all(plain(70, { tone: 0.48 }), cutLine(0.3, 0.012, 0.003), grounded(0, 0.2, 7)),
      shaft: (f, ctx) => { plain(72, { tone: 0.52, course: 0.4, tool: { a: 0.7, pitch: 0.013, depth: 0.0008 } })(f, ctx); mosaicStar(P.pw / 2, 0.82, 0.17, 0.08)(f, ctx); fretBand(1.08, 0.1, 0.147)(f, ctx); },
      cap: all(plain(74, { tone: 0.5 }), fretBand(0.05, 0.11, 0.2)), ledge: plain(75, { tone: 0.5, mossOpen: 0.2 }) }));
  }
  return L;
}

export const SIZE = [2048, 2048], GROUND = 0, AO_FAR = 2.6, HI_STEP = 0.0028;
export const META = {
  tiers: T.map(t => ({ hw: t.hw1, y: t.y1, foot: t.hw0, y0: t.y0 })),
  plinth: { y: B.plinth.y1, hw: B.plinth.hw }, sun: { cy: S.cy, z: S.z1, R: S.R },
  pillars: [-1, 1].map(sx => [sx * B.pil.x, B.pil.y1, B.pil.z]), pilCw: B.pil.cw,
};
