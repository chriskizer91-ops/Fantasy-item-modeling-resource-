// A03 · The Bell of Vows (the Heartwood, tender and solemn). A gothic stone canopy on a two-step ten-sided dais: four
// corner piers on clustered pillars, a pointed arch in each of the four sides with carved spandrels (a bell in the
// front, an oak in the others), a cornice with runes, four little pinnacles and an eight-sided spire of carved scales.
// Under it, a ten-sided altar table; the bronze bell, its rope, the oak roots and everything else are in the dressing.
import { FX, nBlock, prismSides, box, arch, pillar, slab, plain, all, goldStar, moonBand, runeBand, goldLine, cutLine, grounded, ngonInside, at, rotY, DEG } from './shapes.js';
const { abs, hypot, max, min, sin, cos, atan2, sqrt, pow, PI, floor, round } = Math;

export const B = {
  dais: [{ R: 2.72, y0: -0.3, y1: 0.12 }, { R: 2.38, y0: 0.12, y1: 0.3 }],
  PX: 1.25, pw: 0.3, bw: 0.46, cw: 0.42, base: [0.3, 0.6], cap: [1.72, 1.9], w: 0.28, d: 0.3, c: 0.4,
  top: 3.75, cornice: [3.75, 3.9], spire: [3.9, 4.95],
  table: { plinth: { R: 0.78, y0: 0.3, y1: 0.42 }, body: { R: 0.58, y0: 0.42, y1: 0.94 }, top: { R: 0.74, y0: 0.94, y1: 1.05 } },
};
const PX = B.PX, SPAN = PX - B.pw / 2, SPRING = B.cap[1];
const multi = (list, places) => { for (const c of list) c.inst = places.flatMap(P => c.inst.map(m => P.clone().multiply(m))); return list; };
const SIDES = [rotY(0), rotY(PI / 2), rotY(PI), rotY(-PI / 2)];
const CORNERS = [[1, 1], [1, -1], [-1, 1], [-1, -1]].map(([x, z]) => at(x * PX, 0, z * PX));

// an oak leaf, lying along +u from (0, 0), length L, half-width W: signed distance (negative inside)
export function oakD(u, v, L, W, lobes = 3.5) {
  if (u < -0.01 || u > L + 0.01) return hypot(min(abs(u), abs(u - L)), v) + 0.002;
  const q = max(0, min(1, u / L)), w = W * pow(sin(PI * min(1, q * 1.08 + 0.04)), 0.7) * (0.82 + 0.18 * cos(q * lobes * 2 * PI));
  return abs(v) - w;
}
// a bell's outline: signed distance, mouth at y = 0, height h
function bellD(x, y, h) {
  const q = y / h; if (q < 0) return max(-y, abs(x) - h * 0.44);
  if (q > 0.84) return hypot(x, y - 0.84 * h) - 0.2 * h;
  const r = h * (0.2 + 0.24 * Math.pow(1 - q, 4) + 0.02 * (q < 0.06 ? 1 : 0)); return abs(x) - r;
}

