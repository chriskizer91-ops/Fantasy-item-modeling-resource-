"""Building helpers: what a building needs beyond the item kit (kit.py, lib17.py).

A building is not one picture of one object: it has four outside walls, four inside walls, a floor,
a roof and props, each seen best in a different picture, at a different scale. So here:

- Picture     one of his pictures, cut out of its purple background, with its relief maps.
- pwl         a "ruler" from metres on the building to pixels on a picture, made of straight pieces
              between matching marks (the wall's ends, the door's edges, the eaves ...). Each picture
              gets its own rulers, because his views are not drawn to one scale.
- face2d      a flat face (a wall, a reveal, a top) cut to an outline with holes (door, window),
              triangulated about a centimetre apart for the sculpt and coarsely for the game model.
- beam        a hand-hewn timber along a path: a rounded-square section, slightly uneven.
- sheet       a thick shaggy piece cut to an outline read from a picture (thatch, the rose mass),
              laid on a plane or bent over the roof.
- bake_building / write_glb_building   the game model in two texture sets ("outside" and "inside")
              and named nodes (house, roof, door, props, ground).
Every sculpt point keeps the picture pixel it was painted from, so colour and relief agree.
"""
import os, json, time
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import Delaunay, cKDTree
import lib17 as L
from cutout import load, make_mask, bleed, background


# ---------------------------------------------------------------- pictures

class Picture:
    """One of his pictures: original pixels, the cut-out mask, colours bled past the cut-out edge
    (so nothing is painted purple), and band-pass relief maps made from its own light and dark."""
    def __init__(self, rel, thr=22, mask=True):
        self.rel = rel
        img = load(rel)
        self.img = img
        self.fg = make_mask(img, thr=thr) if mask else np.ones(img.shape[:2], bool)
        self.pic = bleed(img, self.fg, 1).astype(np.float32) if mask else img.astype(np.float32)
        self.H, self.W = self.fg.shape
        self.lum = (self.pic @ np.array([0.3, 0.55, 0.15], np.float32)) / 255
        self._rel = {}

    def relief(self, s_small, s_big):
        """Light-minus-surroundings at a band of sizes (in pixels): about -1..1."""
        key = (round(float(s_small), 1), round(float(s_big), 1))
        if key not in self._rel:
            d = nd.gaussian_filter(self.lum, key[0]) - nd.gaussian_filter(self.lum, key[1])
            d = d / (np.percentile(np.abs(d[self.fg]), 98) + 1e-6)
            self._rel[key] = np.clip(d, -1.5, 1.5).astype(np.float32)
        return self._rel[key]

    def colour(self, c, r):
        return L.bilinear(self.pic, np.asarray(c, float), np.asarray(r, float))

    def bump(self, c, r, ppm, specs):
        """Relief in metres at picture points. specs: [(small_m, big_m, amplitude_m), ...] sizes in metres,
        turned into pixels with this view's pixels-per-metre."""
        out = np.zeros(len(np.atleast_1d(c)))
        for sm, bg, amp in specs:
            out += amp * L.bilinear(self.relief(max(0.6, sm * ppm), max(1.5, bg * ppm)), np.asarray(c, float), np.asarray(r, float))
        return out


