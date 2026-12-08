"""X13 The Crescent Moon Sickle: sculpt, paint, bake.

How his picture was read. The picture holds TWO views of the sickle side by side on a flat warm-grey background. The
left view is flat-on: it gives the outline and all the paint. The right view is the same sickle turned (it shows the
thickness of the parts); it is not an exact turn of the left one (the crescent's tip, for one, lands somewhere a rigid
turn cannot put it), so it was used only to judge depths: the hoop's bar is square-ish (it looks wider when turned),
the haft is about as deep as it is wide, the band round the socket is a wide eight-sided collar. Every number below is
a pixel of the left view, which is upright as painted (no turning needed). The sickle is 1,455 px from the top of the
crescent to the point of the butt knob; at 90 cm, 1 px is 0.62 mm.
  crescent   (the "blade") one piece of violet and deep-blue crystal, cut out of the picture by its colour (the grey
             background is not black, so the cut-out is made by colour distance from the grey). It opens to the right.
             The sharp edge is the inner (hollow) curve, from the tip of the upper horn down round the opening to the tip
             of the small lower horn; it faces +X. The outer curve is a blunt rim about 3 mm thick. The crystal is thick
             in the middle (up to 2.0 cm, nearer the outer rim than the sharp edge) and thins to both edges.
             FACETS: the lines and tone changes he painted on the crystal were traced from the picture (where the colour
             and brightness change sharply), which splits the crescent into about 80 painted facets. Each one
             is built as ONE flat plane, tilted to follow the crystal's thickness there; neighbouring planes were fitted
             together so they meet along his painted line, and where two planes meet the edge is a real straight, crisp
             crease. Where a painted line is faint (in the dark blue middle) the traced facets are a best guess of
             the same size. The game model's triangles lie exactly on these facets, and each facet has its own corner points, so it
             is shaded flat (one normal per facet; the normal map adds only the fine relief).
             The tiny stars and the nebula inside the crystal are paint; the tiny white stars glow a little.
             The gold constellation (an eight-pointed star and dots joined by thin lines) is paint on the crystal,
             with a little relief.
  hoop       a bronze bar that leaves the socket on the right, swings out and up in a big arc and meets the crescent's
             inner edge just under the upper horn (the coordinator read "near the tip"; the picture has it at the root of
             the upper horn, at about col 292, row 172), ending there in a point set into the crystal. Crescent and hoop
             make a ring round a really open space. The bar is eight-sided (a square with its corners cut), 1.3 cm
             thick, as painted from the front and as the turned view suggests from the side.
  clamps     three bronze collars on the bar (cols 378-400 on the top run, under the orb, and rows 387-415 on the
             right side), eight-sided like the bar.
  orb        a cut red stone, 3.8 cm across, on the bar at the upper right, held in a bronze cup (a ring round its
             lower-left half) and the clamp under it. Built as a faceted ball of 80 flat faces, each shaded flat.
  socket     a bronze block that the crescent's neck goes down into, with a shield-shaped plate on its front (raised rim,
             an eight-pointed star in the middle) and a peaked top. A riveted eight-sided band (8 cm across, 3.4 cm tall)
             goes round the top of the haft and the block; the hoop goes into it on the right.
  haft       rough-hewn wood cut in long flat chisel planes: nine planes round, each running 10 to 20 cm before the
             next cut, so it is faceted, not round; as wide as painted on each row (4.0 to 4.3 cm, thicker at the top and
             bottom), a little crooked, as painted; as deep as it is wide (the turned view shows the same width).
  wrap       a broad band of dark-blue cloth wound round the haft in a little over two turns going up, each turn lying
             over the one below, with gold-stitched edges, a gold eight-pointed star and small gold sprigs (all paint).
  butt       an eight-sided bronze cap: a ring, a flared body with four rivets, and a faceted knob ending in a point.
The back is not painted. It is a copy of the front, mirrored (like seeing the front through the sickle), so the
constellation, the socket's star and the wrap's star are on both sides (a proposal); the wrap's back is painted from
the same place on the band in front.
Nothing hangs: the hoop and the orb are rigid.
Size (proposal): 90 cm from the top of the crescent to the point of the butt knob.
Origin (proposal): the grip point is the middle of the cloth wrap, on the haft's centre line: a hand holds a cloth
grip, and the wrap is the only padded place; the second hand goes on the bare wood below.
Nodes: "blade" (the crystal crescent only), "hilt" (everything else).
"""
import os, sys, time, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree, Delaunay
import kit, lib17 as L
from cutout import save_cutout

NAME, TITLE = "x13-the-crescent-moon-sickle", "The Crescent Moon Sickle"
ART = "x13-the-crescent-moon-sickle.png"
SCR = "/home/claude/work/fw05/x13-the-crescent-moon-sickle"
LENGTH_M = 0.90
DRAFT = os.environ.get("DRAFT", "0") == "1"
STAGE = os.environ.get("STAGE", "")
LEFT = 560                      # the left view is cols 0..559; the right view starts at col 640

# ---- the reading, in picture pixels (col, row)
T1 = (497.0, 103.0)             # tip of the upper horn
T2 = (378.0, 393.0)             # tip of the lower horn
INNER = (195.0, 320.0)          # a point on the inner (sharp) curve
NECK_END = 598                  # the crescent's neck goes down inside the socket to this row
SOCK_TOP, BAND = 511, (568.0, 622.0)
HAFT_ROWS = (600.0, 1396.0)
WRAP_ROWS = (800.0, 1056.0)
BUTT_ROWS = (1381.0, 1492.0)
ORB_C, ORB_R = (470.5, 212.5), 30.5
BAR_A = 10.6                    # the hoop bar: half its thickness (an eight-sided bar)
# the hoop's centre line, from the hidden end inside the band to its point in the crystal (measured off the picture:
# the middle of the bronze bar column by column along the top and bottom, row by row up the right side)
HOOP = [(342, 590), (346, 575), (352, 560), (362, 546), (375, 537), (390, 532), (400, 528), (410, 523), (420, 519),
        (430, 513), (440, 506), (450, 499), (460, 487), (470, 475), (480, 462), (490, 450), (497, 437), (507, 420),
        (511, 400), (516, 375), (519, 355), (520, 338), (518, 318), (514, 300), (509, 285), (503, 270), (496, 255),
        (488, 240), (470.5, 212.5), (447, 196), (426, 189), (410, 182), (395, 175), (380, 170), (355, 167.5),
        (330, 165.5), (308, 169), (292, 174)]
CLAMPS = [(389.0, 172.0, 11.0), (489.0, 243.0, 9.0), (511.0, 400.0, 13.0)]    # centre and half length along the bar
HMAX = 17.5                     # the crystal's greatest half thickness (px): 2.2 cm thick
E_SHARP, E_BLUNT = 0.45, 2.4    # half thickness at the sharp edge and at the blunt outer rim (px)
RIDGE_U = 0.60                  # where across the crescent (0 = sharp edge, 1 = outer rim) it is thickest