export function charts() {
  const L = [];
  // ---- the dais: two ten-sided steps, heavy with moss (the oak's roots grip it, in the dressing)
  const riser = v => all(plain(10 + v, { tone: 0.46, pits: 50, tool: { a: 0.9, pitch: 0.011, depth: 0.0007 }, cuts: 0.55, moss: 1.0 }), grounded(0, 0.2, 3));
  const tread = plain(14, { tone: 0.5, pits: 50, joint: 0.0035, moss: 1.0, mossOpen: 0.55, tool: { a: 0, pitch: 0.012, depth: 0.0008 } });
  L.push(...nBlock({ n: 10, R: B.dais[0].R, y0: B.dais[0].y0, y1: B.dais[0].y1, side: riser, variants: 2, top: tread, topTo: B.dais[1].R, id: 'd0', tag: 'dais', dens: 0.7 }));
  const floor_ = (f, ctx) => {
    const { s, t } = ctx, r = hypot(s, t), an = atan2(s, -t);
    FX.stone(f, ctx, { seed: 21, tone: 0.45, var: 0.6, grain: 0.35, rough: 0.00035, pits: 26, cracks: 0.6, wear: 1, joint: 0.0035, moss: 0.9, mossOpen: 0.5 * FX.sst(1.3, 2.1, r) + 0.1 });
    // flagstones laid in a square under the canopy, rings outside it
    const sq = max(abs(s), abs(t));
    if (sq < PX - 0.2) { for (const g of [-0.5, 0, 0.5]) { FX.joint(f, abs(s - g), 0.0035, 0.5, ctx.p); FX.joint(f, abs(t - g), 0.0035, 0.5, ctx.p); } }
    else { FX.joint(f, abs(sq - (PX - 0.2)), 0.0035, 0.6, ctx.p); FX.joint(f, abs(r - 2.0), 0.0035, 0.6, ctx.p); const k = round(an / (36 * DEG)), da = an - k * 36 * DEG; FX.joint(f, abs(sin(da) * r), 0.0035, 0.5, ctx.p); }
    // old gold: a square border, a ring of carved acorns and oak leaves round it, the ten-pointed star under the table
    FX.inlay(f, abs(sq - (PX - 0.28)), 0.02, 0.7);
    const sd = FX.starD(s, t, 1.0, 0.62, 10, 0); FX.inlay(f, abs(sd), 0.03, 0.6); FX.engrave(f, abs(sd + 0.06), 0.006, 0.0014, 0.4);
    for (let k = 0; k < 20; k++) { const a = (k + 0.5) * 18 * DEG, cx = sin(a) * 1.9, cy = -cos(a) * 1.9, x = s - cx, y = t - cy, ca = cos(a), sa = sin(a), u = x * sa - y * ca, v = x * ca + y * sa;
      if (k % 2) FX.carve(f, oakD(u + 0.07, v, 0.14, 0.04), 0.002, 0.45, 0.5); else { FX.carve(f, hypot(u, v * 1.2) - 0.024, 0.0022, 0.45, 0.5); FX.carve(f, hypot(u + 0.02, v) - 0.026, 0.0015, 0.35, 0); } }
    FX.inlay(f, abs(ngonInside(10, B.dais[1].R, s, t) - 0.08), 0.022, 0.6);
    if (hypot(s, t) < 0.7) { f.glow = 0; }
  };
  L.push(...nBlock({ n: 10, R: B.dais[1].R, y0: B.dais[1].y0, y1: B.dais[1].y1, side: v => all(plain(12 + v, { tone: 0.46, pits: 40, margin: 0.03, moss: 0.9 }), runeBand(0.06, 0.07, 5 + v)), variants: 2, top: floor_, id: 'd1', tag: 'dais', dens: 0.8, topDens: 1.0, topSub: 4 }));

  // ---- the table: plinth, body (a bell and an oak leaf carved in turn), overhanging slab with two rings and the star
  const T = B.table;
  L.push(...nBlock({ n: 10, R: T.plinth.R, y0: T.plinth.y0, y1: T.plinth.y1, side: plain(30, { tone: 0.44, margin: 0.02, moss: 0.9 }), top: plain(31, { tone: 0.48, mossOpen: 0.3, moss: 0.8 }), topTo: T.body.R, id: 'tp', tag: 'table', dens: 0.9 }));
  const bodyF = v => (f, ctx) => {
    const H = T.body.y1 - T.body.y0, w = 2 * T.body.R * sin(PI / 10), x = ctx.s - w / 2, y = ctx.t - H * 0.42;
    plain(32 + v, { tone: 0.48, var: 0.55, pits: 30, margin: 0.02, cracks: 0.4, moss: 0.8 })(f, ctx);
    FX.engrave(f, abs(ctx.t - 0.05), 0.005, 0.0012); FX.inlay(f, abs(ctx.t - (H - 0.05)), 0.01, 0.7);
    if (v === 0) { const d = bellD(x, y + 0.12, 0.24); FX.carve(f, d, 0.005, 0.5, 0.15); FX.inlay(f, abs(d + 0.012), 0.006, 1); FX.carve(f, hypot(x, y + 0.14) - 0.02, 0.006, 0.6, 0.6); }
    else { const a = 0.35; const u = x * sin(a) + y * cos(a), vv = x * cos(a) - y * sin(a); const d = oakD(u + 0.13, vv, 0.26, 0.07); FX.carve(f, d, 0.004, 0.5, 0.15); FX.inlay(f, abs(d + 0.008), 0.005, 0.8); FX.engrave(f, abs(vv) + (abs(u) > 0.12 ? 1 : 0), 0.004, 0.001, 0.5); FX.carve(f, hypot(x - 0.06, y + 0.12) - 0.022, 0.004, 0.5, 0.6); }
    FX.runes(f, ctx.s, ctx.t, H - 0.15, 0.05, 3 + v, 0.04);
  };
  L.push(...nBlock({ n: 10, R: T.body.R, y0: T.body.y0, y1: T.body.y1, side: bodyF, variants: 2, top: false, id: 'tb', tag: 'table', dens: 1.25 }));
  const topF = (f, ctx) => {
    const { s, t } = ctx, r = hypot(s, t);
    FX.stone(f, ctx, { seed: 45, tone: 0.4, var: 0.5, grain: 0.35, rough: 0.0003, pits: 22, cracks: 0.35, wear: 1.0, moss: 0.3 });
    goldStar(0, 0, 0.52, 0.32, { w: 0.022 })(f, ctx);
    FX.inlay(f, abs(ngonInside(10, T.top.R, s, t) - 0.045), 0.018);
    // two rings, linked: the vow
    FX.engrave(f, abs(hypot(s - 0.07, t) - 0.12), 0.012, 0.002, 1); FX.engrave(f, abs(hypot(s + 0.07, t) - 0.12), 0.012, 0.002, 1);
    FX.inlay(f, abs(r - 0.6), 0.008, 0.5);
  };
  L.push(...nBlock({ n: 10, R: T.top.R, y0: T.top.y0, y1: T.top.y1, side: all(plain(40, { tone: 0.5 }), goldLine(0.055, 0.012)), top: topF, underTo: T.body.R, under: plain(41, { tone: 0.32 }), id: 'tt', tag: 'table', dens: 1.0, topDens: 1.4, topSub: 3 }));

  // ---- the four corner pillars: base, a shaft carved as a cluster of shafts, an oak-leaf capital
  const ashlar = (seed) => plain(seed, { tone: 0.5, course: 0.36, tool: { a: 0.7, pitch: 0.012, depth: 0.0007 }, moss: 0.8 });
  const shaftF = (f, ctx) => {
    ashlar(52)(f, ctx);
    // three rolls on each face: grooves between them, and the middle one with an old-gold fillet
    for (const g of [B.pw * 0.25, B.pw * 0.75]) FX.engrave(f, abs(ctx.s - g), 0.016, 0.004, 0, 0.5);
    FX.inlay(f, abs(ctx.s - B.pw / 2), 0.006, 0.5);
  };
  const capF = (f, ctx) => {
    plain(55, { tone: 0.5, moss: 0.6 })(f, ctx);
    for (let k = 0; k < 3; k++) { const cx = B.cw * (k + 0.5) / 3, x = ctx.s - cx, y = ctx.t - 0.09, a = PI / 2 + (k - 1) * 0.45; const u = x * cos(a) + y * sin(a), v = -x * sin(a) + y * cos(a); FX.relief(f, oakD(u + 0.06, v, 0.12, 0.035), 0.004); FX.engrave(f, abs(v) + (abs(u) > 0.05 ? 1 : 0), 0.003, 0.001); }
    FX.inlay(f, abs(ctx.t - 0.165), 0.008, 0.7);
  };
  multi(pillar({ bw: B.bw, pw: B.pw, cw: B.cw, y0: B.base[0], yb: B.base[1], yc: B.cap[0], y1: B.cap[1], id: 'pl', tag: 'pillar',
    base: all(plain(50, { tone: 0.46, moss: 1.0 }), cutLine(0.22, 0.016, 0.004), cutLine(0.26), grounded(0.3, 0.12, 4)), shaft: shaftF, cap: capF, ledge: plain(57, { tone: 0.48, mossOpen: 0.5, moss: 1 }) }), CORNERS).forEach(c => L.push(c));
  // corner piers above the capitals, up to the cornice: ashlar with a niche-like lancet cut in each face
  const pierF = (f, ctx) => { plain(58, { tone: 0.5, course: 0.31, moss: 0.7 })(f, ctx); const x = ctx.s - 0.18, y = ctx.t - 0.95; const d = max(abs(x) - 0.05, -(y + 0.35), (y > 0 ? hypot(x + 0.05 * (x > 0 ? -1 : 1) * 0, y) - 0.05 : -1)); FX.carve(f, max(abs(x) - 0.045, max(-(y + 0.4), y > 0 ? hypot(abs(x) + 0.03, y) - 0.075 : -1)), 0.006, 0.6, 0.35); void d; };
  multi(box({ w: 0.36, d: 0.36, y0: B.cap[1], y1: B.top, front: pierF, top: false, id: 'pr', tag: 'pillar', dens: 0.8 }), CORNERS).forEach(c => L.push(c));

  // ---- the four pointed arches, and the spandrel walls above them
  const archF = (seed) => (f, ctx) => {
    const S = A0.S_mid;
    FX.stone(f, ctx, { seed, tone: 0.5, var: 0.8, grain: 0.5, rough: 0.0006, pits: 40, margin: 0.025, cracks: 0.8, wear: 1.1, moss: 0.8 });
    const u = ctx.s / S, n = 7, q = u * n, j = abs(q - round(q)) * S / n; FX.joint(f, j, 0.0045, 0.6, ctx.p);
    const cu = (floor(q) + 0.5) / n, du = (u - cu) * S, dv = ctx.t - B.w / 2;
    if (floor(q) % 2 === 0) FX.carve(f, oakD(du + 0.07, dv, 0.14, 0.045), 0.004, 0.5, 0.2); else { FX.carve(f, hypot(du, dv * 1.15) - 0.028, 0.004, 0.5, 0.2); FX.carve(f, hypot(du, dv + 0.026) - 0.03, 0.002, 0.3, 0); }
    FX.inlay(f, abs(ctx.t - 0.035), 0.01, 0.7); FX.engrave(f, abs(ctx.t - (B.w - 0.04)), 0.006, 0.0014, 0.3);
  };
  const A0 = arch({ span: SPAN, c: B.c, spring: SPRING, w: B.w, d: B.d, z: PX });
  const ar = arch({ span: SPAN, c: B.c, spring: SPRING, w: B.w, d: B.d, z: PX, id: 'ar', dens: 0.85, front: archF(60), under: plain(62, { tone: 0.4, moss: 0.6 }), over: plain(63, { tone: 0.4 }) });
  ar.charts[2].dens = 0.12;   // the extrados is buried in the spandrel wall
  multi(ar.charts, SIDES).forEach(c => L.push(c));
  // the spandrel: the wall from the arch's back up to the cornice, between the piers
  const ext = []; for (let i = 0; i <= 24; i++) { const [x, y] = A0.pt(i / 24, B.w - 0.012); if (x > -PX) ext.push([x, y]); }
  const y0e = ext[0][1], outline = [[-PX, y0e], ...ext, ...ext.slice(0, -1).reverse().map(([x, y]) => [-x, y]), [PX, y0e], [PX, B.top], [-PX, B.top]];
  const spandrel = (kind) => (f, ctx) => {
    const { s, t } = ctx;
    plain(70 + kind, { tone: 0.5, course: 0.3, cuts: 0.42, moss: 0.7 })(f, ctx);
    // a roundel in each upper corner: a bell (front) or an acorn (the others), gold-ringed
    for (const sx of [-1, 1]) {
      const cx = sx * 0.9, cy = SPRING + 1.52, x = s - cx, y = t - cy, rr = hypot(x, y);
      FX.carve(f, rr - 0.14, 0.004, 0.35, 0); FX.inlay(f, abs(rr - 0.155), 0.012, 0.8);
      if (kind === 0) { FX.relief(f, bellD(x, y + 0.085, 0.17), 0.005); FX.engrave(f, abs(bellD(x, y + 0.085, 0.17)), 0.004, 0.001, 0.9); FX.relief(f, hypot(x, y + 0.1) - 0.016, 0.004); }
      else { FX.relief(f, hypot(x, (y + 0.02) * 0.8) - 0.06, 0.005); FX.carve(f, max(hypot(x, y - 0.025) - 0.072, -(y - 0.018)), 0.003, 0.5, 0.6); for (const a of [-0.6, 0.6]) { const u = x * cos(a) + (y - 0.09) * sin(a) * -1, v = x * sin(a) + (y - 0.09) * cos(a); void u; void v; } }
      // oak leaves sprouting from the roundel towards the apex
      for (const [a, L_] of [[0.5, 0.18], [1.1, 0.15]]) { const ang = sx > 0 ? PI - a : a, ux = cos(ang), uy = sin(ang), px = x - ux * 0.16, py = y - uy * 0.16, u = px * ux + py * uy, v = -px * uy + py * ux; FX.relief(f, oakD(u, v, L_, 0.04), 0.004); FX.engrave(f, abs(v) + (u < 0 || u > L_ * 0.8 ? 1 : 0), 0.003, 0.001, 0.3); }
    }
    // the ten-pointed star at the apex, and a rune band under the cornice
    FX.runes(f, s + 3, t, B.top - 0.11, 0.06, 7 + kind, 0.05); FX.inlay(f, abs(t - (B.top - 0.135)), 0.008, 0.6);
  };
  L.push(...slab({ outline, z0: PX - B.d / 2, z1: PX + B.d / 2, smooth: true, id: 'spF', tag: 'canopy', dens: 1.0, sideDens: 0.15, sub: 0, front: spandrel(0), back: plain(75, { tone: 0.42, course: 0.3, moss: 0.5 }), side: plain(76, { tone: 0.45 }) }));
  multi(slab({ outline, z0: PX - B.d / 2, z1: PX + B.d / 2, smooth: true, id: 'spS', tag: 'canopy', dens: 0.85, sideDens: 0.15, sub: 0, front: spandrel(1), back: plain(77, { tone: 0.42, course: 0.3, moss: 0.5 }), side: plain(78, { tone: 0.45 }) }), SIDES.slice(1)).forEach(c => L.push(c));

  // ---- the cornice, the corner pinnacles and the spire
  const CW = 2 * (PX + 0.24), cy0 = B.cornice[0], cy1 = B.cornice[1];
  const cornF = (f, ctx) => { plain(80, { tone: 0.52, moss: 0.7, margin: 0.02 })(f, ctx); FX.inlay(f, abs(ctx.t - 0.03), 0.01, 0.7); for (let k = 0; k < 40; k++) { const cx = (k + 0.5) * CW / 40; FX.carve(f, hypot(ctx.s - cx, ctx.t - 0.09) - 0.022, 0.003, 0.5, 0.25); } };
  const ceilF = (f, ctx) => { plain(81, { tone: 0.36, moss: 0.3 })(f, ctx); const { s, t } = ctx; goldStar(0, 0, 0.6, 0.36, { w: 0.02 })(f, ctx); for (const g of [-0.8, 0.8]) { FX.engrave(f, abs(s - g), 0.02, 0.004); FX.engrave(f, abs(t - g), 0.02, 0.004); } FX.engrave(f, abs(abs(s) - abs(t)), 0.03, 0.005); };
  L.push(...box({ w: CW, d: CW, y0: cy0, y1: cy1, front: cornF, top: plain(82, { tone: 0.5, mossOpen: 0.7, moss: 1 }), under: ceilF, id: 'co', tag: 'canopy', dens: 1.0, topSub: 1 }));
  const SP = B.spire;
  L.push(...nBlock({ n: 8, R: 0.78, y0: cy1, y1: cy1 + 0.16, side: all(plain(84, { tone: 0.5, moss: 0.8 }), goldLine(0.13, 0.01, 0.6), (f, ctx) => { const w = 2 * 0.78 * sin(PI / 8); for (const cx of [w * 0.3, w * 0.7]) FX.carve(f, max(abs(ctx.s - cx) - 0.03, -(ctx.t - 0.03), ctx.t > 0.08 ? hypot(ctx.s - cx, ctx.t - 0.08) - 0.03 : -1), 0.005, 0.6, 0.4); }), top: plain(85, { tone: 0.48, mossOpen: 0.5, moss: 1 }), topTo: 0.66, id: 'sd', tag: 'spire', dens: 1.0 }));
  const H = SP[1] - (cy1 + 0.16), w0 = 2 * 0.66 * sin(PI / 8);
  const scales = (f, ctx) => {
    plain(86, { tone: 0.5, moss: 0.6, wear: 0.6 })(f, ctx);
    const { s, t } = ctx, Lh = hypot(H, 0.66 * cos(PI / 8) - 0.04), q = t / Lh, half = (w0 / 2) * (1 - q) + 0.02 * q, x = s - w0 / 2;
    // fish-scale shingles in rows, offset every other row
    const rh = 0.075, row = floor(t / rh), off = (row % 2) * 0.5, sw = 0.08, k = round(x / sw - off), cx = (k + off) * sw, cy = (row + 1) * rh;
    const d = hypot(x - cx, (t - cy) * 0.9) - sw * 0.55; FX.engrave(f, abs(d), 0.006, 0.0018, 0, 0.5); if (d < 0) f.tone += 0.04 * (row % 3 === 0 ? 1 : 0);
    // old-gold hips
    FX.inlay(f, abs(abs(x) - half + 0.012), 0.014, 0.7);
  };
  L.push(...prismSides({ n: 8, R0: 0.66, R1: 0.035, y0: cy1 + 0.16, y1: SP[1], field: scales, id: 'ss', tag: 'spire', dens: 1.0 }));
  const pinF = (f, ctx) => { plain(88, { tone: 0.5, moss: 0.6 })(f, ctx); FX.inlay(f, abs(ctx.t - 0.04), 0.008, 0.6); };
  const pinPlaces = [[1, 1], [1, -1], [-1, 1], [-1, -1]].map(([x, z]) => at(x * (PX + 0.06), 0, z * (PX + 0.06)));
  multi(nBlock({ n: 4, R: 0.17, y0: cy1, y1: cy1 + 0.22, side: pinF, top: plain(89, { tone: 0.5, mossOpen: 0.6, moss: 1 }), topTo: 0.13, id: 'pn0', tag: 'spire', dens: 1.0 }), pinPlaces).forEach(c => L.push(c));
  multi(prismSides({ n: 4, R0: 0.13, R1: 0.012, y0: cy1 + 0.22, y1: cy1 + 0.72, field: (f, ctx) => { plain(90, { tone: 0.5, moss: 0.5 })(f, ctx); const sw = 0.06, row = floor(ctx.t / 0.06); FX.engrave(f, abs(ctx.t - (row + 1) * 0.06), 0.005, 0.0014); }, id: 'pn1', tag: 'spire', dens: 1.0 }), pinPlaces).forEach(c => L.push(c));
  return L;
}

export const SIZE = [2048, 2048], GROUND = 0, AO_FAR = 2.4, HI_STEP = 0.0028;
const AR = arch({ span: SPAN, c: B.c, spring: SPRING, w: B.w, d: B.d, z: PX });
export const META = {
  floorY: B.dais[1].y1, floorR: B.dais[1].R * cos(PI / 10) - 0.15, topY: B.table.top.y1, topR: B.table.top.R * cos(PI / 10) - 0.06,
  PX, pw: B.pw, bw: B.bw, spring: SPRING, archTop: AR.top, archIn: AR.inTop, span: SPAN, d: B.d, ceil: B.cornice[0], corniceTop: B.cornice[1], spireTop: B.spire[1],
  pinTop: B.cornice[1] + 0.72, base: B.base,
  steps: B.dais.map(t => ({ R: t.R, y: t.y1 })),
  corners: Array.from({ length: 10 }, (_, k) => { const an = (18 + 36 * k) * DEG, R = B.dais[1].R - 0.25; return [sin(an) * R, B.dais[1].y1, cos(an) * R]; }),
  archPts: Array.from({ length: 21 }, (_, i) => { const [x, y] = AR.pt(i / 20, B.w / 2); return [x, y]; }),
};