class OnlyFrom(Picture):
    """A copy of a picture (never his file) in which every pixel outside `mask` is replaced by a pixel of
    the mask the same distance along its row, a whole step of `period` pixels to the right or left (the
    nearest such step that lands in the mask), or failing that, the same up or down its column; the few
    left after that take the nearest mask pixel. Each stretch is copied whole, by a plain shift, so it
    keeps its texture (no smear, no mirror swirls). A part painted from it can only pick up the one
    material the mask holds (straw, roses, stone), wherever it lands. Its relief is made from the copy."""
    def __init__(self, pic, mask, period=(37, 29), reach=700):
        H, W = mask.shape
        rr, cc = np.indices(mask.shape)
        sr, sc = rr.copy(), cc.copy()
        todo = ~mask
        steps = [(0, k * d) for k in range(1, reach // period[0] + 1) for d in (period[0], -period[0])]
        steps += [(k * d, 0) for k in range(1, reach // period[1] + 1) for d in (period[1], -period[1])]
        for dr, dc in steps:
            if not todo.any():
                break
            r2, c2 = rr + dr, cc + dc
            inside = (r2 >= 0) & (r2 < H) & (c2 >= 0) & (c2 < W)
            ok = todo & inside
            ok[ok] = mask[r2[ok], c2[ok]]
            sr[ok], sc[ok] = r2[ok], c2[ok]
            todo &= ~ok
        if todo.any():
            ir, ic = nd.distance_transform_edt(~mask, return_distances=False, return_indices=True)
            sr[todo], sc[todo] = ir[todo], ic[todo]
        self.rel, self.img = pic.rel, pic.img
        self.pic = pic.pic[sr, sc]
        self.mask = self.fg = mask.copy()              # relief is normalised over the mask
        self.H, self.W = H, W
        self.lum = (self.pic @ np.array([0.3, 0.55, 0.15], np.float32)) / 255
        self._rel = {}


def pwl(xs, ys):
    """Straight pieces between matching marks: x (metres) -> y (pixels). Carries on straight past the ends."""
    xs = np.asarray(xs, float); ys = np.asarray(ys, float)
    o = np.argsort(xs); xs, ys = xs[o], ys[o]
    def f(x):
        x = np.asarray(x, float)
        y = np.interp(x, xs, ys)
        y = np.where(x < xs[0], ys[0] + (x - xs[0]) * (ys[1] - ys[0]) / (xs[1] - xs[0]), y)
        y = np.where(x > xs[-1], ys[-1] + (x - xs[-1]) * (ys[-1] - ys[-2]) / (xs[-1] - xs[-2]), y)
        return y
    f.xs, f.ys = xs, ys
    return f


def smoothstep(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- flat faces

def crossing(P, poly):
    x, y = P[:, 0], P[:, 1]
    c = np.zeros(len(P), bool)
    poly = np.asarray(poly, float)
    for (x1, y1), (x2, y2) in zip(poly, np.roll(poly, -1, 0)):
        if y1 == y2:
            continue
        cond = (y1 > y) != (y2 > y)
        xi = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
        c ^= cond & (x < xi)
    return c


def inpoly(P, polys):
    inside = np.zeros(len(P), bool)
    for poly in polys:
        inside ^= crossing(P, poly)
    return inside


def arch_poly(x0, x1, y0, y_spring, y_crown, n=24):
    """An opening: straight sides from y0 up to y_spring, then a segmental arch to y_crown (clockwise
    order is not needed)."""
    xs = np.linspace(x1, x0, n)
    half = (x1 - x0) / 2; rise = y_crown - y_spring
    if rise > 1e-6:
        R = (half ** 2 + rise ** 2) / (2 * rise)
        cx = (x0 + x1) / 2; cy = y_crown - R
        ys = cy + np.sqrt(np.maximum(R ** 2 - (xs - cx) ** 2, 0))
    else:
        ys = np.full_like(xs, y_spring)
    return np.r_[[[x0, y0], [x1, y0]], np.c_[xs, ys]]


def face2d(outer, holes=(), step=0.01, inner_step=None):
    """Triangulate a flat outline with holes: boundary points `step` apart, a grid inside.
    Returns P (n,2) and F (m,3), counter-clockwise in (u, v)."""
    polys = [np.asarray(outer, float)] + [np.asarray(h, float) for h in holes]
    B = []
    for poly in polys:
        for a, b in zip(poly, np.roll(poly, -1, 0)):
            n = max(1, int(np.ceil(np.linalg.norm(b - a) / step - 1e-9)))
            t = np.arange(n) / n
            B.append(a + t[:, None] * (b - a))
    B = np.unique(np.round(np.concatenate(B), 7), axis=0)
    s = inner_step or step
    lo = polys[0].min(0); hi = polys[0].max(0)
    us = np.arange(lo[0] + s / 2, hi[0], s); vs = np.arange(lo[1] + s / 2, hi[1], s)
    G = np.stack(np.meshgrid(us, vs), -1).reshape(-1, 2)
    if len(G):
        G = G[inpoly(G, polys)]
    if len(G):
        d = cKDTree(B).query(G)[0]
        G = G[d > 0.55 * max(s, step) if inner_step else d > 0.55 * step]
    P = np.r_[B, G]
    tri = Delaunay(P).simplices
    keep = inpoly(P[tri].mean(1), polys)
    F = tri[keep]
    a = P[F[:, 1]] - P[F[:, 0]]; b = P[F[:, 2]] - P[F[:, 0]]
    neg = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0] < 0
    F[neg] = F[neg][:, [0, 2, 1]]
    return P, F


def on_plane(P2, origin, eu, ev, flip=False):
    """2D face points (u, v) placed on a plane in the world. Faces point along eu x ev (or the other way)."""
    V = np.asarray(origin, float) + P2[:, :1] * np.asarray(eu, float) + P2[:, 1:2] * np.asarray(ev, float)
    return V


def grid_strip(path, offset_dir, depth, step=0.01, flip=False):
    """A strip swept from a 3D polyline `path` (N,3) by `depth` along `offset_dir` (3,) or (N,3):
    the reveal of an opening, the top of a wall. Returns V, F, s (along, metres), w (across, metres)."""
    P = np.asarray(path, float)
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
    s0 = np.r_[0, np.cumsum(seg)]
    n = max(2, int(np.ceil(s0[-1] / step)) + 1)
    ss = np.linspace(0, s0[-1], n)
    Q = np.c_[[np.interp(ss, s0, P[:, k]) for k in range(3)]].T
    D = np.asarray(offset_dir, float)
    if D.ndim == 2:
        D = np.c_[[np.interp(ss, s0, D[:, k]) for k in range(3)]].T
    m = max(2, int(np.ceil(depth / step)) + 1)
    ww = np.linspace(0, depth, m)
    V = (Q[:, None, :] + ww[None, :, None] * (D if D.ndim == 1 else D[:, None, :])).reshape(-1, 3)
    ids = np.arange(n * m).reshape(n, m)
    a = ids[:-1, :-1]; b = ids[1:, :-1]; c = ids[:-1, 1:]; d = ids[1:, 1:]
    F = np.r_[np.c_[a.ravel(), b.ravel(), c.ravel()], np.c_[b.ravel(), d.ravel(), c.ravel()]]
    if flip:
        F = F[:, [0, 2, 1]]
    S, Wd = np.meshgrid(ss, ww, indexing="ij")
    return V, F, S.ravel(), Wd.ravel()


def strip2(path3, offset, want):
    """The game model of a strip: the path and the path moved by `offset` ((3,) or (n,3)), one row of
    quads, turned to face `want` ((3,) or (n,3) per path point)."""
    P = np.asarray(path3, float); n = len(P)
    V = np.empty((2 * n, 3)); V[0::2] = P; V[1::2] = P + np.asarray(offset, float)
    ids = np.arange(2 * n).reshape(n, 2)
    a, b, c, d = ids[:-1, 0], ids[1:, 0], ids[:-1, 1], ids[1:, 1]
    F = np.r_[np.c_[a, b, c], np.c_[b, d, c]]
    w = np.asarray(want, float)
    if w.ndim == 2:
        w = np.repeat(w, 2, 0)[F].mean(1)
    return V, orient(V, F, w)


def orient(V, F, want):
    """Turn the triangles so their normals point along `want` (3,) or (m,3) on average per face."""
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    w = np.broadcast_to(np.asarray(want, float), fn.shape)
    bad = np.einsum("ij,ij->i", fn, w) < 0
    F = F.copy(); F[bad] = F[bad][:, [0, 2, 1]]
    return F


# ---------------------------------------------------------------- timbers

def _noise1(t, seed, k=4, amp=1.0):
    rng = np.random.default_rng(seed)
    out = np.zeros_like(t, dtype=float)
    for i in range(1, k + 1):
        out += rng.normal() / i * np.sin(2 * np.pi * (i * t + rng.random()))
    return amp * out / 1.5


def beam(path, w, h, up=(0, 1, 0), step=0.012, rough=0.08, seed=0, game_n=None, sharp=5.0):
    """A hand-hewn timber along a polyline: a rounded-square section w (sideways) by h (along `up`),
    slightly uneven along its length (as his timbers are). Returns V, F, along (metres from the first
    end), around (0..1 round the section), and a game-model builder."""
    P = np.asarray(path, float)
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
    s0 = np.r_[0, np.cumsum(seg)]
    length = s0[-1]
    n = max(3, int(np.ceil(length / step)) + 1)
    ss = np.linspace(0, length, n)
    Q = np.c_[[np.interp(ss, s0, P[:, k]) for k in range(3)]].T
    a, b = h / 2, w / 2
    perim = 2 * (w + h)
    n_around = max(16, int(np.ceil(perim / step)))
    rng = np.random.default_rng(seed)
    ph = rng.random(6) * 2 * np.pi

    def rf(t, q, fine=True):
        r = (np.abs(np.cos(q) / a) ** sharp + np.abs(np.sin(q) / b) ** sharp) ** (-1 / sharp)
        if fine:
            lw = length * t
            r = r * (1 + rough * 0.35 * (np.sin(lw * 3.1 + ph[0] + q) + 0.6 * np.sin(lw * 7.3 + ph[1] - 2 * q)
                                         + 0.4 * np.sin(lw * 1.3 + ph[2] + 3 * q)))
        return r
    V, F = L.tube(Q, lambda t, q: rf(t, q), n_around=n_around, up=np.asarray(up, float))
    i = np.r_[np.repeat(np.arange(n), n_around), 0, n - 1]
    j = np.r_[np.tile(np.arange(n_around), n), 0, 0]
    along = ss[i]; around = j / n_around

    def game():
        k = game_n or (2 if len(P) == 2 else len(P))
        idx = np.linspace(0, n - 1, k).round().astype(int)
        return L.tube(Q[idx], lambda t, q: rf(t, q, False), n_around=8, up=np.asarray(up, float))
    return V, F, along, around, game, length


def swatch_paint(pic, p0, p1, half_w, along, around, length, perim_m, ppm, offset=0.0, flipq=False):
    """Paint a timber from a stretch of timber in his picture (a "swatch"): p0 -> p1 is the
    picture's beam centre line (pixels), half_w its half width (pixels). Along the timber the
    swatch is followed (mirrored back and forth if the timber is longer); round the section the
    swatch's width is mirrored back and forth, so every side shows real painted wood grain."""
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    d = p1 - p0; Ls = np.linalg.norm(d); d = d / Ls; n = np.array([-d[1], d[0]])
    a = (along + offset) * ppm
    a = Ls - np.abs((a % (2 * Ls)) - Ls)                      # mirror back and forth
    q = around * perim_m * ppm / (2 * half_w * 0.85)          # how many swatch widths round the section
    q = 1 - np.abs((q % 2) - 1)                                # 0..1..0 triangle wave
    x = (q * 2 - 1) * half_w * 0.85
    c = p0[0] + a * d[0] + x * n[0]; r = p0[1] + a * d[1] + x * n[1]
    return c, r


# ---------------------------------------------------------------- sheets (thatch, roses)

def sheet(mask, g, thick, edge, step=1.0, rough=None, taper=None):
    """A thick piece cut to `mask` (a raster on a grid of g metres per cell): thick in the middle,
    thinning over `edge` metres to the outline. Returns V (u, v, z in metres; u right, v up the
    raster rows reversed), F. Built with the item kit's slab().
    taper(x, y) -> (edge in metres, 0..1): where given, the edge there is that long and, by the
    0..1 amount, thins in a straight wedge to a feather instead of a rounded bead (a hanging fringe)."""
    T = thick / g; E0 = max(edge / g, 1.0)
    def prof(sd, x, y, e):
        if taper is None:
            E, w = E0, 0.0
        else:
            Em, w = taper(x, y)
            E = np.maximum(Em / g, 1.0)
        k = np.clip(sd / E, 0, 1)
        h = T * (np.sqrt(k * (2 - k)) * (1 - w) + k ** 1.3 * w)
        if rough is not None:
            h = h * (1 + rough(x, y))
        return h
    r_, c_ = np.nonzero(mask)
    r0, r1, c0, c1 = r_.min() - 3, r_.max() + 4, c_.min() - 3, c_.max() + 4
    r0, c0 = max(r0, 0), max(c0, 0)
    V, F = L.slab(mask[r0:r1, c0:c1], (r0, c0), step, prof)
    V = V * g
    return V, F


# ---------------------------------------------------------------- corner seams

def level_seam(parts_a, parts_b, edge_fn_a, edge_fn_b, band=0.06, reach=0.55, ybin=0.05, sm=0.2):
    """Two faces painted from two different pictures meet at a corner. Their colours are evened out
    near the corner: along the corner edge, the average colour of each face's last few centimetres
    is measured at each height; each face is then shifted half-way toward the other, fading to no
    change `reach` metres from the corner. The stones themselves are not blurred.
    edge_fn(V) -> (distance from the corner edge, height along it)."""
    def stats(parts, fn):
        ys, cs = [], []
        for p in parts:
            d, y = fn(p.V)
            s = d < band
            ys.append(y[s]); cs.append(p.C[s])
        return np.concatenate(ys), np.concatenate(cs)
    ya, ca = stats(parts_a, edge_fn_a); yb, cb = stats(parts_b, edge_fn_b)
    if len(ya) == 0 or len(yb) == 0:
        return
    lo = min(ya.min(), yb.min()); hi = max(ya.max(), yb.max())
    bins = np.arange(lo, hi + ybin, ybin)
    def prof(y, c):
        k = np.clip(np.digitize(y, bins) - 1, 0, len(bins) - 1)
        out = np.full((len(bins), 3), np.nan)
        for i in np.unique(k):
            out[i] = c[k == i].mean(0)
        good = ~np.isnan(out[:, 0])
        for ch in range(3):
            out[:, ch] = np.interp(np.arange(len(bins)), np.nonzero(good)[0], out[good, ch])
        return nd.gaussian_filter1d(out, sm / ybin, axis=0)
    delta = prof(yb, cb) - prof(ya, ca)
    def apply(parts, fn, sign):
        for p in parts:
            d, y = fn(p.V)
            k = np.clip(np.round((y - lo) / ybin).astype(int), 0, len(bins) - 1)
            ramp = np.clip(1 - d / reach, 0, 1) ** 1.5
            p.C = np.clip(p.C + sign * 0.5 * delta[k] * ramp[:, None], 0, 255)
    apply(parts_a, edge_fn_a, +1); apply(parts_b, edge_fn_b, -1)


# ---------------------------------------------------------------- game model, bake, GLB

def weighted_layout(GV, GF, GL, weights, size, padding=4):
    """UV layout where each part gets `weight` times the texture detail per metre (a wall his
    pictures show in detail gets more than the hidden top of a wall)."""
    V = GV.copy()
    for li, w in enumerate(weights):
        if w == 1.0:
            continue
        sel = np.unique(GF[GL == li])
        if len(sel):
            c = V[sel].mean(0)
            V[sel] = c + (V[sel] - c) * w
    return L.uv_layout(V, GF, size, padding=padding)


def bake_tex(parts, GV, GF, GL, size, layout, ext=0.004):
    """Bake colour, normal and glow maps onto the game mesh (lib17.bake, plus one thing).

    For a flat face that knows how it was painted (p.paint2d: face coordinates -> colour, relief;
    p.fit2d: world -> face coordinates), each texel is painted straight from his picture with the same
    lookup that painted the sculpt, and its normal comes from the same relief heights: as if the
    sculpt were as fine as the texture. Later colour changes made on the sculpt (the corner levelling)
    are carried over as a smooth offset. A part painted by projecting one view straight onto it
    (p.paint3d: world position, normal -> colour; the thatch, the roses, the barrel) gets its colour the same way.
    Everything else comes from the nearest sculpt points."""
    vmap, idx, uv = layout
    GN = L.vertex_normals(GV, GF)
    V2 = GV[vmap]; N2 = GN[vmap]; F2 = idx
    W = H = size
    px = uv[:, 0] * W; py = (1 - uv[:, 1]) * H
    idimg = Image.new("I", (W, H), -1)
    dr = ImageDraw.Draw(idimg)
    for t, (a, b, c) in enumerate(F2):
        dr.polygon([(px[a], py[a]), (px[b], py[b]), (px[c], py[c])], fill=int(t))
    tid = np.asarray(idimg, np.int64)
    cov = tid >= 0
    gi = nd.distance_transform_edt(~cov, return_distances=True, return_indices=True)
    grow = (gi[0] <= 1.5) & ~cov
    tid[grow] = tid[gi[1][0][grow], gi[1][1][grow]]
    cov = tid >= 0
    rr, cc = np.nonzero(cov)
    t = tid[rr, cc]
    tri = F2[t]
    x = cc + 0.5; y = rr + 0.5
    ax, ay = px[tri[:, 0]], py[tri[:, 0]]; bx, by = px[tri[:, 1]], py[tri[:, 1]]; cx, cy = px[tri[:, 2]], py[tri[:, 2]]
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    den = np.where(np.abs(den) < 1e-12, 1e-12, den)
    w0 = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den
    w1 = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den
    w0 = np.clip(w0, -0.5, 1.5); w1 = np.clip(w1, -0.5, 1.5); w2 = 1 - w0 - w1
    P = w0[:, None] * V2[tri[:, 0]] + w1[:, None] * V2[tri[:, 1]] + w2[:, None] * V2[tri[:, 2]]
    Nn = L.normalize(w0[:, None] * N2[tri[:, 0]] + w1[:, None] * N2[tri[:, 1]] + w2[:, None] * N2[tri[:, 2]])
    e1 = V2[F2[:, 1]] - V2[F2[:, 0]]; e2 = V2[F2[:, 2]] - V2[F2[:, 0]]
    d1 = uv[F2[:, 1]] - uv[F2[:, 0]]; d2 = uv[F2[:, 2]] - uv[F2[:, 0]]
    r = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]
    r = np.where(np.abs(r) < 1e-14, 1e-14, r)
    Tf = (e1 * d2[:, 1:2] - e2 * d1[:, 1:2]) / r[:, None]
    Bf = (e2 * d1[:, 0:1] - e1 * d2[:, 0:1]) / r[:, None]
    T = Tf[t]; Bt = Bf[t]
    T = L.normalize(T - Nn * np.einsum("ij,ij->i", T, Nn)[:, None])
    Bt = L.normalize(Bt - Nn * np.einsum("ij,ij->i", Bt, Nn)[:, None])
    col = np.zeros((len(t), 3)); nrm = np.zeros((len(t), 3)); emi = np.zeros(len(t))
    lab = GL[t]
    for li, p in enumerate(parts):
        s = lab == li
        if not s.any():
            continue
        tree = cKDTree(p.V)
        d, j = tree.query(P[s], k=4)
        wgt = 1 / np.maximum(d, 1e-6); wgt /= wgt.sum(1, keepdims=True)
        paint2d = getattr(p, "paint2d", None)
        if paint2d is not None:
            Q = np.c_[P[s], np.ones(s.sum())] @ p.fit2d
            C0, h0 = paint2d(Q)
            _, ha = paint2d(Q + [ext, 0]); _, hy = paint2d(Q + [0, ext])
            ga, gy = (ha - h0) / ext, (hy - h0) / ext
            ea, ey, n0 = p.axes2d
            n = L.normalize(n0[None] - ga[:, None] * ea[None] / (ea @ ea) - gy[:, None] * ey[None] / (ey @ ey))
            off = np.einsum("ij,ijk->ik", wgt, (p.C - p.C0)[j])
            col[s] = np.asarray(C0, float) + off
            nrm[s] = n
        else:
            paint3d = getattr(p, "paint3d", None)            # parts painted by a straight projection of a view
            col[s] = paint3d(P[s], Nn[s]) if paint3d is not None else np.einsum("ij,ijk->ik", wgt, p.C[j])
            nrm[s] = L.normalize(np.einsum("ij,ijk->ik", wgt, p.N[j]))
        if isinstance(p.emissive, np.ndarray):
            emi[s] = np.einsum("ij,ij->i", wgt, p.emissive[j])
        else:
            emi[s] = 1.0 if p.emissive else 0.0
    tn = np.c_[np.einsum("ij,ij->i", nrm, T), np.einsum("ij,ij->i", nrm, Bt), np.einsum("ij,ij->i", nrm, Nn)]
    tn[:, 2] = np.maximum(tn[:, 2], 0.05); tn = L.normalize(tn)
    cimg = np.zeros((H, W, 3), np.float32); nimg = np.zeros((H, W, 3), np.float32); eimg = np.zeros((H, W), np.float32)
    cimg[rr, cc] = col; nimg[rr, cc] = tn * 0.5 + 0.5; eimg[rr, cc] = emi
    pi = nd.distance_transform_edt(~cov, return_distances=False, return_indices=True)
    cimg = cimg[pi[0], pi[1]]; nimg = nimg[pi[0], pi[1]]; eimg = eimg[pi[0], pi[1]]
    cimg = np.clip(cimg, 0, 255).astype(np.uint8)
    nimg = np.clip(nimg * 255, 0, 255).astype(np.uint8)
    emap = None
    if eimg.max() > 0:
        emap = np.clip(cimg.astype(np.float32) * eimg[..., None], 0, 255).astype(np.uint8)
    return dict(V=V2, N=N2, F=F2, uv=uv, color=cimg, normal=nimg, emissive=emap,
                coverage=cov.mean(), cover=cov, layout=(vmap, idx, uv))


def bake_building(parts, size, log=print):
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    weights = [getattr(p, "weight", 1.0) for p in parts]
    t = time.time()
    lay = weighted_layout(GV, GF, GL, weights, size)
    log(f"    uv layout {time.time() - t:.0f} s")
    t = time.time()
    g = bake_tex(parts, GV, GF, GL, size, lay)
    log(f"    bake {time.time() - t:.0f} s, texture used {g['coverage'] * 100:.0f}%")
    g["GL"] = GL
    return g


def write_glb_building(path, title, mats, nodes, pivots=None, extras=None, jpeg_q=(85, 80), normal_px=None):
    """mats: list of dicts {name, g (from bake_building), parts (list), rough}. nodes: {node name:
    set of part names}. Each node holds one primitive per texture set it uses. pivots: {node: (x,y,z)}
    -> that node's own origin (the door's hinge)."""
    import pygltflib as G
    pivots = pivots or {}
    blobs = []
    def add(b):
        off = sum(len(x) for x in blobs); pad = (-len(b)) % 4
        blobs.append(b + b"\0" * pad); return off, len(b)
    views, accs, meshes, gnodes, images, textures, materials = [], [], [], [], [], [], []
    def acc_for(arr, tgt, typ, ct, mm=False):
        off, ln = add(arr.tobytes())
        views.append(G.BufferView(buffer=0, byteOffset=off, byteLength=ln, target=tgt))
        a = G.Accessor(bufferView=len(views) - 1, componentType=ct, count=len(arr), type=typ)
        if mm:
            a.min = arr.min(0).tolist(); a.max = arr.max(0).tolist()
        accs.append(a); return len(accs) - 1
    def add_img(arr, q):
        off, ln = add(L._jpeg(arr, q))
        views.append(G.BufferView(buffer=0, byteOffset=off, byteLength=ln))
        images.append(G.Image(bufferView=len(views) - 1, mimeType="image/jpeg"))
        textures.append(G.Texture(source=len(images) - 1, sampler=0))
        return len(textures) - 1
    for m in mats:
        g = m["g"]
        tc = add_img(g["color"], jpeg_q[0])
        nrm = g["normal"]
        if normal_px and normal_px < nrm.shape[0]:
            nrm = np.asarray(Image.fromarray(nrm).resize((normal_px, normal_px), Image.LANCZOS))
        tn = add_img(nrm, jpeg_q[1])
        mat = G.Material(name=m["name"], pbrMetallicRoughness=G.PbrMetallicRoughness(
            baseColorTexture=G.TextureInfo(index=tc), metallicFactor=0.0, roughnessFactor=m.get("rough", 0.85)),
            normalTexture=G.NormalMaterialTexture(index=tn, scale=1.0), doubleSided=False)
        if g.get("emissive") is not None:
            te = add_img(g["emissive"], jpeg_q[0])
            mat.emissiveTexture = G.TextureInfo(index=te); mat.emissiveFactor = [1.0, 1.0, 1.0]
        materials.append(mat)
    node_tris = {}
    for nname, pnames in nodes.items():
        piv = np.asarray(pivots.get(nname, (0, 0, 0)), np.float32)
        prims = []; ntri = 0
        for mi, m in enumerate(mats):
            g = m["g"]; names = [p.name for p in m["parts"]]
            idx = [i for i, n in enumerate(names) if n in pnames]
            sel = np.isin(g["GL"], idx)
            if not sel.any():
                continue
            f = g["F"][sel]; used = np.unique(f); remap = -np.ones(len(g["V"]), np.int64); remap[used] = np.arange(len(used))
            V = g["V"][used].astype(np.float32) - piv
            N = L.normalize(g["N"][used]).astype(np.float32)
            UV = np.c_[g["uv"][used, 0], 1 - g["uv"][used, 1]].astype(np.float32)
            a0 = acc_for(np.ascontiguousarray(V), 34962, "VEC3", 5126, mm=True)
            a1 = acc_for(np.ascontiguousarray(N), 34962, "VEC3", 5126)
            a2 = acc_for(np.ascontiguousarray(UV), 34962, "VEC2", 5126)
            a3 = acc_for(remap[f].astype(np.uint32).ravel(), 34963, "SCALAR", 5125)
            prims.append(G.Primitive(attributes=G.Attributes(POSITION=a0, NORMAL=a1, TEXCOORD_0=a2), indices=a3, material=mi))
            ntri += len(f)
        if not prims:
            continue
        meshes.append(G.Mesh(name=nname, primitives=prims))
        nd_ = G.Node(mesh=len(meshes) - 1, name=nname)
        if nname in pivots:
            nd_.translation = [float(x) for x in piv]
        gnodes.append(nd_)
        node_tris[nname] = ntri
    root = G.Node(name=title, children=list(range(1, len(gnodes) + 1)), extras=extras or {})
    gl = G.GLTF2(scene=0, scenes=[G.Scene(nodes=[0])], nodes=[root] + gnodes, meshes=meshes, materials=materials,
                 accessors=accs, bufferViews=views, buffers=[G.Buffer(byteLength=sum(len(x) for x in blobs))],
                 images=images, textures=textures,
                 samplers=[G.Sampler(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)],
                 asset=G.Asset(version="2.0", generator="Fantasy Item Modeling Resource ruins_01"))
    gl.set_binary_blob(b"".join(blobs))
    gl.save_binary(path)
    return os.path.getsize(path), node_tris


# ---------------------------------------------------------------- round walls (added for the watchtower)
# Everything below is new; nothing above was changed, so the house rebuilds the same.

class Ring:
    """A round wall face that may taper: radius R(y) (a function of height), angles theta measured from +Z
    toward +X, so a point is (R sin theta, y, R cos theta). Its face coordinates are (u, v) = (theta * R0, y):
    u is about metres round the wall (exactly at radius R0). `inward`: the face looks into the shaft (the
    inside of the wall). theta0: where the angles are cut open (a point's angle is read in [theta0, theta0+2pi))."""
    def __init__(self, R, R0, theta0=0.0, inward=False, dy=1e-3):
        self.R, self.R0, self.t0, self.dy = R, float(R0), float(theta0), dy
        self.sign = -1.0 if inward else 1.0

    def theta(self, P):
        t = np.arctan2(P[:, 0], P[:, 2])
        return self.t0 + np.mod(t - self.t0, 2 * np.pi)

    def frame(self, Q):
        """Per point: the face's direction along u, along v (both in metres per unit), and its normal."""
        t = Q[:, 0] / self.R0; y = Q[:, 1]; r = self.R(y)
        dr = (self.R(y + self.dy) - self.R(y - self.dy)) / (2 * self.dy)
        ea = np.c_[np.cos(t), np.zeros_like(t), -np.sin(t)] * (r / self.R0)[:, None]
        ey = np.c_[dr * np.sin(t), np.ones_like(t), dr * np.cos(t)]
        n = L.normalize(np.cross(ea, ey)) * self.sign
        return ea, ey, n

    def to3d(self, Q, h=None):
        t = Q[:, 0] / self.R0; y = Q[:, 1]; r = self.R(y)
        V = np.c_[r * np.sin(t), y, r * np.cos(t)]
        if h is not None:
            V = V + self.frame(Q)[2] * np.asarray(h, float)[:, None]
        return V

    def to2d(self, P):
        """World points (on or near the face) -> face coordinates, and the face's frame there."""
        Q = np.c_[self.theta(P) * self.R0, P[:, 1]]
        ea, ey, n = self.frame(Q)
        return Q, ea, ey, n


def face2d_rows(outer, holes=(), step=0.01, rows=(), along=None):
    """face2d, plus extra lines of points at the heights `rows` (v values), `along` apart, so the
    triangles follow those lines (the edges of a carved band, say) even on a coarse game face."""
    along = along or step
    polys = [np.asarray(outer, float)] + [np.asarray(h, float) for h in holes]
    B = []
    for poly in polys:
        for a, b in zip(poly, np.roll(poly, -1, 0)):
            n = max(1, int(np.ceil(np.linalg.norm(b - a) / step - 1e-9)))
            t = np.arange(n) / n
            B.append(a + t[:, None] * (b - a))
    B = np.unique(np.round(np.concatenate(B), 7), axis=0)
    lo = polys[0].min(0); hi = polys[0].max(0)
    us = np.arange(lo[0] + step / 2, hi[0], step); vs = np.arange(lo[1] + step / 2, hi[1], step)
    G = np.stack(np.meshgrid(us, vs), -1).reshape(-1, 2)
    rows = np.asarray(sorted(rows), float)
    if len(rows) and len(G):
        G = G[np.min(np.abs(G[:, 1:2] - rows[None]), 1) > 0.45 * step]
    uu = np.arange(lo[0] + along / 2, hi[0], along)
    R = [np.c_[uu, np.full(len(uu), v)] for v in rows]
    if R:
        G = np.r_[G, np.concatenate(R)]
    if len(G):
        G = G[inpoly(G, polys)]
    if len(G):
        d = cKDTree(B).query(G)[0]
        G = G[d > 0.45 * min(step, along)]
    P = np.r_[B, G]
    tri = Delaunay(P).simplices
    keep = inpoly(P[tri].mean(1), polys)
    F = tri[keep]
    a = P[F[:, 1]] - P[F[:, 0]]; b = P[F[:, 2]] - P[F[:, 0]]
    neg = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0] < 0
    F[neg] = F[neg][:, [0, 2, 1]]
    return P, F


def loft(path_a, path_b, n_across, closed=False):
    """A strip between two matching 3D polylines (same number of points), n_across points across.
    Returns V, F, s (along: metres along path_a), t (0..1 across)."""
    A = np.asarray(path_a, float); Bp = np.asarray(path_b, float); n = len(A)
    t = np.linspace(0, 1, n_across)
    V = (A[:, None, :] * (1 - t)[None, :, None] + Bp[:, None, :] * t[None, :, None]).reshape(-1, 3)
    ids = np.arange(n * n_across).reshape(n, n_across)
    if closed:
        ids = np.r_[ids, ids[:1]]
    a = ids[:-1, :-1]; b = ids[1:, :-1]; c = ids[:-1, 1:]; d = ids[1:, 1:]
    F = np.r_[np.c_[a.ravel(), b.ravel(), c.ravel()], np.c_[b.ravel(), d.ravel(), c.ravel()]]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))]
    S, T = np.meshgrid(s, t, indexing="ij")
    return V, F, S.ravel(), T.ravel()