def smooth_curve(P, n):
    """A smooth curve through hand-read points (Catmull-Rom), n points evenly spaced."""
    P = np.asarray(P, float); P2 = np.r_[[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]
    out = []
    for i in range(1, len(P2) - 2):
        p0, p1, p2, p3 = P2[i - 1], P2[i], P2[i + 1], P2[i + 2]
        t = np.linspace(0, 1, 40, endpoint=False)[:, None]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    C = np.concatenate(out + [P[-1:]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]
    k = np.interp(np.linspace(0, s[-1], n), s, np.arange(len(C)))
    return np.c_[np.interp(k, np.arange(len(C)), C[:, 0]), np.interp(k, np.arange(len(C)), C[:, 1])]


# ======================================================================== the picture

def background_distance(img):
    """Colour distance of every pixel from the flat warm-grey background (fitted as a gentle slope)."""
    a = img.astype(float); H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    bm = np.zeros((H, W), bool); bm[:15] = 1; bm[-15:] = 1; bm[:, :15] = 1; bm[:, -15:] = 1; bm[:, 540:560] = 1
    A = np.c_[np.ones(bm.sum()), xx[bm], yy[bm]]
    bg = np.zeros_like(a)
    for c in range(3):
        co = np.linalg.lstsq(A, a[bm][:, c], rcond=None)[0]
        bg[..., c] = co[0] + co[1] * xx + co[2] * yy
    return np.sqrt(((a - bg) ** 2).sum(-1))


def mask_fn(img):
    """The cut-out: everything that differs from the grey by more than a little (the grey's own noise is under 4),
    smoothed by a pixel, specks dropped, pin-holes filled; the big openings stay open. Left view only."""
    d = background_distance(img)
    m = nd.gaussian_filter((d > 8).astype(float), 1.0) > 0.5
    m[:, LEFT:] = False
    lab, n = nd.label(m); s = nd.sum(m, lab, range(1, n + 1))
    keep = np.zeros(n + 1, bool); keep[1:] = s > 2000; m = keep[lab]
    holes = nd.binary_fill_holes(m) & ~m
    hl, hn = nd.label(holes)
    if hn:
        hs = nd.sum(holes, hl, range(1, hn + 1)); sm = np.zeros(hn + 1, bool); sm[1:] = hs < 3000; m |= sm[hl]
    return m


# ======================================================================== the facets of the crescent

def crescent_masks(P):
    """The crystal's outline: everything in the upper part of the picture that is not the hoop's bar, its clamps, the
    orb or the bronze socket (cut by where they are, not by colour, so his pale highlights on the crystal stay in),
    with the neck carried on down inside the socket; rounded off by a few pixels so the rim is smooth."""
    M, rows, cols, h, s = P.M, P.rows, P.cols, P.h, P.s
    hp = smooth_curve(HOOP, 3000)
    sl = np.r_[0, np.cumsum(np.hypot(*np.diff(hp, axis=0).T))]
    hp = hp[sl < sl[-1] - 30]          # the bar's point goes into the crystal: the crystal stays whole there
    hz = np.zeros(M.shape, bool)
    hz[np.clip(np.round(hp[:, 1]).astype(int), 0, M.shape[0] - 1), np.clip(np.round(hp[:, 0]).astype(int), 0, M.shape[1] - 1)] = True
    dh = nd.distance_transform_edt(~hz)
    bron = M & (h > 15) & (h < 70) & (s > 0.25)
    away = dh < BAR_A + 1.5
    for cx_, cy_, hl in CLAMPS:
        away |= np.hypot(cols - cx_, rows - cy_) < hl + 6
    away |= np.hypot(cols - ORB_C[0], rows - ORB_C[1]) < ORB_R + 7
    away |= (dh < BAR_A + 6) & bron
    sock = (rows > 504) & (cols > 248) & (cols < 340) & bron
    c = M & ~away & ~sock & (rows < 566)
    c = nd.binary_opening(c, iterations=2)
    c = kit.largest(c)
    disk = np.hypot(*np.mgrid[-4:5, -4:5]) <= 4
    c = nd.binary_closing(np.pad(c, 6), structure=disk)[6:-6, 6:-6] & ~away
    c = nd.binary_fill_holes(c)
    c = kit.largest(c) & (rows < 560)
    # the neck goes on down inside the socket (behind the shield and the band)
    neck = kit.poly(M.shape, [(222, 548), (262, 530), (330, 528), (346, 548), (340, NECK_END), (246, NECK_END)])
    geo = c | neck
    geo = nd.binary_fill_holes(geo)
    geo = nd.gaussian_filter(geo.astype(float), 1.5) > 0.5
    geo = kit.largest(geo & ~away)
    paint = c & M & ~(bron & (rows > 500))       # paint the crystal from crystal pixels (gold constellation included)
    return geo, paint


def edge_arcs(geo):
    """Split the crescent's outline at the two horn tips: arc A is the inner (sharp) curve, arc B the outer rim."""
    from skimage import measure
    cs = max(measure.find_contours(np.pad(geo, 1).astype(np.float32), 0.5), key=len) - 1    # (row, col)
    i1 = np.argmin(np.hypot(cs[:, 1] - T1[0], cs[:, 0] - T1[1]))
    i2 = np.argmin(np.hypot(cs[:, 1] - T2[0], cs[:, 0] - T2[1]))
    a, b = sorted((i1, i2))
    arc1 = cs[a:b + 1]; arc2 = np.r_[cs[b:], cs[:a + 1]]
    d1 = np.hypot(arc1[:, 1] - INNER[0], arc1[:, 0] - INNER[1]).min()
    d2 = np.hypot(arc2[:, 1] - INNER[0], arc2[:, 0] - INNER[1]).min()
    A, B = (arc1, arc2) if d1 < d2 else (arc2, arc1)
    return A, B, cs


def raster_pts(shape, pts):
    m = np.zeros(shape, bool)
    r = np.clip(np.round(pts[:, 0]).astype(int), 0, shape[0] - 1); c = np.clip(np.round(pts[:, 1]).astype(int), 0, shape[1] - 1)
    m[r, c] = True
    return m


def thickness(geo, A, B):
    """The crystal's smooth half thickness (px) before it is cut into facets: thin at the sharp edge, thickest a little
    nearer the outer rim, a blunt rim at the outside; thinner where the crescent is narrow (the horns)."""
    dA = nd.distance_transform_edt(~raster_pts(geo.shape, A)).astype(np.float32)
    dB = nd.distance_transform_edt(~raster_pts(geo.shape, B)).astype(np.float32)
    W = dA + dB
    u = dA / np.maximum(W, 1e-3)
    Hc = np.minimum(HMAX, 0.115 * W + 1.0)
    S = lambda t: 1 - (1 - np.clip(t, 0, 1)) ** 2
    h = np.where(u < RIDGE_U, E_SHARP + (Hc - E_SHARP) * S(u / RIDGE_U),
                 E_BLUNT + (Hc - E_BLUNT) * S((1 - u) / (1 - RIDGE_U)))
    h = np.maximum(h, E_SHARP)
    return np.where(geo, h, 0).astype(np.float32), dA, dB


def painted_facets(P, geo):
    """Trace his painted facets: where colour or brightness changes sharply, plus his thin light crease lines, as one
    'edge strength' picture; then grow regions out from the quietest spots until they meet on the strongest lines."""
    from skimage import color
    from skimage.segmentation import watershed
    from skimage.feature import peak_local_max
    a = P.R
    lab = color.rgb2lab(a)
    g = np.zeros(a.shape[:2])
    for c, wt in ((0, 1.0), (1, 0.6), (2, 0.6)):
        ch = nd.gaussian_filter(lab[..., c], 1.2)
        g += wt * np.hypot(nd.sobel(ch, 0), nd.sobel(ch, 1))
    Lm = nd.gaussian_filter(lab[..., 0], 1.0)
    ridge = np.maximum(Lm - nd.gaussian_filter(Lm, 4), 0)
    E = g / np.percentile(g[geo], 95) + 0.8 * ridge / np.percentile(ridge[geo], 95)
    E = np.where(geo, E, E[geo].max() * 2)
    Es = nd.gaussian_filter(E, 4)
    inner = nd.binary_erosion(geo, iterations=3)
    pk = peak_local_max(-Es, min_distance=9, labels=inner.astype(int), exclude_border=False)
    mk = np.zeros(E.shape, int); mk[pk[:, 0], pk[:, 1]] = np.arange(1, len(pk) + 1)
    ws = watershed(E, mk, mask=geo, compactness=0.0003)
    # fold tiny regions into the neighbour they share most border with
    for _ in range(3):
        ids, cnt = np.unique(ws[ws > 0], return_counts=True)
        small = ids[cnt < 140]
        if not len(small):
            break
        for k in small:
            reg = ws == k
            ring = nd.binary_dilation(reg, iterations=1) & ~reg & (ws > 0)
            if ring.any():
                v, c = np.unique(ws[ring], return_counts=True); ws[reg] = v[np.argmax(c)]
    # renumber 1..n
    u = np.unique(ws[ws > 0]); remap = np.zeros(ws.max() + 1, int); remap[u] = np.arange(1, len(u) + 1)
    return remap[ws], E


def edge_half(geo, A, B, dA, dB):
    """Half thickness of the rim at each outline point: sharp along the inner curve, blunt along the outer rim,
    blending over the last 25 px before each horn's tip (where the two edges meet)."""
    t = np.clip(dA / np.maximum(dA + dB, 1e-3), 0, 1)
    return E_SHARP + (E_BLUNT - E_SHARP) * np.clip((t - 0.15) / 0.7, 0, 1)


def facet_mesh(geo, lab, h, A, B, dA, dB, out_step=7.0, w_flat=1.0, w_h=0.12):
    """The crystal's front face as flat facets. Corners: every point where three painted facets (or two and the
    outline) meet, and points every 7 px round the outline. These are joined into triangles; each triangle belongs
    to the painted facet it lies in. Then all heights are solved at once so that every painted facet is one flat
    plane (as nearly as the corners allow), the whole stays close to the crystal's thickness, and the outline is
    the rim's thickness. Returns points (col, row), heights, triangles, the facet of each triangle."""
    from skimage import measure
    import scipy.sparse as sp
    from scipy.sparse.linalg import lsqr
    Hh, Ww = lab.shape
    lab0 = np.where(geo, lab, 0)
    # junctions: 2x2 blocks holding three or more different labels (0 = outside)
    a, b, c, d = lab0[:-1, :-1], lab0[:-1, 1:], lab0[1:, :-1], lab0[1:, 1:]
    st = np.sort(np.stack([a, b, c, d], -1), -1)
    nuniq = 1 + (st[..., 1:] != st[..., :-1]).sum(-1)
    J = nuniq >= 3
    J &= ~((st == 0).any(-1) & (nuniq == 3) & False)
    jl, jn = nd.label(nd.binary_dilation(J, iterations=2))
    jc = np.array(nd.center_of_mass(J, jl, range(1, jn + 1))) + 0.5 if jn else np.zeros((0, 2))
    # outline points, every out_step px
    cs = max(measure.find_contours(np.pad(geo, 1).astype(np.float32), 0.5), key=len) - 1
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(cs, axis=0).T))]
    k = np.interp(np.arange(0, seg[-1], out_step), seg, np.arange(len(cs)))
    O = np.c_[np.interp(k, np.arange(len(cs)), cs[:, 1]), np.interp(k, np.arange(len(cs)), cs[:, 0])]    # (col, row)
    # the horn tips exactly
    for T in (T1, T2):
        i = np.argmin(np.hypot(O[:, 0] - T[0], O[:, 1] - T[1])); O[i] = T
    # junctions on or near the outline snap onto it (they are where a painted line meets the rim)
    sdf = L.sdf_of_mask(geo, 0.0)
    J2 = np.c_[jc[:, 1], jc[:, 0]]
    sj = L.bilinear(sdf, J2[:, 0], J2[:, 1])
    near = sj < 4.0
    tO = cKDTree(O)
    dd, ii = tO.query(J2[near])
    O[ii[dd < out_step * 0.6]] = J2[near][dd < out_step * 0.6]       # move the nearest outline point onto it
    inner = J2[~near]
    inner = inner[tO.query(inner)[0] > 4.0]
    Pall = np.r_[O, inner]
    nO = len(O)
    tri = Delaunay(Pall).simplices
    cen = Pall[tri].mean(1)
    ok = L.bilinear(sdf, cen[:, 0], cen[:, 1]) > 0
    for i0, i1 in ((0, 1), (1, 2), (2, 0)):
        m = (Pall[tri[:, i0]] + Pall[tri[:, i1]]) / 2
        ok &= L.bilinear(sdf, m[:, 0], m[:, 1]) > -1.0
    tri = tri[ok]
    # which painted facet each triangle lies in: the most common label at seven points inside it
    W7 = np.array([[1, 1, 1], [4, 1, 1], [1, 4, 1], [1, 1, 4], [2, 2, 1], [2, 1, 2], [1, 2, 2]], float)
    W7 /= W7.sum(1, keepdims=True)
    S = np.einsum("kj,tjd->tkd", W7, Pall[tri])
    ls = lab[np.clip(np.round(S[..., 1]).astype(int), 0, Hh - 1), np.clip(np.round(S[..., 0]).astype(int), 0, Ww - 1)]
    tl = np.array([np.bincount(r[r > 0]).argmax() if (r > 0).any() else 1 for r in ls])
    # solve the heights
    nv = len(Pall); labs = np.unique(tl); li = {v: i for i, v in enumerate(labs)}; nr = len(labs)
    vr = np.unique(np.c_[np.repeat(tl, 3), tri.ravel()], axis=0)          # (label, vertex) pairs
    q = len(vr)
    rid = np.array([li[v] for v in vr[:, 0]]); vid = vr[:, 1]
    cx = np.bincount(rid, Pall[vid, 0], minlength=nr) / np.bincount(rid, minlength=nr)
    cy = np.bincount(rid, Pall[vid, 1], minlength=nr) / np.bincount(rid, minlength=nr)
    rows_, cols_, vals = [], [], []
    eq = np.arange(q)
    for j, coef in ((0, Pall[vid, 0] - cx[rid]), (1, Pall[vid, 1] - cy[rid]), (2, np.ones(q))):
        rows_.append(eq); cols_.append(nv + 3 * rid + j); vals.append(w_flat * coef)
    rows_.append(eq); cols_.append(vid); vals.append(-w_flat * np.ones(q))
    rhs = [np.zeros(q)]
    hv = L.bilinear(h, Pall[:, 0], Pall[:, 1])
    eo = L.bilinear(edge_half(geo, A, B, dA, dB), O[:, 0], O[:, 1])
    tgt = hv.copy(); tgt[:nO] = eo
    wv = np.full(nv, w_h); wv[:nO] = 3.0
    rows_.append(q + np.arange(nv)); cols_.append(np.arange(nv)); vals.append(wv); rhs.append(wv * tgt)
    Am = sp.coo_matrix((np.concatenate(vals), (np.concatenate(rows_), np.concatenate(cols_))), shape=(q + nv, nv + 3 * nr)).tocsr()
    x = lsqr(Am, np.concatenate(rhs), atol=1e-12, btol=1e-12, iter_lim=50000)[0]
    z = np.maximum(x[:nv], E_SHARP * 0.8)
    pl = x[nv:].reshape(nr, 3)
    res = np.abs(pl[rid, 0] * (Pall[vid, 0] - cx[rid]) + pl[rid, 1] * (Pall[vid, 1] - cy[rid]) + pl[rid, 2] - z[vid])
    # orient triangles counter-clockwise seen from the front (x right, y up)
    Vf = np.c_[Pall[:, 0], -Pall[:, 1], z]
    e1 = Vf[tri[:, 1]] - Vf[tri[:, 0]]; e2 = Vf[tri[:, 2]] - Vf[tri[:, 0]]
    tri = np.where((np.cross(e1, e2)[:, 2] < 0)[:, None], tri[:, [0, 2, 1]], tri)
    return dict(P=Pall, z=z, tri=tri, tl=tl, nO=nO, res=res, nfacets=nr)