def bake_tex2(parts, GV, GF, GL, size, layout, ext=0.004, chunk=1_500_000, log=print):
    """bake_tex for big texture sets (4096 px and up), done a slice of texels at a time so it fits in
    memory, and for curved faces. Besides what bake_tex knows (p.paint2d with p.fit2d for flat faces,
    p.paint3d, the nearest sculpt points), a part may carry:
      p.to2d(P) -> (Q, ea, ey, n)   world -> face coordinates and the face's frame there (a Ring's to2d):
                                    with p.paint2d(Q) -> (colour, height) each texel is painted straight
                                    from his picture, and its normal comes from the same heights;
                                    p.height2d(Q) -> height (optional, quicker than paint2d for the slope)
      p.st, p.uvpaint(st) -> colour each sculpt point's own coordinates on the part (along, across ...);
                                    a texel takes its neighbours' coordinates and is painted there."""
    vmap, idx, uv = layout
    GN = L.vertex_normals(GV, GF)
    V2 = GV[vmap]; N2 = GN[vmap]; F2 = idx
    W = H = size
    px = uv[:, 0] * W; py = (1 - uv[:, 1]) * H
    idimg = Image.new("I", (W, H), -1)
    dr = ImageDraw.Draw(idimg)
    for t, (a, b, c) in enumerate(F2):
        dr.polygon([(px[a], py[a]), (px[b], py[b]), (px[c], py[c])], fill=int(t))
    tid = np.asarray(idimg, np.int32).copy()
    del idimg
    cov = tid >= 0
    dist, gi = nd.distance_transform_edt(~cov, return_distances=True, return_indices=True)
    grow = (dist <= 1.5) & ~cov
    tid[grow] = tid[gi[0][grow], gi[1][grow]]
    del dist, gi, grow
    cov = tid >= 0
    rr, cc = np.nonzero(cov)
    e1 = V2[F2[:, 1]] - V2[F2[:, 0]]; e2 = V2[F2[:, 2]] - V2[F2[:, 0]]
    d1 = uv[F2[:, 1]] - uv[F2[:, 0]]; d2 = uv[F2[:, 2]] - uv[F2[:, 0]]
    r_ = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]
    r_ = np.where(np.abs(r_) < 1e-14, 1e-14, r_)
    Tf = (e1 * d2[:, 1:2] - e2 * d1[:, 1:2]) / r_[:, None]
    Bf = (e2 * d1[:, 0:1] - e1 * d2[:, 0:1]) / r_[:, None]
    cimg = np.zeros((H, W, 3), np.float32); nimg = np.zeros((H, W, 3), np.float32); eimg = np.zeros((H, W), np.float32)
    trees = {}
    for k0 in range(0, len(rr), chunk):
        r1, c1 = rr[k0:k0 + chunk], cc[k0:k0 + chunk]
        t = tid[r1, c1]
        tri = F2[t]
        x = c1 + 0.5; y = r1 + 0.5
        ax, ay = px[tri[:, 0]], py[tri[:, 0]]; bx, by = px[tri[:, 1]], py[tri[:, 1]]; cx, cy = px[tri[:, 2]], py[tri[:, 2]]
        den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        den = np.where(np.abs(den) < 1e-12, 1e-12, den)
        w0 = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den
        w1 = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den
        w0 = np.clip(w0, -0.5, 1.5); w1 = np.clip(w1, -0.5, 1.5); w2 = 1 - w0 - w1
        P = w0[:, None] * V2[tri[:, 0]] + w1[:, None] * V2[tri[:, 1]] + w2[:, None] * V2[tri[:, 2]]
        Nn = L.normalize(w0[:, None] * N2[tri[:, 0]] + w1[:, None] * N2[tri[:, 1]] + w2[:, None] * N2[tri[:, 2]])
        T = Tf[t]; Bt = Bf[t]
        T = L.normalize(T - Nn * np.einsum("ij,ij->i", T, Nn)[:, None])
        Bt = L.normalize(Bt - Nn * np.einsum("ij,ij->i", Bt, Nn)[:, None])
        col = np.zeros((len(t), 3)); nrm = np.zeros((len(t), 3)); emi = np.zeros(len(t))
        lab = GL[t]
        for li in np.unique(lab):
            p = parts[li]; s = lab == li
            paint2d = getattr(p, "paint2d", None); to2d = getattr(p, "to2d", None)
            offset = getattr(p, "C0", None) is not None and np.abs(p.C - p.C0).max() > 0.5
            need_nn = (paint2d is None or offset or isinstance(p.emissive, np.ndarray)
                       or getattr(p, "uvpaint", None) is not None)
            if need_nn:
                if li not in trees:
                    trees[li] = cKDTree(p.V)
                d, j = trees[li].query(P[s], k=4, workers=-1)
                wgt = 1 / np.maximum(d, 1e-6); wgt /= wgt.sum(1, keepdims=True)
            if paint2d is not None and to2d is not None:              # a curved face (a round wall)
                Q, ea, ey, n0 = to2d(P[s])
                C0, h0 = paint2d(Q)
                hf = getattr(p, "height2d", None) or (lambda q: paint2d(q)[1])
                ga = (hf(Q + [ext, 0]) - h0) / ext; gy = (hf(Q + [0, ext]) - h0) / ext
                n = L.normalize(n0 - ga[:, None] * ea / np.einsum("ij,ij->i", ea, ea)[:, None]
                                - gy[:, None] * ey / np.einsum("ij,ij->i", ey, ey)[:, None])
                col[s] = np.asarray(C0, float) + (np.einsum("ij,ijk->ik", wgt, (p.C - p.C0)[j]) if offset else 0)
                nrm[s] = n
            elif paint2d is not None:                                  # a flat face, as bake_tex does it
                Q = np.c_[P[s], np.ones(s.sum())] @ p.fit2d
                C0, h0 = paint2d(Q)
                _, ha = paint2d(Q + [ext, 0]); _, hy = paint2d(Q + [0, ext])
                ga, gy = (ha - h0) / ext, (hy - h0) / ext
                ea, ey, n0 = p.axes2d
                n = L.normalize(n0[None] - ga[:, None] * ea[None] / (ea @ ea) - gy[:, None] * ey[None] / (ey @ ey))
                col[s] = np.asarray(C0, float) + (np.einsum("ij,ijk->ik", wgt, (p.C - p.C0)[j]) if offset else 0)
                nrm[s] = n
            elif getattr(p, "uvpaint", None) is not None:              # painted at its own coordinates
                st = np.einsum("ij,ijk->ik", wgt, np.asarray(p.st, float)[j])
                col[s] = p.uvpaint(st)
                nrm[s] = L.normalize(np.einsum("ij,ijk->ik", wgt, p.N[j]))
            else:
                paint3d = getattr(p, "paint3d", None)
                col[s] = paint3d(P[s], Nn[s]) if paint3d is not None else np.einsum("ij,ijk->ik", wgt, p.C[j])
                nrm[s] = L.normalize(np.einsum("ij,ijk->ik", wgt, p.N[j]))
            if isinstance(p.emissive, np.ndarray):
                emi[s] = np.einsum("ij,ij->i", wgt, p.emissive[j])
            elif callable(p.emissive):
                emi[s] = p.emissive(P[s])
            else:
                emi[s] = 1.0 if p.emissive else 0.0
        tn = np.c_[np.einsum("ij,ij->i", nrm, T), np.einsum("ij,ij->i", nrm, Bt), np.einsum("ij,ij->i", nrm, Nn)]
        tn[:, 2] = np.maximum(tn[:, 2], 0.05); tn = L.normalize(tn)
        cimg[r1, c1] = col; nimg[r1, c1] = tn * 0.5 + 0.5; eimg[r1, c1] = emi
    pi = nd.distance_transform_edt(~cov, return_distances=False, return_indices=True)
    cimg = cimg[pi[0], pi[1]]; nimg = nimg[pi[0], pi[1]]; eimg = eimg[pi[0], pi[1]]
    del pi
    cimg = np.clip(cimg, 0, 255).astype(np.uint8)
    nimg = np.clip(nimg * 255, 0, 255).astype(np.uint8)
    emap = None
    if eimg.max() > 0:
        emap = np.clip(cimg.astype(np.float32) * eimg[..., None], 0, 255).astype(np.uint8)
    return dict(V=V2, N=N2, F=F2, uv=uv, color=cimg, normal=nimg, emissive=emap,
                coverage=cov.mean(), cover=cov, layout=(vmap, idx, uv))


def bake_building2(parts, size, log=print):
    """bake_building with bake_tex2: big texture sets and curved faces."""
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    weights = [getattr(p, "weight", 1.0) for p in parts]
    t = time.time()
    lay = weighted_layout(GV, GF, GL, weights, size)
    log(f"    uv layout {time.time() - t:.0f} s")
    t = time.time()
    g = bake_tex2(parts, GV, GF, GL, size, lay, log=log)
    log(f"    bake {time.time() - t:.0f} s, texture used {g['coverage'] * 100:.0f}%")
    g["GL"] = GL
    return g


def texel_density(g, GL, labels, parts):
    """Texture pixels per metre for each part (the square root of texels per square metre)."""
    vmap, idx, uv = g["layout"]; V = g["V"]; F = g["F"]; size = g["color"].shape[0]
    a3 = 0.5 * np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1)
    d1 = uv[F[:, 1]] - uv[F[:, 0]]; d2 = uv[F[:, 2]] - uv[F[:, 0]]
    a2 = 0.5 * np.abs(d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]) * size * size
    out = {}
    for li, p in enumerate(parts):
        s = GL == li
        if s.any() and a3[s].sum() > 0:
            out[p.name] = float(np.sqrt(a2[s].sum() / a3[s].sum()))
    return out


# ---------------------------------------------------------------- added for the gatehouse
# Everything below is new; nothing above was changed, so the house and the tower rebuild the same. These are
# the watchtower script's own small helpers, made shared so the next buildings can use them, and a sweep (a
# moulding profile run along an arch).