class FacetSurface:
    """Height of the faceted front face at any picture point: the flat triangle it lies in."""
    def __init__(self, fm, geo):
        self.fm = fm
        self.d = Delaunay(fm["P"])
        keep = np.zeros(len(self.d.simplices), bool)
        key = {tuple(sorted(t)): True for t in fm["tri"].tolist()}
        for i, t in enumerate(self.d.simplices.tolist()):
            keep[i] = tuple(sorted(t)) in key
        self.keep = keep & np.isfinite(self.d.transform).all((1, 2))

    def z(self, x, y):
        """Each point takes the plane of the kept triangle it lies in; a point in a sliver left out along the outline
        takes the plane of the nearest kept triangle (carried on flat), so there are no dips at the rim."""
        P = np.c_[x, y]
        s = self.d.find_simplex(P)
        good = (s >= 0)
        good[good] = self.keep[s[good]]
        tri = np.full(len(P), -1); tri[good] = s[good]
        if (~good).any():
            kept = np.nonzero(self.keep)[0]
            cen = self.fm["P"][self.d.simplices[kept]].mean(1)
            tri[~good] = kept[cKDTree(cen).query(P[~good])[1]]
        T = self.d.transform[tri]
        bc = np.einsum("nij,nj->ni", T[:, :2], P - T[:, 2])
        bc = np.c_[bc, 1 - bc.sum(1)]
        zz = self.fm["z"][self.d.simplices[tri]]
        out = (bc * zz).sum(1)
        return np.maximum(np.where(np.isfinite(out), out, E_SHARP), E_SHARP * 0.8)


# ======================================================================== mesh builders

def octo_r(theta, a, k=np.pi / 4):
    """Distance to the outline of an eight-sided section with a flat face at theta = 0 (a = half its thickness)."""
    return a / np.cos(((theta + k / 2) % k) - k / 2)


def bar_tube(path, afn, n_around, corners_only=False, caps=True):
    """An eight-sided bar along a path in the picture plane (path: (N, 2) picture col, row). afn(t) -> half thickness,
    t from 0 to 1 along the path. A flat face looks at the viewer (+Z) and one away; the others are at 45 degrees."""
    P = np.c_[path[:, 0], -path[:, 1], np.zeros(len(path))]
    T = L.normalize(np.gradient(P, axis=0))
    Z = np.array([0, 0, 1.0]); Nin = np.cross(Z, T)
    k = np.pi / 4
    th = (k / 2 + k * np.arange(8)) if corners_only else np.linspace(0, 2 * np.pi, n_around, endpoint=False)
    t = np.linspace(0, 1, len(P))
    a = afn(t)
    r = octo_r(th[None, :], a[:, None])
    V = P[:, None] + r[..., None] * (np.cos(th)[None, :, None] * Z + np.sin(th)[None, :, None] * Nin[:, None])
    N, na = len(P), len(th)
    V = V.reshape(-1, 3)
    ids = np.arange(N * na).reshape(N, na)
    a_, c_ = ids[:-1], ids[1:]; b_ = np.roll(a_, -1, 1); d_ = np.roll(c_, -1, 1)
    F = np.r_[np.c_[a_.ravel(), c_.ravel(), b_.ravel()], np.c_[b_.ravel(), c_.ravel(), d_.ravel()]]
    if caps:
        p0, p1 = len(V), len(V) + 1
        V = np.r_[V, P[:1], P[-1:]]
        F = np.r_[F, np.c_[np.full(na, p0), ids[0], np.roll(ids[0], -1)], np.c_[np.full(na, p1), np.roll(ids[-1], -1), ids[-1]]]
    return V, orient_out(V, F, P)


def orient_out(V, F, centre_pts):
    cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    near = cKDTree(np.atleast_2d(centre_pts)).query(cen)[1]
    if (np.einsum("ij,ij->i", fn, cen - np.atleast_2d(centre_pts)[near]) < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return F


def ring_loop(centre, nrm, R, a, n_path, n_around, corners_only=False):
    """A closed eight-sided ring (the orb's cup) round centre, in the plane square to nrm."""
    nrm = L.normalize(np.asarray(nrm, float)); u = L.normalize(np.cross(nrm, [0, 0, 1.0])); w = np.cross(nrm, u)
    ph = np.linspace(0, 2 * np.pi, n_path, endpoint=False)
    P = centre + R * (np.cos(ph)[:, None] * u + np.sin(ph)[:, None] * w)
    T = L.normalize(-np.sin(ph)[:, None] * u + np.cos(ph)[:, None] * w)
    Rd = L.normalize(P - centre)
    k = np.pi / 4
    th = (k / 2 + k * np.arange(8)) if corners_only else np.linspace(0, 2 * np.pi, n_around, endpoint=False)
    r = octo_r(th, a)
    V = P[:, None] + r[None, :, None] * (np.cos(th)[None, :, None] * Rd[:, None] + np.sin(th)[None, :, None] * nrm)
    na = len(th); ids = np.arange(n_path * na).reshape(n_path, na)
    a_, c_ = ids, np.roll(ids, -1, 0); b_ = np.roll(a_, -1, 1); d_ = np.roll(c_, -1, 1)
    F = np.r_[np.c_[a_.ravel(), c_.ravel(), b_.ravel()], np.c_[b_.ravel(), c_.ravel(), d_.ravel()]]
    V = V.reshape(-1, 3)
    return V, orient_out(V, F, P)


def icosphere(sub):
    t = (1 + 5 ** 0.5) / 2
    V = np.array([[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t],
                  [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]], float)
    F = np.array([[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2],
                  [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11],
                  [6, 2, 10], [8, 6, 7], [9, 8, 1]])
    V = L.normalize(V)
    for _ in range(sub):
        V, F = midsplit(V, F); V = L.normalize(V)
    return V, F


def midsplit(V, F):
    """Split every triangle into four (new points at the middle of each side; flat, not pushed out)."""
    E = np.sort(np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], 1)
    u, inv = np.unique(E, axis=0, return_inverse=True); inv = inv.ravel()
    m = len(V) + np.arange(len(u))
    V2 = np.r_[V, (V[u[:, 0]] + V[u[:, 1]]) / 2]
    nf = len(F); a, b, c = F[:, 0], F[:, 1], F[:, 2]
    ab, bc, ca = m[inv[:nf]], m[inv[nf:2 * nf]], m[inv[2 * nf:]]
    return V2, np.r_[np.c_[a, ab, ca], np.c_[ab, b, bc], np.c_[ca, bc, c], np.c_[ab, bc, ca]]