def hsv(img):
    """Hue (degrees), saturation and value (0..1) of a picture array."""
    a = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("HSV")).astype(np.float32)
    return a[..., 0] * 360 / 255, a[..., 1] / 255, a[..., 2] / 255


def poly_mask(shape, polys):
    """A raster (rows, columns) that is True inside any of the polygons (lists of (column, row))."""
    im = Image.new("L", (shape[1], shape[0]), 0); d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon([tuple(map(float, q)) for q in p], fill=255)
    return np.asarray(im) > 0


def h01(a, b):
    """A repeatable pseudo-random number in 0..1 for each pair (a, b)."""
    x = np.sin(np.asarray(a, float) * 12.9898 + np.asarray(b, float) * 78.233) * 43758.5453
    return x - np.floor(x)


def tri(x):
    """A triangle wave 0..1..0 with period 2 (to walk back and forth over a swatch without a jump)."""
    return 1 - np.abs(np.mod(x, 2) - 1)


def densify(poly, step, closed=True):
    """Points along a polyline at most `step` apart (the corners kept)."""
    P = np.asarray(poly, float); out = []
    nxt = np.r_[P[1:], P[:1]] if closed else P[1:]
    for a, b in zip(P[:len(nxt)], nxt):
        n = max(1, int(np.ceil(np.linalg.norm(b - a) / step - 1e-9)))
        out += [a + (b - a) * k / n for k in range(n)]
    if not closed:
        out.append(P[-1])
    return np.array(out)


def outward2d(Q, closed=False):
    """The right-hand normal of a 2D polyline at each point (outward for a counter-clockwise outline)."""
    d = np.gradient(Q, axis=0) if not closed else (np.roll(Q, -1, 0) - np.roll(Q, 1, 0))
    n = np.c_[d[:, 1], -d[:, 0]]
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)


class BlockStone:
    """Stone laid block by block: each block of a face's grid takes its face from its own block-sized piece of
    one of his pictures, a piece where only that stone shows (chosen at random among every such piece), its light
    evened out a little toward the others. Stone from stone, whole blocks, no smear and no mirrored repeats."""
    def __init__(self, pic, mask, ppm, bw, ch, cover=0.9):
        self.pic, self.ppm, self.bw, self.ch = pic, ppm, bw, ch
        pw, ph = int(np.ceil(bw * ppm)) + 2, int(np.ceil(ch * ppm)) + 2
        ii = np.pad(mask.astype(np.int64).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
        rr, cc = np.mgrid[0:mask.shape[0] - ph:2, 0:mask.shape[1] - pw:2]
        area = ii[rr + ph, cc + pw] - ii[rr, cc + pw] - ii[rr + ph, cc] + ii[rr, cc]
        ok = area >= cover * pw * ph
        self.org = np.c_[cc[ok], rr[ok]].astype(float)
        assert len(self.org) > 50, len(self.org)
        P = pic.pic.astype(np.float64) * mask[..., None]
        iiC = np.pad(P.cumsum(0).cumsum(1), ((1, 0), (1, 0), (0, 0)))
        r0, c0 = rr[ok], cc[ok]
        sums = iiC[r0 + ph, c0 + pw] - iiC[r0, c0 + pw] - iiC[r0 + ph, c0] + iiC[r0, c0]
        self.mean = sums / np.maximum(area[ok], 1)[:, None]
        self.target = np.median(self.mean, 0)

    def colour(self, key, lx, ly, even=0.6):
        """key: a number per block; lx, ly: metres from the block's left end and its top."""
        k = (np.mod(np.asarray(key, float), 1.0) * len(self.org)).astype(int)
        c = self.org[k, 0] + 1 + np.asarray(lx) * self.ppm; r = self.org[k, 1] + 1 + np.asarray(ly) * self.ppm
        gain = (self.target / np.maximum(self.mean[k], 1.0)) ** even
        return L.bilinear(self.pic.pic, c, r) * gain

    def lum(self, key, lx, ly):
        k = (np.mod(np.asarray(key, float), 1.0) * len(self.org)).astype(int)
        c = self.org[k, 0] + 1 + np.asarray(lx) * self.ppm; r = self.org[k, 1] + 1 + np.asarray(ly) * self.ppm
        return L.bilinear(self.pic.lum, c, r)


def grid_paint(bs, u, v, seed=0.0, joint=0.2, relief=False):
    """Paint a face at its own coordinates (u along, v up, metres) block by block from a BlockStone (and, with
    relief, the blocks' relief: faces a little proud, joints sunk)."""
    u = np.asarray(u, float); v = np.asarray(v, float)
    ci = np.floor(v / bs.ch); x = u + h01(ci, 5.0 + seed) * bs.bw
    bi = np.floor(x / bs.bw); lx = x - bi * bs.bw; ly = (ci + 1) * bs.ch - v
    col = bs.colour(h01(ci * 57.0 + bi, 13.0 + seed), lx, ly)
    e = np.minimum(np.minimum(lx, bs.bw - lx), np.minimum(ly, bs.ch - ly))
    j = 1 - smoothstep(0.006, 0.02, e)
    col = col * (1 - joint * j)[:, None]
    if relief:
        return col, 0.008 * smoothstep(0.0, 0.06, e) - 0.012 * j
    return col


def homog_fit(src, dst):
    """The plane-to-picture warp (a 3x3 homography) through matching points: src (metres) -> dst (pixels)."""
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y, -u]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y, -v])
    return np.linalg.svd(np.array(A, float))[2][-1].reshape(3, 3)