def cross2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def poly_inset(poly, d):
    """A convex polygon (counter-clockwise, (K, 2)) moved inward by d on every side."""
    K = len(poly); out = []
    for i in range(K):
        p0, p1, p2 = poly[i - 1], poly[i], poly[(i + 1) % K]
        e1 = L.normalize(p1 - p0); e2 = L.normalize(p2 - p1)
        n1 = np.array([e1[1], -e1[0]]); n2 = np.array([e2[1], -e2[0]])        # outward for counter-clockwise
        A = np.array([n1, n2]); bb = np.array([n1 @ p0 - d, n2 @ p1 - d])
        out.append(np.linalg.solve(A, bb))
    return np.array(out)


def inpoly(Q, poly):
    """Which points Q (n, 2) lie inside the closed outline poly (m, 2) (crossing count)."""
    x, y = Q[:, 0:1], Q[:, 1:2]
    x0, y0 = poly[:, 0][None], poly[:, 1][None]
    x1, y1 = np.roll(poly[:, 0], -1)[None], np.roll(poly[:, 1], -1)[None]
    cr = ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / np.where(y1 == y0, 1e-12, y1 - y0) + x0)
    return (cr.sum(1) % 2) == 1


def cap_tris(B2, step):
    """Fill a closed outline (B2: (n, 2) points in order) with a Delaunay of the outline points and a grid inside."""
    lo, hi = B2.min(0), B2.max(0)
    gx, gy = np.meshgrid(np.arange(lo[0] + step / 2, hi[0], step), np.arange(lo[1] + step / 2, hi[1], step))
    G = np.c_[gx.ravel(), gy.ravel()]
    G = G[inpoly(G, B2)] if len(G) else G
    if len(G):
        G = G[cKDTree(B2).query(G)[0] > step * 0.45]
    Pp = np.r_[B2, G]
    tri = Delaunay(Pp).simplices
    tri = tri[inpoly(Pp[tri].mean(1), B2)]
    return Pp, tri


def extrude(poly, levels, to3d, edge_step=None, lvl_step=None, cap_step=None, caps=(True, True)):
    """A prism: a convex outline (counter-clockwise) moved along its own axis through levels [(w, inset)], each level
    the outline moved in by `inset` (chamfers). Faces are flat. to3d(u, v, w) -> (n, 3). edge_step / lvl_step /
    cap_step: dense points for the sculpt; None for the game model (corners only)."""
    rings = []
    ws = []
    for (w0, i0), (w1, i1) in zip(levels[:-1], levels[1:]):
        n = 1 if lvl_step is None else max(1, int(np.ceil(abs(w1 - w0) / lvl_step)))
        for f in np.linspace(0, 1, n, endpoint=False):
            ws.append((w0 + (w1 - w0) * f, i0 + (i1 - i0) * f))
    ws.append(levels[-1])
    for w, ins in ws:
        pg = poly_inset(poly, ins)
        if edge_step is not None:
            pts = []
            for i in range(len(pg)):
                p0, p1 = pg[i], pg[(i + 1) % len(pg)]
                m = max(1, int(np.ceil(np.linalg.norm(poly[(i + 1) % len(poly)] - poly[i]) / edge_step)))
                pts.append(p0 + (p1 - p0) * np.linspace(0, 1, m, endpoint=False)[:, None])
            pg = np.concatenate(pts)
        rings.append((w, pg))
    na = len(rings[0][1])
    V = np.concatenate([to3d(pg[:, 0], pg[:, 1], np.full(na, w)) for w, pg in rings])
    ids = np.arange(len(rings) * na).reshape(len(rings), na)
    a_, c_ = ids[:-1], ids[1:]; b_ = np.roll(a_, -1, 1); d_ = np.roll(c_, -1, 1)
    F = np.r_[np.c_[a_.ravel(), c_.ravel(), b_.ravel()], np.c_[b_.ravel(), c_.ravel(), d_.ravel()]]
    Vl, Fl = [V], [F]; off = len(V)
    for end, on in ((0, caps[0]), (-1, caps[1])):
        if not on:
            continue
        w, pg = rings[end]
        st = cap_step if cap_step is not None else 1e9
        Pp, tri = cap_tris(pg, st) if cap_step is not None else (pg, np.c_[np.zeros(na - 2, int), np.arange(1, na - 1), np.arange(2, na)])
        # the cap's outline points are the ring's own points
        idx = np.r_[ids[end], off + np.arange(len(Pp) - na)]
        Vl.append(to3d(Pp[na:, 0], Pp[na:, 1], np.full(len(Pp) - na, w))); off += len(Pp) - na
        Fl.append(idx[tri])
    V = np.concatenate(Vl); F = np.concatenate(Fl)
    # outward: away from the prism's middle
    cen = V.mean(0)
    fc = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    sgn = np.einsum("ij,ij->i", fn, fc - cen)
    F = np.where((sgn < 0)[:, None], F[:, [0, 2, 1]], F)
    return V, F


def octagon(ax, az):
    """Eight-sided outline (u = x, v = z) with flat faces at front, back and sides; ax, az = half width and depth."""
    k = np.pi / 4
    th = k / 2 + k * np.arange(8)
    r = 1 / np.cos(k / 2)
    return np.c_[ax * r * np.cos(th), az * r * np.sin(th)]


def dome(c, nrm, R, Hh, n):
    nrm = L.normalize(np.asarray(nrm, float)); u = L.normalize(np.cross(nrm, [0, 1.0, 0]) if abs(nrm[1]) < 0.9 else np.cross(nrm, [1.0, 0, 0]))
    w = np.cross(nrm, u)
    return L.ellipsoid(c, [R, R, Hh], n=n, axes=np.array([u, w, nrm]))


# ======================================================================== the parts