def noise3(P, seed, f=1.0, k=3):
    """Smooth 3D noise about -1..1: a few sine waves in random directions, octave by octave."""
    rng = np.random.default_rng(seed); out = np.zeros(len(P)); a = 1.0; tot = 0.0
    for o in range(k):
        for _ in range(3):
            d = L.normalize(rng.normal(size=3)[None])[0]
            out += a * np.sin(P @ d * f * (2.1 ** o) * 2 * np.pi + rng.random() * 6.283); tot += a
        a *= 0.5
    return out / tot * 2.2


def cube_mesh(n):
    """A welded cube [-1,1]^3, each face an n x n grid, faces turned outward."""
    g = np.linspace(-1, 1, n); A, Bq = [m.ravel() for m in np.meshgrid(g, g, indexing="ij")]
    ids = np.arange(n * n).reshape(n, n)
    q = np.c_[ids[:-1, :-1].ravel(), ids[1:, :-1].ravel(), ids[:-1, 1:].ravel(), ids[1:, 1:].ravel()]
    Fq = np.r_[q[:, [0, 1, 2]], q[:, [1, 3, 2]]]
    Vs, Fs, off = [], [], 0
    for ax in range(3):
        for s in (-1.0, 1.0):
            P = np.zeros((n * n, 3)); P[:, ax] = s; P[:, (ax + 1) % 3] = A; P[:, (ax + 2) % 3] = Bq
            Vs.append(P); Fs.append(Fq + off); off += n * n
    V = np.concatenate(Vs); F = np.concatenate(Fs)
    _, idx, inv = np.unique(np.round(V * 1e5).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    V = V[idx]; F = inv.ravel()[F]
    F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    return V, orient(V, F, V[F].mean(1))


def sphere_mesh(n):
    """A unit sphere of latitude/longitude rings, faces turned outward."""
    lat = np.linspace(0, np.pi, n + 1)[1:-1]; lon = np.linspace(0, 2 * np.pi, 2 * n, endpoint=False)
    La, Lo = np.meshgrid(lat, lon, indexing="ij")
    V = np.c_[(np.sin(La) * np.sin(Lo)).ravel(), np.cos(La).ravel(), (np.sin(La) * np.cos(Lo)).ravel()]
    V = np.r_[V, [[0, 1, 0], [0, -1, 0]]]
    ids = np.arange(len(lat) * len(lon)).reshape(len(lat), len(lon))
    a = ids[:-1]; b = np.roll(a, -1, 1); c = ids[1:]; d = np.roll(c, -1, 1)
    F = np.r_[np.c_[a.ravel(), c.ravel(), b.ravel()], np.c_[b.ravel(), c.ravel(), d.ravel()],
              np.c_[np.full(len(lon), len(V) - 2), ids[0], np.roll(ids[0], -1)],
              np.c_[np.full(len(lon), len(V) - 1), np.roll(ids[-1], -1), ids[-1]]]
    return V, orient(V, F, V[F].mean(1))


def rot_y(a_deg):
    a = np.radians(a_deg)
    return np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])


def rot_x(a_deg):
    a = np.radians(a_deg)
    return np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])