def build(P, t0):
    M, rows, cols, h_, s_, v_ = P.M, P.rows, P.cols, P.h, P.s, P.v
    st = 2.0 if DRAFT else 1.0                     # draft: everything coarser
    shape = M.shape
    bron = M & (h_ > 15) & (h_ < 70) & (s_ > 0.25)
    parts = []

    # ---------------- crescent
    geo, paint = crescent_masks(P)
    A, B, cs = edge_arcs(geo)
    hh, dA, dB = thickness(geo, A, B)
    lab, Emap = painted_facets(P, geo)
    fm = facet_mesh(geo, lab, hh, A, B, dA, dB)
    FS = FacetSurface(fm, geo)
    print(f"  crescent: {fm['nfacets']} painted facets, {len(fm['tri'])} flat triangles; facets flat to within "
          f"{fm['res'].mean():.2f} px on average; thickest {2 * fm['z'].max():.1f} px")
    # where the creases are (between facets, and the rim): the fine relief stays off them
    Hh, Ww = shape
    tl_img = np.zeros(shape, np.int32)
    from PIL import ImageDraw
    im = Image.new("I", (Ww, Hh), 0); dr = ImageDraw.Draw(im)
    for t, tr in enumerate(fm["tri"]):
        dr.polygon([tuple(fm["P"][i]) for i in tr], fill=int(fm["tl"][t]))
    tl_img = np.asarray(im, np.int32)
    crease = np.zeros(shape, bool)
    crease[:, 1:] |= tl_img[:, 1:] != tl_img[:, :-1]; crease[1:] |= tl_img[1:] != tl_img[:-1]
    near_c = nd.gaussian_filter((nd.binary_dilation(crease, iterations=2)).astype(np.float32), 1.0)
    det_c = P.det * (1 - np.clip(near_c * 1.6, 0, 1)) * geo
    # take out each facet's own average so the relief never tilts a facet
    labs_ = np.unique(tl_img[geo]); mean_f = np.zeros(tl_img.max() + 1, np.float32)
    mean_f[labs_] = nd.mean(det_c, tl_img, labs_)
    det_c = (det_c - mean_f[tl_img] * geo).astype(np.float32)
    zfront = lambda sd, x, y, e: FS.z(x, -y) * (sd > 0)
    rr_, cc_ = np.nonzero(geo)
    r0_, r1_, c0_, c1_ = rr_.min() - 4, rr_.max() + 5, cc_.min() - 4, cc_.max() + 5
    Vc, Fc = L.slab(geo[r0_:r1_, c0_:c1_], (r0_, c0_), 0.6 * st, zfront)
    cres = L.Part("crescent", Vc, Fc, fill="through", region=paint, budget=0, relief=[(det_c, 0.35)])
    # glow: the tiny white stars inside the crystal (small bright specks, not the gold constellation)
    Lum = P.R.astype(np.float32) @ np.array([0.3, 0.55, 0.15]) / 255
    spk = (Lum - nd.grey_opening(Lum, size=(6, 6))) > 0.16
    gold = (h_ > 22) & (h_ < 60) & (s_ > 0.28)
    spk &= paint & ~nd.binary_dilation(gold, iterations=2) & (s_ < 0.5) & (v_ > 0.55)
    spk &= nd.binary_erosion(geo, iterations=6)
    lab_s, ns = nd.label(spk); sz = nd.sum(spk, lab_s, range(1, ns + 1))
    keep = np.zeros(ns + 1, bool); keep[1:] = sz <= 25; spk = keep[lab_s]
    glow = np.clip(nd.gaussian_filter(nd.binary_dilation(spk, iterations=1).astype(np.float32), 0.9) * 1.6, 0, 1)
    cres.glow_img = glow
    print(f"  glow: {keep[1:].sum()} tiny stars in the crystal")
    nP = len(fm["P"]); nO = fm["nO"]; tri = fm["tri"]
    Vf = np.c_[fm["P"][:, 0], -fm["P"][:, 1], fm["z"]]; Vb = Vf * [1, 1, -1]
    E = np.r_[tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]]
    key = np.sort(E, 1); _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    bd = E[cnt[inv.ravel()] == 1]
    Fw = np.r_[np.c_[bd[:, 1], bd[:, 0], bd[:, 0] + nP], np.c_[bd[:, 1], bd[:, 0] + nP, bd[:, 1] + nP]]
    Fg = np.r_[tri, tri[:, [0, 2, 1]] + nP, Fw]
    cls = np.r_[fm["tl"], fm["tl"] + 100000, np.full(len(Fw), -1)]
    cres.game = lambda: (np.r_[Vf, Vb], Fg)
    cres.gclass, cres.gangle = cls, {-1: 45.0, "default": 180.0}
    cres.n_front = len(tri)
    parts.append(cres)

    # ---------------- hoop: the bar, its three clamps, the orb's cup, the orb
    hp = smooth_curve(HOOP, int(1400 / st))
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(hp, axis=0).T))]; Ltot = seg[-1]
    def bar_a(t):
        s = t * Ltot
        a = np.full_like(t, BAR_A)
        a = a + 2.0 * np.clip(1 - s / 60.0, 0, 1)                         # the strap widens into the band
        a = a * (1 - 0.78 * np.clip((s - (Ltot - 26)) / 26.0, 0, 1) ** 1.3)    # a point set into the crystal
        return a
    hzone = np.zeros(shape, bool)
    pr = np.clip(np.round(hp[:, 1]).astype(int), 0, Hh - 1); pc = np.clip(np.round(hp[:, 0]).astype(int), 0, Ww - 1)
    hzone[pr, pc] = True
    dist_h = nd.distance_transform_edt(~hzone)
    hreg = bron & (dist_h < 20) & ~((rows > 560) & (cols < 345))
    gpath_n = max(12, int(Ltot / 16))
    gp = smooth_curve(HOOP, gpath_n)
    bar = L.Part("bar", *bar_tube(hp, bar_a, int(64 / st)), fill="through", region=hreg, budget=0, relief=[(P.det, 0.45)])
    bar.game = lambda: bar_tube(gp, bar_a, 8, corners_only=True)
    bar.gclass, bar.gangle = None, {"default": 12.0}
    parts.append(bar)
    for ci, (cx_, cy_, hl) in enumerate(CLAMPS):
        j = np.argmin(np.hypot(hp[:, 0] - cx_, hp[:, 1] - cy_))
        sj = seg[j]
        sel = (seg >= sj - hl) & (seg <= sj + hl)
        sub = hp[sel]
        ln = seg[sel][-1] - seg[sel][0]
        def cl_a(t, ln=ln):
            s = t * ln
            return BAR_A + 3.3 - 1.8 * (np.clip(1 - s / 1.8, 0, 1) + np.clip(1 - (ln - s) / 1.8, 0, 1))
        gsub = sub[np.unique(np.r_[0, np.argmin(np.abs(np.r_[0, np.cumsum(np.hypot(*np.diff(sub, axis=0).T))] - 1.8)),
                                   np.argmin(np.abs(np.r_[0, np.cumsum(np.hypot(*np.diff(sub, axis=0).T))] - (ln - 1.8))), len(sub) - 1])]
        def cl_ag(t, ln=ln, sub=sub, gsub=gsub):
            ss = np.r_[0, np.cumsum(np.hypot(*np.diff(gsub, axis=0).T))]
            return cl_a(ss / max(ss[-1], 1e-6) * 1.0, ln=ss[-1])
        reg = bron & (np.hypot(cols - cx_, rows - cy_) < hl + 14)
        cp = L.Part(f"clamp{ci + 1}", *bar_tube(sub, cl_a, int(64 / st)), fill="through", region=reg, budget=0,
                    relief=[(P.det, 0.4)])
        cp.game = (lambda gsub=gsub, cl_ag=cl_ag: bar_tube(gsub, cl_ag, 8, corners_only=True))
        cp.gclass, cp.gangle = None, {"default": 12.0}
        parts.append(cp)
    # the orb and its cup
    oc = np.array([ORB_C[0], -ORB_C[1], 0.0])
    d_in = L.normalize(np.array([490 - 447.0, -(240 - 196.0), 0]))       # the bar's way through the orb
    perp = np.array([-d_in[1], d_in[0], 0.0])
    if perp[0] < 0:
        perp = -perp                                                    # points up and to the right
    al = np.radians(38)
    cup_n = L.normalize(perp * np.cos(al) + np.array([0, 0, 1.0]) * np.sin(al))     # its front half on the lower left
    cup_reg = bron & (np.hypot(cols - ORB_C[0], rows - ORB_C[1]) < ORB_R + 9)
    cup = L.Part("cup", *ring_loop(oc, cup_n, ORB_R + 2.6, 3.7, int(360 / st), int(32 / st)), fill="through",
                 region=cup_reg, budget=0, relief=[(P.det, 0.3)])
    cup.game = lambda: ring_loop(oc, cup_n, ORB_R + 2.6, 3.7, 24, 8, corners_only=True)
    cup.gclass, cup.gangle = None, {"default": 20.0}
    parts.append(cup)
    red = M & ((h_ < 16) | (h_ > 335)) & (s_ > 0.28) & (np.hypot(cols - ORB_C[0], rows - ORB_C[1]) < ORB_R)
    Vo, Fo = icosphere(1)
    Vs, Fs = Vo, Fo
    for _ in range(4 if not DRAFT else 2):
        Vs, Fs = midsplit(Vs, Fs)
    orb = L.Part("orb", oc + Vs * ORB_R, Fs, fill="through", region=nd.binary_erosion(red, iterations=1), budget=0, relief=[])
    orb.game = lambda: (oc + Vo * ORB_R, Fo)
    orb.gclass, orb.gangle = np.arange(len(Fo)), {"default": 0.0}
    parts.append(orb)

    # ---------------- haft: nine long chisel planes
    hr = np.arange(630, 1376)
    ext = np.array([(np.nonzero(M[r, 150:450])[0][[0, -1]] + 150) for r in hr], float)
    hw_raw = (ext[:, 1] - ext[:, 0]) / 2
    cen_raw = (ext[:, 0] + ext[:, 1]) / 2
    wz = (hr > WRAP_ROWS[0] - 12) & (hr < WRAP_ROWS[1] + 12)
    hw_raw[wz] = np.interp(hr[wz], hr[~wz], hw_raw[~wz])
    hw_s = nd.uniform_filter1d(nd.median_filter(hw_raw, 21, mode="nearest"), 41, mode="nearest") - 0.5
    cen_s = nd.uniform_filter1d(cen_raw, 81, mode="nearest")
    rng = np.random.default_rng(13)
    BR = np.r_[HAFT_ROWS[0], np.linspace(640, 1360, 12) + rng.uniform(-25, 25, 12), HAFT_ROWS[1]]
    BR = np.sort(BR)
    hw_fn = lambda r: np.interp(r, hr, hw_s)
    cen_b = np.interp(BR, hr, cen_s)
    cen_fn = lambda r: np.interp(r, BR, cen_b)
    K = 9
    phi = 2 * np.pi * np.arange(K) / K + rng.uniform(-0.12, 0.12, K)
    dK = np.zeros((K, len(BR)))
    for k in range(K):
        own = np.r_[True, rng.random(len(BR) - 2) < 0.4, True]          # this plane's own cuts
        side = abs(np.sin(phi[k])) > 0.85
        fv = rng.uniform(0.985, 1.02, own.sum()) if side else rng.uniform(0.90, 0.99, own.sum())
        dK[k] = np.interp(BR, BR[own], fv) * hw_fn(BR)
    nK = np.c_[np.sin(phi), np.cos(phi)]                                  # (x, z) directions; phi = 0 faces the viewer
    def haft_section(r):
        """Corners of the haft's section at rows r (n,) -> (n, K, 2) offsets (x, z) from the centre line."""
        d = np.array([np.interp(r, BR, dK[k]) for k in range(K)]).T      # (n, K)
        out = np.zeros((len(r), K, 2))
        for k in range(K):
            k2 = (k + 1) % K
            Am = np.array([nK[k], nK[k2]])
            out[:, k] = np.linalg.solve(Am[None].repeat(len(r), 0), np.c_[d[:, k], d[:, k2]][..., None])[..., 0]
        return out
    def haft_r(theta, r):
        """Distance from the centre line to the haft's surface in direction theta (0 = front, +X at 90 deg)."""
        d = np.array([np.interp(r, BR, dK[k]) for k in range(K)])         # (K, n)
        c = np.cos(theta[None] - phi[:, None])
        return np.min(np.where(c > 1e-3, d / np.maximum(c, 1e-3), 1e9), 0)
    def haft_mesh(rws, per_edge):
        S = haft_section(rws)                                             # (n, K, 2)
        f = np.linspace(0, 1, per_edge, endpoint=False)
        ring = np.concatenate([S[:, k:k + 1] + (S[:, (k + 1) % K:(k + 1) % K + 1] - S[:, k:k + 1]) * f[None, :, None]
                               for k in range(K)], 1)                     # (n, K*per_edge, 2)
        n, na = ring.shape[:2]
        V = np.c_[(cen_fn(rws)[:, None] + ring[..., 0]).ravel(), np.repeat(-rws, na), ring[..., 1].ravel()]
        ids = np.arange(n * na).reshape(n, na)
        a_, c_ = ids[:-1], ids[1:]; b_ = np.roll(a_, -1, 1); d_ = np.roll(c_, -1, 1)
        F = np.r_[np.c_[a_.ravel(), c_.ravel(), b_.ravel()], np.c_[b_.ravel(), c_.ravel(), d_.ravel()]]
        p0, p1 = len(V), len(V) + 1
        V = np.r_[V, [[cen_fn(rws[0]), -rws[0], 0]], [[cen_fn(rws[-1]), -rws[-1], 0]]]
        F = np.r_[F, np.c_[np.full(na, p0), ids[0], np.roll(ids[0], -1)], np.c_[np.full(na, p1), np.roll(ids[-1], -1), ids[-1]]]
        axis_pts = np.c_[cen_fn(rws), -rws, np.zeros(n)]
        return V, orient_out(V, F, axis_pts)
    wrap_th0, wrap_th1 = -2 * np.pi - np.pi / 2 - 0.4, np.pi / 2 + 0.4
    WC0, PITCH, WB = 878.0, 95.0, 98.0
    wrap_row = lambda th, v: WC0 - PITCH * th / (2 * np.pi) + v
    # the band as seen from the front: which pixels are wrap (by its own geometry)
    th_f = np.arcsin(np.clip((cols - cen_fn(np.clip(rows, 600, 1390))) / 34.0, -1, 1))
    wrap_zone = np.zeros(shape, bool)
    for m in (0, -1):
        tt = th_f + 2 * np.pi * m
        okm = (tt >= wrap_th0) & (tt <= wrap_th1)
        rc = wrap_row(tt, 0)
        wrap_zone |= okm & (np.abs(rows - rc) <= WB / 2)
    wrap_zone &= M & (rows > 780) & (rows < 1070)
    haft_reg = M & (rows > 628) & (rows < 1378) & ~nd.binary_dilation(wrap_zone, iterations=3) & ~bron
    rws_s = np.arange(HAFT_ROWS[0], HAFT_ROWS[1] + 0.01, 0.6 * st)
    haft = L.Part("haft", *haft_mesh(rws_s, int(12 / st)), fill="rot",
                  axis=(np.array([float(cen_fn(1000)), 0, 0]), np.array([0, 1.0, 0])), region=haft_reg, budget=0,
                  relief=[(P.det, 0.8)])
    haft.game = lambda: haft_mesh(BR, 1)
    haft.gclass, haft.gangle = None, {"default": 2.0}
    haft.squeeze = lambda V: np.c_[cen_fn(-V[:, 1]) + (V[:, 0] - cen_fn(-V[:, 1])) * 0.9, V[:, 1], V[:, 2]]
    parts.append(haft)

    # ---------------- wrap: a cloth band wound round the haft, each turn over the one below
    WT = 1.6
    def wrap_mesh(nth, nv, inner=True):
        th = np.linspace(wrap_th0, wrap_th1, nth); vv = np.linspace(-WB / 2, WB / 2, nv)
        TH, VV = np.meshgrid(th, vv, indexing="ij")
        R = wrap_row(TH, VV)
        # the cloth lies on the haft's flat chisel planes, its folds over the corners a little rounded
        hr_ = np.mean([haft_r((TH + dt).ravel(), R.ravel()) for dt in np.linspace(-0.12, 0.12, 9)], 0).reshape(TH.shape)
        base = hr_ + 1.1 + 2.2 * (TH - wrap_th0) / (2 * np.pi)
        def sheet(off):
            rr = base + off
            return np.stack([cen_fn(R) + rr * np.sin(TH), -R, rr * np.cos(TH)], -1)
        Vo_ = sheet(WT).reshape(-1, 3); Vi_ = sheet(0.0).reshape(-1, 3)
        ids = np.arange(nth * nv).reshape(nth, nv)
        a_, b_, c_, d_ = ids[:-1, :-1], ids[:-1, 1:], ids[1:, :-1], ids[1:, 1:]
        Fo_ = np.r_[np.c_[a_.ravel(), b_.ravel(), c_.ravel()], np.c_[b_.ravel(), d_.ravel(), c_.ravel()]]
        n = len(Vo_)
        V = np.r_[Vo_, Vi_]
        Fl = [Fo_]
        if inner:
            Fl.append(Fo_[:, [0, 2, 1]] + n)
        loop = np.r_[ids[:, 0], ids[-1, 1:], ids[::-1, -1][1:], ids[0, ::-1][1:-1]]
        l2 = np.roll(loop, -1)
        Fl.append(np.r_[np.c_[loop, l2, loop + n], np.c_[l2, l2 + n, loop + n]])
        F = np.concatenate(Fl)
        # outward: away from the haft's centre line
        fc = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
        radial = fc - np.c_[cen_fn(-fc[:, 1]), fc[:, 1], np.zeros(len(fc))]
        top_ok = np.einsum("ij,ij->i", fn[:len(Fo_)], radial[:len(Fo_)]).mean() > 0
        if not top_ok:
            F = F[:, [0, 2, 1]]
        return V, F, TH, VV
    Vw, Fw_, THw, VVw = wrap_mesh(int(1400 / st), int(130 / st), inner=False)   # its underside lies on the wood
    wrap = L.Part("wrap", Vw, Fw_, fill="map", region=wrap_zone, budget=0, relief=[(P.det, 0.6)])
    # hidden points copy the same place on the band in front (the back of each turn from the front of that turn)
    th_all = np.r_[THw.ravel(), THw.ravel()]; v_all = np.r_[VVw.ravel(), VVw.ravel()]
    tt = th_all.copy()
    m = np.round(tt / (2 * np.pi)); rel = tt - 2 * np.pi * m
    lim = 1.05
    rel2 = np.where(np.abs(rel) > lim, np.sign(rel) * np.clip(np.pi - np.abs(rel), 0, lim), rel)
    tgt = rel2 + 2 * np.pi * m
    tgt = np.where(tgt < wrap_th0, tgt + 2 * np.pi, np.where(tgt > wrap_th1, tgt - 2 * np.pi, tgt))
    Rt = wrap_row(tgt, v_all)
    rt = 34.0
    TGT = np.c_[cen_fn(Rt) + rt * 0.92 * np.sin(tgt), -Rt, rt * np.cos(tgt)]
    tree_w = cKDTree(Vw)
    wrap.mapfn = lambda Q: TGT[tree_w.query(Q)[1]]
    wrap.squeeze = lambda V: np.c_[cen_fn(-V[:, 1]) + (V[:, 0] - cen_fn(-V[:, 1])) * 0.92, V[:, 1], V[:, 2]]
    wrap.game = lambda: wrap_mesh(40, 3, inner=False)[:2]
    wrap.gclass, wrap.gangle = None, {"default": 35.0}
    parts.append(wrap)

    # ---------------- socket: the block, the shield plates, the riveted band
    SC = float(cen_fn(630))
    sreg = bron & (rows > 500) & (rows < 645) & (cols > 222) & (cols < 362)
    es, ls_, cs_ = (1.2 * st, 1.0 * st, 1.0 * st)
    core_poly = np.array([[30, -34], [30, 34], [24, 40], [-24, 40], [-30, 34], [-30, -34], [-24, -40], [24, -40]], float)
    core_poly = core_poly[::-1] if cross2(core_poly[1] - core_poly[0], core_poly[2] - core_poly[1]) < 0 else core_poly
    to_v = lambda u, w_, row: np.c_[SC + u, -row, w_]
    core_lv = [(515.0, 3.0), (518.0, 0.0), (628.0, 0.0)]
    core = L.Part("core", *extrude(core_poly, core_lv, lambda u, v, w: to_v(u, v, w), es, ls_, cs_, caps=(True, False)),
                  fill="through", region=sreg, budget=0, relief=[(P.det, 0.4)])
    core.game = lambda: extrude(core_poly, core_lv, lambda u, v, w: to_v(u, v, w), caps=(True, False))
    core.gclass, core.gangle = None, {"default": 5.0}
    parts.append(core)
    SH = np.array([[253, 527], [262, 512], [324, 512], [333, 527], [333, 612], [293, 640], [253, 612]], float)
    SH[:, 0] += SC - 293.0
    shp = np.c_[SH[:, 0], -SH[:, 1]]
    if cross2(shp[1] - shp[0], shp[2] - shp[1]) < 0:
        shp = shp[::-1]
    for side, sg in (("front", 1.0), ("back", -1.0)):
        lv = [(40.0, 0.0), (44.6, 0.0), (46.0, 1.4)]
        to3 = (lambda sg: (lambda u, v, w: np.c_[u, v, sg * w]))(sg)
        sp_ = L.Part(f"shield_{side}", *extrude(shp, lv, to3, 0.8 * st, 0.8 * st, 0.8 * st), fill="through", region=sreg,
                     budget=0, relief=[(P.det, 0.9)])
        sp_.game = (lambda lv=lv, to3=to3: extrude(shp, lv, to3, edge_step=None, lvl_step=None, cap_step=9.0))
        sp_.gclass, sp_.gangle = None, {"default": 5.0}
        parts.append(sp_)
    band_poly = octagon(64.0, 44.0)
    band_lv = [(BAND[0], 2.2), (BAND[0] + 2.2, 0.0), (BAND[1] - 2.2, 0.0), (BAND[1], 2.2)]
    band = L.Part("band", *extrude(band_poly, band_lv, lambda u, v, w: to_v(u, v, w), es, ls_, cs_), fill="rot",
                  axis=(np.array([SC, 0, 0]), np.array([0, 1.0, 0])), region=sreg & (rows > 562) & (rows < 628),
                  budget=0, relief=[(P.det, 0.5)])
    band.game = lambda: extrude(band_poly, band_lv, lambda u, v, w: to_v(u, v, w), cap_step=20.0)
    band.gclass, band.gangle = None, {"default": 5.0}
    band.squeeze = lambda V: np.c_[SC + (V[:, 0] - SC) * 0.94, V[:, 1], V[:, 2]]
    parts.append(band)
    # four rivets on the band's slanted faces (two painted, two on the back)
    e0, e1 = band_poly[0], band_poly[1]
    for nm, sx, sz in (("rv_b1", 1, 1), ("rv_b2", -1, 1), ("rv_b3", 1, -1), ("rv_b4", -1, -1)):
        q0 = np.array([sx * 26.5 * 1.0, sz * 44.0]); q1 = np.array([sx * 64.0, sz * 18.2])
        p_ = q0 + 0.68 * (q1 - q0); nn = L.normalize(np.array([sx * 25.8, sz * 37.5]))
        c3 = np.array([SC + p_[0], -593.0, p_[1]]); n3 = np.array([nn[0], 0, nn[1]])
        rv = L.Part(nm, *dome(c3, n3, 6.5, 3.6, int(64 / st)), fill="through", region=sreg & (rows > 575) & (rows < 612),
                    budget=0, relief=[])
        rv.game = (lambda c3=c3, n3=n3: dome(c3, n3, 6.5, 3.6, 10))
        rv.gclass, rv.gangle = None, {"default": 35.0}
        parts.append(rv)

    # ---------------- butt cap: eight-sided, ring, flared body, faceted knob
    br = np.arange(int(BUTT_ROWS[0]), int(BUTT_ROWS[1]))
    bext = np.array([(np.nonzero(M[r, 150:450])[0][[0, -1]] + 150) if M[r, 150:450].any() else (293, 293) for r in br], float)
    bhw = (bext[:, 1] - bext[:, 0]) / 2
    bcen = float(np.median((bext[:, 0] + bext[:, 1]) / 2))
    bh = lambda r: float(np.interp(r, br, nd.median_filter(bhw, 3, mode="nearest")))
    RING = [(1381.0, bh(1390) - 2.0), (1383.0, bh(1390)), (1398.0, bh(1390)), (1400.5, bh(1405) - 3.0),
            (1402.5, bh(1406)), (1441.0, bh(1440)), (1446.0, bh(1446) - 1.0), (1462.0, bh(1462)), (1478.0, bh(1478)),
            (1488.0, bh(1487)), (BUTT_ROWS[1], 0.0)]
    oct1 = octagon(1.0, 1.0)
    def butt_mesh(dense):
        rws = []; aps = []
        for (r0, a0), (r1, a1) in zip(RING[:-1], RING[1:]):
            n = max(1, int(np.ceil((r1 - r0) / (0.6 * st)))) if dense else 1
            for f in np.linspace(0, 1, n, endpoint=False):
                rws.append(r0 + (r1 - r0) * f); aps.append(a0 + (a1 - a0) * f)
        rws.append(RING[-1][0]); aps.append(RING[-1][1])
        per = int(10 / st) if dense else 1
        f = np.linspace(0, 1, per, endpoint=False)
        ring = np.concatenate([oct1[k] + (oct1[(k + 1) % 8] - oct1[k]) * f[:, None] for k in range(8)])
        na = len(ring); n = len(rws)
        aps = np.asarray(aps); rws = np.asarray(rws)
        V = np.c_[(bcen + aps[:, None] * ring[None, :, 0]).ravel(), np.repeat(-rws, na), (aps[:, None] * ring[None, :, 1]).ravel()]
        ids = np.arange(n * na).reshape(n, na)
        last = ids[-1]
        V = np.r_[V, [[bcen, -rws[-1], 0.0]], [[bcen, -rws[0], 0.0]]]
        tip, top = len(V) - 2, len(V) - 1
        a_, c_ = ids[:-2], ids[1:-1]; b_ = np.roll(a_, -1, 1); d_ = np.roll(c_, -1, 1)
        F = np.r_[np.c_[a_.ravel(), c_.ravel(), b_.ravel()], np.c_[b_.ravel(), c_.ravel(), d_.ravel()],
                  np.c_[ids[-2], np.full(na, tip), np.roll(ids[-2], -1)],
                  np.c_[np.full(na, top), ids[0], np.roll(ids[0], -1)]]
        return V, orient_out(V, F, np.c_[np.full(n, bcen), -rws, np.zeros(n)])
    breg = M & (rows > 1376)
    butt = L.Part("butt", *butt_mesh(True), fill="rot", axis=(np.array([bcen, 0, 0]), np.array([0, 1.0, 0])),
                  region=breg, budget=0, relief=[(P.det, 0.5)])
    butt.squeeze = lambda V: np.c_[bcen + (V[:, 0] - bcen) * 0.92, V[:, 1], V[:, 2]]
    butt.game = lambda: butt_mesh(False)
    butt.gclass, butt.gangle = None, {"default": 5.0}
    parts.append(butt)
    for nm, ang in (("rv_c1", 0.0), ("rv_c2", np.pi / 2), ("rv_c3", -np.pi / 2), ("rv_c4", np.pi)):
        ap = bh(1416)
        c3 = np.array([bcen + ap * np.sin(ang), -1416.0, ap * np.cos(ang)])
        n3 = np.array([np.sin(ang), 0.12, np.cos(ang)])
        rv = L.Part(nm, *dome(c3, n3, 7.0, 3.8, int(64 / st)), fill="through", region=breg & (rows > 1402) & (rows < 1432),
                    budget=0, relief=[])
        rv.game = (lambda c3=c3, n3=n3: dome(c3, n3, 7.0, 3.8, 10))
        rv.gclass, rv.gangle = None, {"default": 35.0}
        parts.append(rv)

    def fix_src(parts):
        """Faces his picture cannot show, painted from plain bronze he did paint: the block's top and sides (from the
        shield's plain rim strip, row by row), and the band's top and bottom faces (from the middle of its side)."""
        for p in parts:
            if p.name == "core":
                hid = (np.abs(p.N[:, 1]) > 0.6) | (np.abs(p.N[:, 0]) > 0.6)
                row = np.clip(-p.V[:, 1], 532, 604)
                p.src[hid] = np.c_[SC - 36.0 + 0.5 * np.sin(p.V[:, 2] * 0.3), row][hid]
                print(f"  socket block: {hid.sum()} hidden points painted from the shield's plain rim")
            if p.name == "band":
                hid = np.abs(p.N[:, 1]) > 0.6
                p.src[hid] = np.c_[SC + np.clip(p.V[:, 0] - SC, -60, 60) * 0.9, np.full(len(p.V), 590.0)][hid]
                print(f"  band: {hid.sum()} top and bottom points painted from its side")

    for p in parts:
        p.shape = shape
    info = dict(fix_src=fix_src, geo=geo, fm=fm, A=A, B=B, dA=dA, dB=dB, hw_fn=hw_fn, cen_fn=cen_fn, SC=SC, bcen=bcen, glow=glow,
                wrap_zone=wrap_zone, lab=lab, tl_img=tl_img)
    return parts, info