def sweep(path, normals, depth_dir, profile, closed=False):
    """A moulding: the 2D `profile` (K points (n, d): n out from the path in the face's plane, d back into the
    wall along depth_dir) run along `path` (N points in 3D, with `normals` (N,3) in the face's plane). Returns
    V (N*K,3), F, s (metres along the path per vertex), w (metres along the profile per vertex), k (profile
    index per vertex). The caller turns the faces."""
    P = np.asarray(path, float); Nn = np.asarray(normals, float); D = np.asarray(depth_dir, float)
    pr = np.asarray(profile, float); K = len(pr); n = len(P)
    V = (P[:, None, :] + pr[None, :, 0:1] * Nn[:, None, :] + pr[None, :, 1:2] * D).reshape(-1, 3)
    ids = np.arange(n * K).reshape(n, K)
    if closed:
        ids = np.r_[ids, ids[:1]]
    a = ids[:-1, :-1]; b = ids[1:, :-1]; c = ids[:-1, 1:]; d = ids[1:, 1:]
    F = np.r_[np.c_[a.ravel(), b.ravel(), c.ravel()], np.c_[b.ravel(), d.ravel(), c.ravel()]]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    w = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))]
    S, Wd = np.meshgrid(s, w, indexing="ij")
    k = np.tile(np.arange(K), n)
    return V, F, S.ravel(), Wd.ravel(), k


def pointed_arch(half, y_spring, y_crown, n=40, y0=None, n_side=0):
    """A two-centred pointed arch (a Gothic arch) as a polyline from the left foot (or spring) over the crown to
    the right: half the clear width, the height where it springs, its crown. Each arc's centre is on the spring
    line on the far side of the middle. Returns points (x, y) and, per point, the outward normal in the plane
    (away from the opening)."""
    h = y_crown - y_spring
    c = (h * h - half * half) / (2 * half)          # the left arc's centre is at x = +c (c may be < 0: a blunt arch)
    R = half + c
    a0 = np.pi; a1 = np.arctan2(h, -c)              # from the left spring (angle pi about (c, ys)) to the crown
    t = np.linspace(a0, a1, n)
    left = np.c_[c + R * np.cos(t), y_spring + R * np.sin(t)]
    nl = np.c_[np.cos(t), np.sin(t)]
    right = left[::-1].copy(); right[:, 0] *= -1
    nr = nl[::-1].copy(); nr[:, 0] *= -1
    P = np.r_[left, right[1:]]; N = np.r_[nl, nr[1:]]
    k = n - 1                                         # the crown: a mitre between the two arcs
    N[k] = L.normalize((nl[-1] + nr[0])[None])[0] / max(np.cos(0.5 * np.arccos(np.clip(nl[-1] @ nr[0], -1, 1))), 0.3)
    if y0 is not None and n_side > 0:
        ys = np.linspace(y0, y_spring, n_side + 1)[:-1]
        P = np.r_[np.c_[np.full(n_side, -half), ys], P, np.c_[np.full(n_side, half), ys[::-1]]]
        N = np.r_[np.tile([-1.0, 0.0], (n_side, 1)), N, np.tile([1.0, 0.0], (n_side, 1))]
    return P, N


# ---------------------------------------------------------------- added for the round tent
# Everything below is new; nothing above was changed, so the house, the tower and the gatehouse rebuild the same.
# A felt tent is one smooth outline turned round its middle (the wall flowing into a domed roof), so its faces
# are measured along that outline (arc length s) instead of by height, which a Ring (above) cannot do where the
# roof lies nearly flat. And his straight-on views are lit from one side, so a copy of a view can be evened out
# to the same light all round before it paints its quarter.

class Rev:
    """A face turned round the Y axis from a profile: points (r_k, y_k) in order (r out from the middle, y up).
    Face coordinates (u, v) = (theta * R0, s): theta from +Z toward +X (as Ring), s = metres along the profile
    from its first point. `inward`: the face looks toward the axis (the inside of a wall, a ceiling)."""
    def __init__(self, r, y, R0, theta0=-np.pi, inward=False, n=6000):
        r = np.asarray(r, float); y = np.asarray(y, float)
        s = np.r_[0, np.cumsum(np.hypot(np.diff(r), np.diff(y)))]
        self.s_tab = np.linspace(0, s[-1], n)
        self.r_tab = np.interp(self.s_tab, s, r); self.y_tab = np.interp(self.s_tab, s, y)
        self.dr_tab = np.gradient(self.r_tab, self.s_tab); self.dy_tab = np.gradient(self.y_tab, self.s_tab)
        self.R0, self.t0, self.length = float(R0), float(theta0), float(s[-1])
        self.sign = -1.0 if inward else 1.0
        self._tree = cKDTree(np.c_[self.r_tab, self.y_tab])

    def r(self, s):
        return np.interp(s, self.s_tab, self.r_tab)

    def y(self, s):
        return np.interp(s, self.s_tab, self.y_tab)

    def s_at_y(self, y):
        """s where the profile reaches height y (for a part of the profile that rises)."""
        o = np.argsort(self.y_tab)
        return np.interp(y, self.y_tab[o], self.s_tab[o])

    def theta(self, P):
        t = np.arctan2(P[:, 0], P[:, 2])
        return self.t0 + np.mod(t - self.t0, 2 * np.pi)

    def frame(self, Q):
        t = Q[:, 0] / self.R0; s = Q[:, 1]
        r = self.r(s); dr = np.interp(s, self.s_tab, self.dr_tab); dy = np.interp(s, self.s_tab, self.dy_tab)
        ea = np.c_[np.cos(t), np.zeros_like(t), -np.sin(t)] * (r / self.R0)[:, None]
        ey = np.c_[dr * np.sin(t), dy, dr * np.cos(t)]
        n = L.normalize(np.cross(ea, ey)) * self.sign
        return ea, ey, n

    def to3d(self, Q, h=None):
        t = Q[:, 0] / self.R0; s = Q[:, 1]; r = self.r(s)
        V = np.c_[r * np.sin(t), self.y(s), r * np.cos(t)]
        if h is not None:
            V = V + self.frame(Q)[2] * np.asarray(h, float)[:, None]
        return V

    def to2d(self, P):
        rr = np.hypot(P[:, 0], P[:, 2])
        _, k = self._tree.query(np.c_[rr, P[:, 1]])
        # refine along the profile's tangent
        d = np.c_[rr - self.r_tab[k], P[:, 1] - self.y_tab[k]]
        s = np.clip(self.s_tab[k] + d[:, 0] * self.dr_tab[k] + d[:, 1] * self.dy_tab[k], 0, self.length)
        Q = np.c_[self.theta(P) * self.R0, s]
        ea, ey, n = self.frame(Q)
        return Q, ea, ey, n


class CropPic(Picture):
    """A piece of one of his pictures (a copy, cut to a box), so that a copy made from it (OnlyFrom) only ever
    borrows pixels from the same view, never from the view beside it on the same sheet."""
    def __init__(self, parent, box):
        c0, r0, c1, r1 = box
        self.rel, self.box = parent.rel, box
        self.img = parent.img[r0:r1, c0:c1]
        self.fg = parent.fg[r0:r1, c0:c1]
        self.pic = parent.pic[r0:r1, c0:c1].copy()
        self.H, self.W = self.fg.shape
        self.lum = (self.pic @ np.array([0.3, 0.55, 0.15], np.float32)) / 255
        self._rel = {}


def even_light(pic, region, sigma=(3.0, 40.0), target=None):
    """Even out a view's light in place: each pixel's colour is scaled by (target / the view's own colour blurred
    along the row), so a view lit warm on one side and cool on the other paints the same colour all round, its
    fine texture kept. region: bool mask of the pixels to change. target: (H,3) colour per row (default: the row's
    own mean). Returns the per-row blurred colour (for working out a shared target)."""
    m = region.astype(np.float32)
    w = nd.gaussian_filter(m, sigma) + 1e-6
    low = np.stack([nd.gaussian_filter(pic.pic[..., k] * m, sigma) / w for k in range(3)], -1)
    if target is not None:
        gain = np.clip(target[:, None, :] / np.maximum(low, 1.0), 0.5, 2.0)
        pic.pic = np.where(region[..., None], np.clip(pic.pic * gain, 0, 255), pic.pic).astype(np.float32)
        pic.lum = (pic.pic @ np.array([0.3, 0.55, 0.15], np.float32)) / 255
        pic._rel = {}
    return low