# ======================================================================== game model, bake and save

def smooth_groups(V, F, cls, angles):
    """Which triangles share their surface directions at their corners (shade as one smooth surface): neighbours of
    the same class meeting at less than the class's angle. Everything else gets its own direction (a crisp edge)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    nf = len(F)
    cls = np.zeros(nf, np.int64) if cls is None else np.asarray(cls, np.int64)
    fn = L.normalize(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]))
    E = np.sort(np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], 1)
    tid = np.tile(np.arange(nf), 3)
    order = np.lexsort((E[:, 1], E[:, 0])); E, tid = E[order], tid[order]
    same = np.all(E[1:] == E[:-1], 1)
    t1, t2 = tid[:-1][same], tid[1:][same]
    thr = np.array([angles.get(int(c), angles["default"]) for c in cls[t1]])
    ang = np.degrees(np.arccos(np.clip(np.einsum("ij,ij->i", fn[t1], fn[t2]), -1, 1)))
    link = (cls[t1] == cls[t2]) & (ang < thr)
    G = coo_matrix((np.ones(link.sum()), (t1[link], t2[link])), shape=(nf, nf))
    return connected_components(G, directed=False)[1]


def finish(parts, P, scale, origin, weights, extra, t0, pre=None):
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    shape = parts[0].shape
    L.paint(parts, L.Camera(), shape, tol=3.0, log=lambda *a: None)
    if pre:
        pre(parts)
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)                         # the fine relief (surface directions) ...
    for p in parts:                               # ... but colours taken where the points were before it
        p.C = L.bilinear(P.pic.astype(np.float32), p.src[:, 0], p.src[:, 1])
        if getattr(p, "smoother", None) is not None:
            p.C = p.smoother(p.C, 8)
        if getattr(p, "glow_img", None) is not None:
            p.emissive = np.clip(L.bilinear(p.glow_img, p.src[:, 0], p.src[:, 1]), 0, 1)
    for p, v0 in zip(parts, V0):
        p.V = v0
    # the game model, part by part, with its smoothing groups
    GV, GF, GL, GG = [], [], [], []
    off = goff = 0
    for li, p in enumerate(parts):
        L._GAME[0] = True
        try:
            v, f = p.game()
        finally:
            L._GAME[0] = False
        v, f = np.asarray(v, float), np.asarray(f, np.int64)
        f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
        ar = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1)
        cl = getattr(p, "gclass", None)
        if cl is not None and len(cl) == len(ar):
            cl = np.asarray(cl)[ar > 1e-9]
        f = f[ar > 1e-9]
        g = smooth_groups(v, f, cl, p.gangle)
        GV.append(v); GF.append(f + off); GL.append(np.full(len(f), li)); GG.append(g + goff)
        off += len(v); goff += g.max() + 1
        p.game_tris = len(f)
    GV, GF, GL, GG = np.concatenate(GV), np.concatenate(GF), np.concatenate(GL), np.concatenate(GG)
    print(f"  game model {len(GF):,} triangles, {GG.max() + 1:,} flat or smooth surfaces")
    # texture shared by interest: busy parts get more
    GVs = GV.copy()
    for li, p in enumerate(parts):
        vi = np.unique(GF[GL == li])
        c = GV[vi].mean(0)
        GVs[vi] = c + (GV[vi] - c) * np.sqrt(weights.get(p.name, 1.0))
    vmap, idx, uv = L.uv_layout(GVs, GF, 1024)
    # split every corner by its smoothing group, so each facet keeps its own flat surface direction
    nf = len(GF)
    gg3 = np.repeat(GG, 3)
    k1, inv1 = np.unique(np.c_[GF.ravel(), gg3], axis=0, return_inverse=True)
    GVsp = GV[k1[:, 0]]; GFsp = inv1.ravel().reshape(nf, 3)
    k2, inv2 = np.unique(np.c_[idx.ravel(), gg3], axis=0, return_inverse=True)
    inv2 = inv2.ravel()
    vmap2 = np.zeros(len(k2), np.int64); vmap2[inv2] = inv1.ravel()
    uv2 = uv[k2[:, 0]]; idx2 = inv2.reshape(nf, 3)
    # the crescent's front faces are baked from the sculpt's front half only, its back faces from the back half
    class Half:
        def __init__(self, p, sel):
            self.V, self.C, self.N = p.V[sel], p.C[sel], p.N[sel]
            self.emissive = p.emissive[sel] if isinstance(p.emissive, np.ndarray) else False
    c0 = parts[0]; nfr = c0.n_front
    bparts = list(parts) + [Half(c0, c0.V[:, 2] >= -1e-6), Half(c0, c0.V[:, 2] <= 1e-6)]
    GLb = GL.copy(); GLb[:nfr] = len(parts); GLb[nfr:2 * nfr] = len(parts) + 1
    g = L.bake(bparts, GVsp, GFsp, GLb, 1024, layout=(vmap2, idx2, uv2))
    print(f"  texture coverage {g['coverage'] * 100:.0f}%")
    M = np.eye(3) * scale
    g2 = L.transform_game(g, M, -(M @ np.asarray(origin, float)))
    names = [p.name for p in parts]
    gidx = {"blade": [0], "hilt": list(range(1, len(parts)))}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="blades", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    json.dump({p.name: [int(p.ntri), int(p.game_tris)] for p in parts}, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    Image.fromarray(g["color"]).save(os.path.join(SCR, "texture.jpg"), quality=90)
    Image.fromarray(g["normal"]).save(os.path.join(SCR, "normal.jpg"), quality=90)
    if g.get("emissive") is not None:
        Image.fromarray(g["emissive"]).save(os.path.join(SCR, "glow.jpg"), quality=90)
    print(str(info))
    return info


def blade_curve(geo, A, B, dA, dB):
    """16 points along the middle of the crescent, from where it leaves the socket to the tip of the upper horn."""
    from skimage.morphology import skeletonize
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    core = geo & (np.arange(geo.shape[0])[:, None] < SOCK_TOP)
    sk = skeletonize(nd.binary_opening(core, iterations=2))
    sr, sc = np.nonzero(sk); idx = -np.ones(sk.shape, np.int64); idx[sr, sc] = np.arange(len(sr))
    E = []
    for drr in (-1, 0, 1):
        for dcc in (-1, 0, 1):
            if drr or dcc:
                r2, c2 = sr + drr, sc + dcc; ok = idx[r2, c2] >= 0
                E.append(np.c_[idx[sr[ok], sc[ok]], idx[r2[ok], c2[ok]], np.full(ok.sum(), np.hypot(drr, dcc))])
    E = np.concatenate(E)
    G = coo_matrix((E[:, 2], (E[:, 0].astype(int), E[:, 1].astype(int))), shape=(len(sr),) * 2)
    BASE = np.array([293.0, float(SOCK_TOP)])
    i0 = np.argmin(np.hypot(sc - BASE[0], sr - (BASE[1] - 25))); i1 = np.argmin(np.hypot(sc - T1[0], sr - T1[1]))
    _, pred = dijkstra(G, indices=i0, return_predecessors=True)
    chain = [i1]
    while chain[-1] != i0 and pred[chain[-1]] >= 0:
        chain.append(pred[chain[-1]])
    curve = np.c_[sc[chain[::-1]], sr[chain[::-1]]].astype(float)
    curve = nd.uniform_filter1d(curve, 31, axis=0, mode="nearest")
    curve = np.r_[[BASE], curve, [list(T1)]]
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(curve, axis=0).T))]
    pick = np.interp(np.linspace(0, seg[-1], 16), seg, np.arange(len(curve)))
    c16 = np.c_[np.interp(pick, np.arange(len(curve)), curve[:, 0]), np.interp(pick, np.arange(len(curve)), curve[:, 1])]
    # half the crescent's width a fifth of the way along
    q = c16[3]
    hw = float(L.bilinear(dA + dB, np.array([q[0]]), np.array([q[1]]))[0]) / 2
    return c16, seg[-1], hw


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = kit.Pic(ART, angle=0.0, center=(300, 700), pad=0, name=NAME, save=False, mask_fn=mask_fn)
    # the cut-out and the one view the model is matched to (his file is never changed)
    save_cutout(NAME, P.img0[:, :LEFT], P.m0[:, :LEFT])
    Image.fromarray((P.img0[:, :LEFT] * P.m0[:, :LEFT, None]).astype(np.uint8)).save(os.path.join(SCR, "sheet-picture.png"))
    print(f"  left view: rows {P.top}..{P.bottom}")
    parts, I = build(P, t0)
    if STAGE == "build":
        print("  parts:", [(p.name, p.ntri) for p in parts], f"{time.time() - t0:.0f}s"); return
    length_px = float(P.bottom - P.top)
    scale = LENGTH_M / length_px
    px_mm = scale * 1000
    WRAP_MID = (WRAP_ROWS[0] + WRAP_ROWS[1]) / 2
    origin = np.array([float(I["cen_fn"](WRAP_MID)), -WRAP_MID, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale)]
    c16, clen, hwb = blade_curve(I["geo"], I["A"], I["B"], I["dA"], I["dB"])
    base_b = np.array([c16[0, 0], -c16[0, 1], 0.0]); tip_b = np.array([T1[0], -T1[1], 0.0])
    cm = lambda px: round(float(px) * px_mm / 10, 1)
    gw = 2 * I["hw_fn"](WRAP_MID + 160)
    extra = dict(pic_view=dict(roll=0.0), blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_curve_m=[w(np.array([c, -r, 0.0])) for c, r in c16],
                 blade_curve_length_m=round(float(clen * scale), 4),
                 blade_half_width_base_m=round(float(hwb * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 catalog_id="X13", owner=None, kind="sickle staff", group_label="Polearms",
                 glow_note="the tiny white stars inside the crystal crescent glow faintly",
                 origin=("The grip point: the middle of the cloth wrap, on the haft's centre line (the padded grip). The "
                         "crescent is up (+Y); its sharp inner curve faces +X; his painted side faces +Z."),
                 size_note=(f"90 cm from the top of the crescent to the point of the butt knob (proposal). Crescent "
                            f"{cm(np.ptp(np.nonzero(I['geo'].any(0))[0]))} cm "
                            f"across, up to {cm(2 * I['fm']['z'].max())} cm thick; hoop bar {cm(2 * BAR_A)} cm; red orb "
                            f"{cm(2 * ORB_R)} cm; faceted haft {cm(gw)} cm wide and as deep."))
    weights = {"crescent": 1.7, "orb": 1.8, "cup": 1.2, "bar": 0.9, "clamp1": 1.3, "clamp2": 1.3, "clamp3": 1.3,
               "haft": 0.8, "wrap": 1.4, "core": 0.8, "shield_front": 1.8, "shield_back": 1.2, "band": 1.2,
               "butt": 1.3}
    for p in parts:
        if p.name.startswith("rv_"):
            weights[p.name] = 1.6
    info = finish(parts, P, scale, origin, weights, extra, t0, pre=I['fix_src'])
    print(f"  1 px = {px_mm:.3f} mm; haft at the grip {cm(gw)} cm; {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
