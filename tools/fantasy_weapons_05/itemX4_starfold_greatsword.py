"""X4 The Starfold Greatsword: sculpt, paint, bake. The first faceted ("folded paper") weapon in this repo.

How his picture was read. His picture shows the sword lying with its point to the right, leaning down about 9 degrees,
seen flat-on. It is not quite straight in the painting: the blade leans 8.9 degrees and the hilt (pommel, grip, guard)
7.0 degrees, so the sword is straightened at the guard: the blade is read in a copy of his picture turned so the blade
lies level, the hilt in a copy turned so the hilt lies level, and each part is painted from its own copy. Laid out
like that the sword is 1,777 px from the end of the pommel to the point; at 150 cm (proposal), 1 px is 0.84 mm.
Every number below is a pixel of those level copies (the sword's centre line is row 500).
  blade      very broad and nearly parallel, 29 to 30 cm wide, 89 cm from the guard to the point. Its outline is read
             off the picture: a raised pyramid shoulder at each corner by the guard, straight edges, then near the end
             the outline steps out (a small wing on each side) and runs into a blunt angular point.
             A border of crimson bevels runs all round it, built as real flat faces: one row of big triangles between
             the edge and a "lip" line, and a narrow row of steeper ones from the lip up to the gold frame, placed
             where his painted facet lines are (the big triangles meet the edge every 19 to 21 cm). Every other
             triangle is tipped a little up or down, so neighbouring faces catch the light differently, as painted.
             The two-edged blade is sharp at the edge and 2.2 cm thick at the top of the border.
  frame      a thin gold strip, 7.6 mm wide, standing proud round the panel, with a ridge along its middle.
  panel      the sunken middle panel, 3 mm below the top of the border (1.6 cm thick there), flat, painted with his
             galaxy (deep purple, orange-gold spiral arms, tiny stars). It glows a little, as painted.
  gold on    his gold faceted stars (one large eight-pointed star, the four-pointed star by the guard, the star in the
  the panel  chevron near the point) and the gold branches that run from the guard onto the panel are cut from the
             gold of his picture and raised as faceted ridges (each a low roof: its faces slope from a ridge down to its
             outline), the large star 1.2 cm high. The tiny sparkle stars are paint only.
  guard      a tall cross of crimson faceted spikes, 69 cm from tip to tip, cut from his outline as one faceted piece:
             every face slopes from the outline up to a ridge along the middle of each arm and spike, so the arms
             are real pyramids and the arrowhead ends real points. Up to 6.3 cm thick at the centre.
  gold on    the gold straps, edges and the small gold spikes that fan out round the centre are cut from his
  the guard  picture's gold and raised as faceted ridges on top of the crimson.
  gems       the large amethyst in the centre (12.5 cm across, eight-sided girdle, six-sided table) is a cut stone:
             its table 1.7 cm above its girdle and about 1 cm proud of the guard (the sword is 7.1 cm thick there);
             it glows a little, as painted. The two small purple diamonds
             on the arms are low cut stones. The pommel's square-cut gem likewise.
  grip       crimson, as wide as painted (6.6 to 6.8 cm with its studs: thick for a hand), and 0.75 as deep as it is
             wide (4.6 cm deep, 5.8 cm over the studs). Six-sided: a flat front face and two slanting faces each side, as the three rows
             of studs he painted show; every face is covered in small four-sided pyramid studs (6 mm high), with a
             little tooth at each stud along the sides, as his serrated outline shows.
  pommel     a faceted gold cage round a square-cut purple gem, with gold pyramid points at its corners, cut from his
             outline like the guard (6.1 cm thick), the gem standing proud of it.
  back       there is no second view: the back is the front copied through the sword (a mirror image), so from behind
             the galaxy, stars and gold read as a mirror of the front.
  depth      not shown in his picture: every depth above is a proposal.
The viewpoint: treated as straight-on (the picture looks only a little from above).
What glows: the galaxy panel and the centre amethyst (a modest glow map; his colours still show).
Size (proposal): 150 cm from the point to the end of the pommel.
Origin: the grip point is 0,0,0: on the centre line in the middle of the studded grip, where the hands hold it. The
point is up (+Y); the flats face +Z/-Z; his painted side faces +Z (a two-edged sword: no single cutting edge to place).
Nodes: "blade" (blade, frame, panel, the stars and the gold branches on the panel), "hilt" (guard, its gold and gems,
grip, pommel).

How the faceted look is made (new in this batch):
- The game model is built first, face by face, on the facet layout, and the million-triangle sculpt is that same model
  divided very finely, so the sculpt's flat faces are the game model's flat faces.
- Every flat face keeps its own direction: the game model's corners are split along every fold (lib17 would give each
  corner one rounded-off direction), so each face is lit flat and every fold is a crisp edge.
- The sculpt's folds have a very small bevel (0.7 mm), so a fold catches a thin line of light, baked into the normal map.
- The fine surface (the crackle in the crimson, the brushing on the gold) is raised from the picture's own light and
  dark with each face's average taken out first, so a face painted lighter stays flat (it is a face turned to the light,
  not a bump).
- The back is a mirror of the front, so front and back share one texture (twice the detail for the same file size).
- Colour is taken from his picture at every texture dot (the sculpt's paint, before the relief is raised).
"""
import os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import Delaunay, cKDTree
from skimage import measure
from skimage.morphology import skeletonize
import kit, lib17 as L
from cutout import load, save_cutout

NAME, TITLE = "x4-the-starfold-greatsword", "The Starfold Greatsword"
ART = NAME + ".jpg"
SCR = "/home/claude/work/fw05/" + NAME
DRAFT = os.environ.get("DRAFT", "0") == "1"
SCULPT_TARGET = 360_000 if DRAFT else 2_800_000        # sculpt triangles, front and back together
LENGTH_M = 1.50                                        # proposal: point to the end of the pommel
CW, CH = 1900, 1000                                    # the level copies of his picture
S0 = np.array([700.0, 500.0])                          # where the guard's centre lands in them
# each frame: the point of his picture that lands on S0, and the lean of that part in his picture
FRAMES = {"blade": (np.array([640.0, 472.5]), np.arctan(0.157)),
          "hilt": (np.array([640.0, 479.0]), np.arctan(0.123))}
PX_MM = None                                           # set in main: mm per px

# depths (half thickness, px; 1 px = 0.84 mm): proposals
H_RIDGE = 13.0        # top of the blade's bevel border (blade 2.2 cm thick there)
H_LIP = 11.0          # the lip line, where the steep row of faces starts
H_PANEL = 9.5         # the sunken galaxy panel (1.6 cm thick)
TIP_RAISE = 1.6       # every other bevel corner tipped up/down by this much (px)
FRAME_W = 9.0         # the gold frame strip's width (px)
FRAME_RIDGE = 2.6     # how far its ridge stands above the border's top
BEVEL_W = 0.8         # the fold bevel of the sculpt (px)


# =====================================================================================================  picture
def straight(img, frame, order=3):
    """His picture (or a mask) resampled so that part of the sword lies level, its centre line on row S0[1]."""
    A, th = FRAMES[frame]
    c, s = np.cos(th), np.sin(th)
    rr, cc = np.mgrid[0:CH, 0:CW].astype(np.float32)
    dx, dy = cc - S0[0], rr - S0[1]
    px, py = A[0] + c * dx - s * dy, A[1] + s * dx + c * dy
    if img.ndim == 2:
        return nd.map_coordinates(img.astype(np.float32), [py, px], order=order, mode="constant", cval=0)
    return np.stack([nd.map_coordinates(img[..., k].astype(np.float32), [py, px], order=order, mode="constant",
                                        cval=8.5) for k in range(img.shape[2])], -1)


def to_picture(c, r, frame):
    """Level-copy pixel -> his picture's pixel."""
    A, th = FRAMES[frame]
    dx, dy = np.asarray(c) - S0[0], np.asarray(r) - S0[1]
    return A[0] + np.cos(th) * dx - np.sin(th) * dy, A[1] + np.sin(th) * dx + np.cos(th) * dy


def sword_mask(img):
    """The background is a dark grey with a faint glow round the sword (not black), so the cut-out takes what has
    colour (the crimson, gold and purple are all strongly coloured, even in shadow) or is clearly brighter."""
    im = img.astype(np.float32)
    ch = nd.gaussian_filter(im.max(-1) - im.min(-1), 1.0)
    v = nd.gaussian_filter(im.mean(-1), 1.0)
    bg = np.median(im[:80, :80].mean(-1))
    m = (ch > 12) | (v > bg + 25)
    m = nd.binary_opening(m, iterations=2)
    lab, n = nd.label(m)
    m = lab == (1 + np.argmax(nd.sum(m, lab, range(1, n + 1))))
    m = nd.binary_fill_holes(nd.binary_closing(m, iterations=2))
    return nd.gaussian_filter(m.astype(np.float32), 1.0) > 0.5


def hsv(img):
    a = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("HSV")).astype(np.float32)
    return a[..., 0] * 360 / 255, a[..., 1] / 255, a[..., 2] / 255


def clean(m, open_=1, close=1, min_px=30, hole=40, smooth=0.8):
    if close:
        m = nd.binary_closing(m, iterations=close)
    if open_:
        m = nd.binary_opening(m, iterations=open_)
    lab, n = nd.label(m)
    if n:
        sz = nd.sum(m, lab, range(1, n + 1)); keep = np.r_[False, sz >= min_px]; m = keep[lab]
    holes = nd.binary_fill_holes(m) & ~m
    hl, hn = nd.label(holes)
    if hn:
        hs = nd.sum(holes, hl, range(1, hn + 1)); m = m | np.r_[False, hs < hole][hl]
    if smooth:
        m = nd.gaussian_filter(m.astype(np.float32), smooth) > 0.5
    return m


# =====================================================================================================  layers
class Layer:
    """One faceted piece: a sheet of flat triangles over part of the picture (its front, z >= 0), copied as a mirror
    for the back. P: points (col, row) in the level copy; Z: height toward the viewer (px); T: triangles.
    closed: its outline is at z = 0, so front and back meet there (a solid piece); otherwise it sits on the piece
    below it (gold on crimson, a gem in its setting) and its outline lies just under that piece's surface."""
    def __init__(self, name, P, Z, T, frame, node, region, closed=True, relief=0.35, glow=None, weight=1.0, D=None,
                 keep=None):
        self.name, self.P, self.Z, self.T = name, np.asarray(P, float), np.asarray(Z, float), np.asarray(T, np.int64)
        self.frame, self.node, self.region, self.closed = frame, node, region, closed
        self.relief, self.glow, self.weight = relief, glow, weight
        self.D, self.keep = D, keep
        V = self.V3()
        fn = np.cross(V[self.T[:, 1]] - V[self.T[:, 0]], V[self.T[:, 2]] - V[self.T[:, 0]])
        flip = fn[:, 2] < 0
        self.T[flip] = self.T[flip][:, [0, 2, 1]]
        area = 0.5 * np.linalg.norm(fn, axis=1)
        self.T = self.T[area > 1e-6]

    def V3(self):
        return np.c_[self.P[:, 0], -self.P[:, 1], self.Z]

    def z_at(self, Q):
        """Height of this piece's front at picture points Q (0 outside it)."""
        Q = np.asarray(Q, float)
        if self.D is None:
            self.D = Delaunay(self.P); self.keep = None
        D = self.D
        s = D.find_simplex(Q)
        z = np.zeros(len(Q))
        ok = s >= 0
        if self.keep is not None:
            ok &= self.keep[np.maximum(s, 0)]
        if not ok.any():
            return z
        Tm = D.transform[s[ok]]
        b = np.einsum("ijk,ik->ij", Tm[:, :2], Q[ok] - Tm[:, 2])
        w = np.c_[b, 1 - b.sum(1)]
        z[ok] = np.einsum("ij,ij->i", w, self.Z[D.simplices[s[ok]]])
        return z


def delaunay_in(P, inside_fn, tol=-0.8):
    """Triangles of the points P that lie inside the piece (centre and edge middles inside)."""
    D = Delaunay(P)
    T = D.simplices
    ok = inside_fn(P[T].mean(1)) > 0
    for a, b in ((0, 1), (1, 2), (2, 0)):
        ok &= inside_fn((P[T[:, a]] + P[T[:, b]]) / 2) > tol
    return T[ok], D, ok


def below_fn(layers):
    def f(Q):
        z = np.zeros(len(Q))
        for l in layers:
            z = np.maximum(z, l.z_at(Q))
        return z
    return f


def outline_points(m, tol=1.2, step=14.0, min_len=10):
    """Points round a piece's outline: its corners kept (outline simplified by tol px), long sides divided."""
    out = []
    for c in measure.find_contours(np.pad(m, 1).astype(np.float32), 0.5):
        if len(c) < min_len:
            continue
        a = measure.approximate_polygon(c, tol)
        for p, q in zip(a[:-1], a[1:]):
            n = max(1, int(np.ceil(np.linalg.norm(q - p) / step)))
            for t in np.arange(n) / n:
                out.append(p + (q - p) * t)
    O = np.array(out)[:, ::-1] - 1.0
    return O


def ridge_points(m, rmin=4.0, rmax=18.0, k=1.1, dmin=1.6):
    """Points along the middle of a piece (its skeleton), widest places first, spaced by the local width."""
    dt = nd.distance_transform_edt(m)
    sk = skeletonize(m)
    sr, sc = np.nonzero(sk)
    d = dt[sr, sc]
    keep = d >= dmin
    sr, sc, d = sr[keep], sc[keep], d[keep]
    order = np.argsort(-d)
    blocked = np.zeros(m.shape, bool)
    H, W = m.shape
    acc = []
    for i in order:
        r, c = sr[i], sc[i]
        if blocked[r, c]:
            continue
        acc.append((c, r, d[i]))
        rad = int(np.clip(k * d[i], rmin, rmax))
        r0, r1, c0, c1 = max(r - rad, 0), min(r + rad + 1, H), max(c - rad, 0), min(c + rad + 1, W)
        yy, xx = np.mgrid[r0:r1, c0:c1]
        blocked[r0:r1, c0:c1] |= (yy - r) ** 2 + (xx - c) ** 2 <= rad * rad
    A = np.array(acc, float).reshape(-1, 3)
    return A[:, :2], A[:, 2]


def roof(name, m, frame, node, below, slope, cap, region=None, closed=None, tol=1.2, step=14.0, rmin=4.0, rmax=18.0,
         sink=0.4, lift=0.0, relief=0.35, glow=None, weight=1.0, dmin=1.6, mode="add"):
    """A faceted piece cut from an outline: every face slopes from the outline up to a ridge along the middle
    (height slope x half-width there, at most cap), on top of whatever lies below it."""
    m = clean(m, open_=0, close=0, min_px=12, hole=0, smooth=0.6)
    O = outline_points(m, tol, step)
    S, d = ridge_points(m, rmin, rmax, dmin=dmin)
    tree = cKDTree(O)
    far = tree.query(S)[0] > 1.5
    S, d = S[far], d[far]
    P = np.r_[O, S]
    sdf = L.sdf_of_mask(m, smooth=0.5)
    T, D, keep = delaunay_in(P, lambda Q: L.bilinear(sdf, Q[:, 0], Q[:, 1]))
    b = below(P)
    own = np.minimum(slope * d, cap)
    if mode == "max":       # a solid piece the part below runs into: at least 3 px over it, else its own height
        inner = np.maximum(b[len(O):] + 3.0, own) + lift
    else:                   # a piece laid on top of the part below
        inner = np.maximum(b[len(O):] - sink, 0.0) + lift + own
    Z = np.r_[np.maximum(b[:len(O)] - sink, 0.0), inner]
    if closed is None:
        closed = not (b[:len(O)] > 0.5).any()
    return Layer(name, P, Z, T, frame, node, m if region is None else region, closed=closed, relief=relief,
                 glow=glow, weight=weight, D=D, keep=keep)


# =====================================================================================================  the blade
def poly_sdf(shape, pts):
    m = kit.poly(shape, pts)
    return m, L.sdf_of_mask(m, smooth=0)


def blade_layer(shape):
    """The blade's crimson border and sunken panel, laid out by hand on his painted facets."""
    OUT = [(700, 425), (775, 358), (810, 272), (920, 321), (1130, 325), (1320, 329), (1501, 332), (1572, 300),
           (1640, 339), (1745, 415), (1850, 491), (1765, 572), (1682, 651), (1613, 703), (1535, 668), (1320, 669),
           (1130, 673), (940, 680), (831, 744), (785, 665), (700, 585)]
    m, sdf = poly_sdf(shape, OUT)
    pts, zs = [], []
    def add(p, z):
        pts.append(p); zs.append(z)
    for p in OUT:
        add(p, 0.0)
    # extra points along the long straight edges so no face spans more than one painted facet
    TOPE = np.array([(920, 321), (1130, 325), (1320, 329), (1501, 332)], float)
    BOTE = np.array([(940, 680), (1130, 673), (1320, 669), (1535, 668)], float)
    for x in (1025, 1230, 1420):
        add((x, np.interp(x, TOPE[:, 0], TOPE[:, 1]) + 0.3), 0.0)
        add((x, np.interp(x, BOTE[:, 0], BOTE[:, 1]) - 0.3), 0.0)
    # the lip line (where the steep row starts) and the gold frame's outer edge (top of the border)
    TOP_LIP, BOT_LIP, TOP_IN, BOT_IN = 381.0, 619.0, 391.0, 607.0
    k = 0
    for x in (1025, 1230, 1420):              # lip corners between the big triangles, tipped alternately
        add((x, TOP_LIP), H_LIP + (TIP_RAISE if k % 2 else -TIP_RAISE)); k += 1
    for x in (1035, 1230, 1420):
        add((x, BOT_LIP), H_LIP + (-TIP_RAISE if k % 2 else TIP_RAISE)); k += 1
    for x in (1130, 1320):
        add((x, TOP_LIP + 2), H_LIP + 0.3)
        add((x, BOT_LIP - 2), H_LIP + 0.3)
    FRAME = [(755, 404), (897, 377), (990, 391), (1130, 391), (1320, 391), (1560, 391), (1605, 380), (1787, 491),
             (1632, 612), (1590, 607), (1320, 607), (1130, 607), (1005, 605), (910, 632), (755, 598)]
    for p in FRAME:
        add(p, H_RIDGE)
    for x in (1025, 1230, 1420):
        add((x, TOP_IN), H_RIDGE); add((x, BOT_IN), H_RIDGE)
    # the raised pyramids at the two corners by the guard, the wings near the point, the point's faces
    add((866, 344), H_RIDGE * 1.18); add((872, 660), H_RIDGE * 1.18)
    add((1572, 352), H_RIDGE * 0.85); add((1612, 652), H_RIDGE * 0.85)
    add((1690, 405), H_RIDGE * 0.55); add((1700, 585), H_RIDGE * 0.55)
    add((1790, 450), H_RIDGE * 0.35); add((1790, 533), H_RIDGE * 0.35)
    add((760, 380), H_RIDGE * 0.7); add((760, 630), H_RIDGE * 0.7)
    # the panel: the frame strip's inner edge, then a loose grid, all level
    PANEL = inset(FRAME, FRAME_W)
    for p in PANEL:
        add(p, H_PANEL)
    pm = kit.poly(shape, PANEL)
    pm_in = nd.binary_erosion(pm, iterations=12)
    yy, xx = np.mgrid[400:600:55, 760:1800:70]
    for x, y in zip(xx.ravel() + (yy.ravel() // 55 % 2) * 35, yy.ravel()):
        if pm_in[int(y), int(x)]:
            add((x, y), H_PANEL)
    P = np.array(pts, float); Z = np.array(zs, float)
    T, D, keep = delaunay_in(P, lambda Q: L.bilinear(sdf, Q[:, 0], Q[:, 1]))
    lay = Layer("blade", P, Z, T, "blade", "blade", m, closed=True, relief=0.35, weight=0.85, D=D, keep=keep)
    lay.panel = pm
    return lay, FRAME, PANEL, m


def inset(poly, d):
    """The polygon moved d px inward (each side moved in, corners at the crossings)."""
    P = np.asarray(poly, float); n = len(P)
    # orientation: positive area in (col, row) means clockwise on screen
    area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1])
    sgn = 1.0 if area > 0 else -1.0
    lines = []
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        t = (b - a) / np.linalg.norm(b - a)
        nrm = sgn * np.array([-t[1], t[0]])
        lines.append((a + nrm * d, t))
    out = []
    for i in range(n):
        (p1, t1), (p2, t2) = lines[i - 1], lines[i]
        A = np.c_[t1, -t2]
        if abs(np.linalg.det(A)) < 1e-6:
            out.append(p2); continue
        s = np.linalg.solve(A, p2 - p1)
        out.append(p1 + t1 * s[0])
    return out


def frame_layer(FRAME, PANEL, blade, shape):
    """The thin gold strip round the panel, with a ridge along its middle."""
    F = np.asarray(FRAME, float); Pn = np.asarray(PANEL, float); Mid = (F + Pn) / 2
    pts = np.r_[F, Pn, Mid]
    # divide the long sides so the strip follows the border's faces
    extra = []
    for A_, B_ in ((F, None), (Pn, None), (Mid, None)):
        for i in range(len(A_)):
            a, b = A_[i], A_[(i + 1) % len(A_)]
            n = int(np.linalg.norm(b - a) // 60)
            for t in np.arange(1, n + 1) / (n + 1):
                extra.append(a + (b - a) * t)
    pts = np.r_[pts, np.array(extra)] if extra else pts
    ring = kit.poly(shape, FRAME) & ~kit.poly(shape, inset(FRAME, FRAME_W + 0.5))
    ring_d = nd.binary_dilation(ring, iterations=1)
    sdf = L.sdf_of_mask(ring_d, smooth=0)
    T, D, keep = delaunay_in(pts, lambda Q: L.bilinear(sdf, Q[:, 0], Q[:, 1]), tol=-1.5)
    b = blade.z_at(pts)
    # distance from the strip's middle line decides the height: ridge in the middle, edges just under the blade
    mid_d = np.min(np.stack([dist_to_poly(pts, Mid)]), 0)
    Z = b - 0.4 + np.clip(1 - mid_d / (FRAME_W / 2), 0, 1) * (FRAME_RIDGE + (H_RIDGE - H_PANEL) * 0.5)
    Z = np.where(mid_d < 0.5, np.maximum(Z, H_RIDGE + FRAME_RIDGE), Z)
    return Layer("frame", pts, Z, T, "blade", "blade", ring_d, closed=False, relief=0.25, weight=1.1, D=D, keep=keep)


def dist_to_poly(Q, poly):
    Q = np.asarray(Q, float); P = np.asarray(poly, float); best = np.full(len(Q), 1e9)
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        ab = b - a; t = np.clip(((Q - a) @ ab) / (ab @ ab), 0, 1)
        best = np.minimum(best, np.linalg.norm(Q - (a + t[:, None] * ab), axis=1))
    return best


# =====================================================================================================  the hilt
def grip_layer(Ph, shape, u0=215.0, u1=535.0, cell=26.7):
    """The studded grip: a six-sided bar (flat front, two slanting faces each side), every face covered in small
    four-sided pyramid studs, with a tooth at each stud along the sides (his outline is serrated)."""
    R = Ph["grip_R"]
    n = int(round((u1 - u0) / cell)); us = np.linspace(u0, u1, n + 1)
    pts, zs, tris = [], [], []
    def P_(u, v, z):
        pts.append((u, 500.0 + v)); zs.append(z); return len(pts) - 1
    STUD = 7.0; TOOTH = 3.0
    for i in range(n):
        ua, ub = us[i], us[i + 1]; um = (ua + ub) / 2
        Ra, Rb, Rm = R(ua), R(ub), R(um)
        # section corners: side (v=-R, z=0), slant top (v=-R/2, z=D), front, slant bottom, side
        def sec(u, Rr):
            D = 0.75 * Rr
            return [(-Rr, 0.0), (-Rr / 2, D), (Rr / 2, D), (Rr, 0.0)]
        A = sec(ua, Ra); B = sec(ub, Rb)
        for s in range(3):
            (va0, za0), (va1, za1) = A[s], A[s + 1]
            (vb0, zb0), (vb1, zb1) = B[s], B[s + 1]
            q = [P_(ua, va0, za0), P_(ub, vb0, zb0), P_(ub, vb1, zb1), P_(ua, va1, za1)]
            # apex: the middle of the face, raised along its direction
            vm = (va0 + va1 + vb0 + vb1) / 4; zm = (za0 + za1 + zb0 + zb1) / 4
            dv, dz = (va1 - va0), (za1 - za0); ln = np.hypot(dv, dz)
            nv, nz = -dz / ln, dv / ln
            if nz < 0:
                nv, nz = -nv, -nz
            ap = P_(um, vm + nv * STUD * 0.6, zm + nz * STUD)
            ring = q
            if s == 0:      # tooth on the top side
                t = P_(um, -Rm - TOOTH, 0.0); ring = [q[0], t, q[1], q[2], q[3]]
            if s == 2:
                t = P_(um, Rm + TOOTH, 0.0); ring = [q[0], q[1], q[2], t, q[3]]
            for a, b in zip(ring, ring[1:] + ring[:1]):
                tris.append((a, b, ap))
    P = np.array(pts); Z = np.array(zs)
    # weld the repeated corners
    key = np.round(np.c_[P, Z], 3)
    _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
    T = inv.ravel()[np.array(tris)]
    P, Z = P[first], Z[first]
    lay = Layer("grip", P, Z, T, "hilt", "hilt", Ph["grip_region"], closed=True, relief=0.3, weight=1.0)
    lay.D = None
    return lay


def gem_layer(name, girdle, table, below, rise_g, rise_t, frame, region, glow=None, weight=1.6, mid=None):
    """A cut stone: its girdle just above the setting, a flat table on top, crown faces between."""
    G = np.asarray(girdle, float); Tb = np.asarray(table, float)
    c = Tb.mean(0)
    pts = np.r_[G, Tb, [c]]
    if mid is not None:          # star facets: points halfway, a little lower than the table
        pts = np.r_[pts, np.asarray(mid, float)]
    b = below(pts)
    base = np.mean(below(G))
    Z = np.r_[np.full(len(G), base + rise_g), np.full(len(Tb) + 1, base + rise_t)]
    if mid is not None:
        Z = np.r_[Z, np.full(len(mid), base + 0.5 * (rise_g + rise_t) + 0.15 * (rise_t - rise_g))]
    D = Delaunay(pts)
    keep = np.ones(len(D.simplices), bool)
    return Layer(name, pts, Z, D.simplices, frame, "hilt", region, closed=False, relief=0.15, glow=glow,
                 weight=weight, D=D, keep=keep)


# =====================================================================================================  sculpt
def facet_groups(lay, tol_deg=3.0):
    """Neighbouring triangles that lie in one plane form one face (union-find)."""
    V = lay.V3(); T = lay.T
    fn = L.normalize(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]))
    E = np.r_[T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]
    tid = np.tile(np.arange(len(T)), 3)
    Es = np.sort(E, 1)
    order = np.lexsort((Es[:, 1], Es[:, 0]))
    Es, tid_s = Es[order], tid[order]
    same = (Es[1:] == Es[:-1]).all(1)
    pa, pb = tid_s[:-1][same], tid_s[1:][same]
    par = np.arange(len(T))
    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]; i = par[i]
        return i
    cosl = np.cos(np.radians(tol_deg))
    for a, b in zip(pa, pb):
        if fn[a] @ fn[b] > cosl:
            ra, rb = find(a), find(b)
            if ra != rb:
                par[rb] = ra
    g = np.array([find(i) for i in range(len(T))])
    _, g = np.unique(g, return_inverse=True)
    # neighbour normal across each edge (for the fold bevel): None where the same face or no neighbour
    nb = np.full((len(T), 3, 3), np.nan)
    edge_of = {}
    for k_, (i, j) in enumerate([(1, 2), (2, 0), (0, 1)]):       # edge opposite corner k
        for t in range(len(T)):
            key = (min(T[t, i], T[t, j]), max(T[t, i], T[t, j]))
            edge_of.setdefault(key, []).append((t, k_))
    for key, lst in edge_of.items():
        if len(lst) == 2:
            (t1, k1), (t2, k2) = lst
            if g[t1] != g[t2]:
                nb[t1, k1] = fn[t2]; nb[t2, k2] = fn[t1]
        elif len(lst) == 1:
            t1, k1 = lst[0]
            a, b = key
            if abs(lay.Z[a]) < 1e-6 and abs(lay.Z[b]) < 1e-6:     # outline edge: the back face meets it
                nb[t1, k1] = fn[t1] * np.array([1, 1, -1.0])
    return g, fn, nb


def templates(n):
    I, J = [], []
    for i in range(n + 1):
        for j in range(n + 1 - i):
            I.append(i); J.append(j)
    I, J = np.array(I), np.array(J)
    idx = lambda i, j: i * (n + 1) - i * (i - 1) // 2 + j
    F = []
    for i in range(n):
        for j in range(n - i):
            F.append((idx(i, j), idx(i + 1, j), idx(i, j + 1)))
            if i + j < n - 1:
                F.append((idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)))
    return I, J, np.array(F, np.int64)


class Sculpt:
    """Every game triangle divided into n x n small ones (its own grid), painted, raised and given directions."""
    def __init__(self, layers, e):
        self.layers = layers
        self.recs = []
        for li, lay in enumerate(layers):
            V = lay.V3()
            T = lay.T
            el = np.max(np.stack([np.linalg.norm(V[T[:, a]] - V[T[:, b]], axis=1) for a, b in ((0, 1), (1, 2), (2, 0))]), 0)
            ns = np.maximum(1, np.ceil(el / e)).astype(int)
            self.recs.append(ns)
        self.ntri_front = int(sum((ns ** 2).sum() for ns in self.recs))

    @staticmethod
    def choose_e(layers, target_front):
        lo, hi = 0.2, 40.0
        for _ in range(30):
            mid = (lo * hi) ** 0.5
            if Sculpt(layers, mid).ntri_front > target_front:
                lo = mid
            else:
                hi = mid
        return hi

    def build(self, pics, dets):
        """Positions, paint source, relief and directions of every sculpt point (front half)."""
        self.grid = []          # per layer: dict n -> (tri ids, vertex offset base, I, J)
        Vs, Ns, offs = [], [], 0
        self.off = []           # per layer: per triangle offset into the sculpt arrays and its n
        allF = []
        for li, lay in enumerate(self.layers):
            ns = self.recs[li]
            V = lay.V3(); T = lay.T
            g, fn, nb = facet_groups(lay)
            lay.groups, lay.fn, lay.nb = g, fn, nb
            off = np.zeros(len(T), np.int64)
            pos = np.zeros((0, 3)); bary = np.zeros((0, 3)); owner = np.zeros(0, np.int64)
            chunks = []
            base = 0
            for n in np.unique(ns):
                I, J, F = templates(int(n))
                ts = np.nonzero(ns == n)[0]
                nv = len(I)
                w = np.c_[1 - (I + J) / n, I / n, J / n]
                P = np.einsum("vk,tkd->tvd", w, V[T[ts]])           # (t, v, 3)
                chunks.append((ts, nv, w, P, F))
            # lay out in triangle order
            cur = base
            for ts, nv, w, P, F in chunks:
                off[ts] = cur + np.arange(len(ts)) * nv
                cur += len(ts) * nv
            nvert = cur - base
            Vl = np.zeros((nvert, 3)); Wl = np.zeros((nvert, 3)); Tl = np.zeros(nvert, np.int64)
            Fl = []
            for ts, nv, w, P, F in chunks:
                o = off[ts][:, None] + np.arange(nv)[None, :]
                Vl[o.ravel()] = P.reshape(-1, 3)
                Wl[o.ravel()] = np.tile(w, (len(ts), 1))
                Tl[o.ravel()] = np.repeat(ts, nv)
                Fl.append(((off[ts])[:, None, None] + F[None]).reshape(-1, 3))
            lay.sV0, lay.sW, lay.sT, lay.sOff, lay.sN_ = Vl, Wl, Tl, off, ns
            lay.sF = np.concatenate(Fl)
            lay.sculpt_tris = 2 * len(lay.sF)
            # paint source (his picture's pixel) and relief: fine detail, each face's average taken out first
            src = paint_src(lay, Vl)
            lay.src = src
            dval = L.bilinear(dets[lay.frame], src[:, 0], src[:, 1])
            grp = g[Tl]
            mean = np.bincount(grp, dval, minlength=g.max() + 1) / np.maximum(np.bincount(grp, minlength=g.max() + 1), 1)
            disp = lay.relief * (dval - mean[grp])
            Vd = Vl + fn[Tl] * disp[:, None]
            N = L.vertex_normals(Vd, lay.sF)
            # the fold bevel: near a fold, turn the direction halfway toward the neighbouring face
            Vt = V[T]
            for k_, (i, j) in enumerate([(1, 2), (2, 0), (0, 1)]):
                elen = np.linalg.norm(Vt[:, i] - Vt[:, j], axis=1)
                area2 = np.linalg.norm(np.cross(Vt[:, 1] - Vt[:, 0], Vt[:, 2] - Vt[:, 0]), axis=1)
                alt = area2 / np.maximum(elen, 1e-9)
                d = Wl[:, k_] * alt[Tl]
                nbk = nb[Tl, k_]
                has = ~np.isnan(nbk[:, 0])
                wgt = 0.5 * np.clip(1 - d / BEVEL_W, 0, 1) * has
                N = N + wgt[:, None] * (np.nan_to_num(nbk) - fn[Tl])
            lay.sN = L.normalize(N)
            lay.sVd = Vd
        return self


def paint_src(lay, V):
    """Where in his (level) picture a point of this piece takes its colour: straight below it, kept inside the
    piece's own painted area (so an edge never borrows the colour of the part next to it)."""
    c, r = V[:, 0], -V[:, 1]
    if lay.region is not None:
        if not hasattr(lay, "_ri"):
            reg = nd.binary_erosion(lay.region, iterations=2)
            if reg.sum() < 20:
                reg = lay.region
            lay._ri = L.region_index(reg)
        c, r = L.clamp_region(c, r, lay._ri)
    return np.c_[c, r]


# =====================================================================================================  bake & save
def bake_and_save(layers, pics, scale, origin, ROT, extra, t0, sculpt_tris, size=1024):
    """Lay the texture out (front faces only; the back is a mirror and shares it), bake the sculpt onto it, split
    every corner along the folds so each flat face keeps its own direction, and write the GLB."""
    # front game mesh, welded per piece, scaled by interest for the layout
    GV, GF, GL, GVs = [], [], [], []
    off = 0
    for li, lay in enumerate(layers):
        V = lay.V3(); c = V.mean(0)
        GV.append(V); GVs.append(c + (V - c) * np.sqrt(lay.weight)); GF.append(lay.T + off)
        GL.append(np.full(len(lay.T), li)); off += len(V)
    GV, GF, GL, GVs = np.concatenate(GV), np.concatenate(GF), np.concatenate(GL), np.concatenate(GVs)
    tloc = np.concatenate([np.arange(len(l.T)) for l in layers])
    vmap, idx, uv = L.uv_layout(GVs, GF, size, padding=4)
    # rasterise
    W = H = size
    px = uv[:, 0] * W; py = (1 - uv[:, 1]) * H
    idimg = Image.new("I", (W, H), -1); dr = ImageDraw.Draw(idimg)
    for t, (a, b, c_) in enumerate(idx):
        dr.polygon([(px[a], py[a]), (px[b], py[b]), (px[c_], py[c_])], fill=int(t))
    tid = np.asarray(idimg, np.int64)
    cov = tid >= 0
    gi = nd.distance_transform_edt(~cov, return_distances=True, return_indices=True)
    grow = (gi[0] <= 1.5) & ~cov
    tid[grow] = tid[gi[1][0][grow], gi[1][1][grow]]
    cov = tid >= 0
    rr, cc = np.nonzero(cov); t = tid[rr, cc]; tri = idx[t]
    x = cc + 0.5; y = rr + 0.5
    ax, ay = px[tri[:, 0]], py[tri[:, 0]]; bx, by = px[tri[:, 1]], py[tri[:, 1]]; cx, cy = px[tri[:, 2]], py[tri[:, 2]]
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy); den = np.where(np.abs(den) < 1e-12, 1e-12, den)
    w0 = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den
    w1 = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den
    w0 = np.clip(w0, 0, 1); w1 = np.clip(w1, 0, 1 - w0); w2 = 1 - w0 - w1
    col = np.zeros((len(t), 3)); nrm = np.zeros((len(t), 3)); emi = np.zeros(len(t))
    lab = GL[t]
    for li, lay in enumerate(layers):
        s = lab == li
        if not s.any():
            continue
        tl = tloc[t[s]]
        Vt = lay.V3()[lay.T[tl]]
        P = w0[s, None] * Vt[:, 0] + w1[s, None] * Vt[:, 1] + w2[s, None] * Vt[:, 2]
        src = paint_src(lay, P)
        col[s] = L.bilinear(pics[lay.frame], src[:, 0], src[:, 1])
        # the sculpt's direction at that point: its own small triangle in this face's grid
        n = lay.sN_[tl]; a = w1[s] * n; b = w2[s] * n
        i0 = np.clip(np.floor(a).astype(int), 0, n - 1); j0 = np.clip(np.floor(b).astype(int), 0, n - 1)
        over = i0 + j0 > n - 1
        j0 = np.where(over, np.maximum(n - 1 - i0, 0), j0)
        fa = np.clip(a - i0, 0, 1); fb = np.clip(b - j0, 0, 1)
        up = fa + fb > 1
        idf = lambda i, j: i * (n + 1) - i * (i - 1) // 2 + j
        # vertices of the small triangle and their weights
        lo = np.stack([idf(i0, j0), idf(i0 + 1, j0), idf(i0, j0 + 1)], 1)
        hi = np.stack([idf(i0 + 1, j0 + 1), idf(i0, j0 + 1), idf(i0 + 1, j0)], 1)
        hi = np.where((i0 + j0 + 2 > n)[:, None], lo, hi)
        upv = up & (i0 + j0 + 2 <= n)
        ids = np.where(upv[:, None], hi, lo)
        ww = np.where(upv[:, None], np.c_[fa + fb - 1, 1 - fa, 1 - fb], np.c_[1 - fa - fb, fa, fb])
        ww = np.clip(ww, 0, None); ww /= ww.sum(1, keepdims=True)
        gid = lay.sOff[tl][:, None] + ids
        nrm[s] = L.normalize(np.einsum("ij,ijk->ik", ww, lay.sN[gid]))
        if lay.glow is not None:
            emi[s] = lay.glow(src)
    # tangent frames of the flat faces
    V2 = GV[vmap]
    fnorm = L.normalize(np.cross(V2[idx[:, 1]] - V2[idx[:, 0]], V2[idx[:, 2]] - V2[idx[:, 0]]))
    e1 = V2[idx[:, 1]] - V2[idx[:, 0]]; e2 = V2[idx[:, 2]] - V2[idx[:, 0]]
    d1 = uv[idx[:, 1]] - uv[idx[:, 0]]; d2 = uv[idx[:, 2]] - uv[idx[:, 0]]
    r_ = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; r_ = np.where(np.abs(r_) < 1e-14, 1e-14, r_)
    Tf = (e1 * d2[:, 1:2] - e2 * d1[:, 1:2]) / r_[:, None]
    Bf = (e2 * d1[:, 0:1] - e1 * d2[:, 0:1]) / r_[:, None]
    Nn = fnorm[t]
    Tt = L.normalize(Tf[t] - Nn * np.einsum("ij,ij->i", Tf[t], Nn)[:, None])
    Bt = L.normalize(Bf[t] - Nn * np.einsum("ij,ij->i", Bf[t], Nn)[:, None])
    tn = np.c_[np.einsum("ij,ij->i", nrm, Tt), np.einsum("ij,ij->i", nrm, Bt), np.einsum("ij,ij->i", nrm, Nn)]
    tn[:, 2] = np.maximum(tn[:, 2], 0.05); tn = L.normalize(tn)
    cimg = np.zeros((H, W, 3), np.float32); nimg = np.zeros((H, W, 3), np.float32); eimg = np.zeros((H, W), np.float32)
    nimg[...] = 0.5; nimg[..., 2] = 1.0
    cimg[rr, cc] = col; nimg[rr, cc] = tn * 0.5 + 0.5; eimg[rr, cc] = emi
    pi = nd.distance_transform_edt(~cov, return_distances=False, return_indices=True)
    cimg = cimg[pi[0], pi[1]]; nimg = nimg[pi[0], pi[1]]; eimg = eimg[pi[0], pi[1]]
    cimg = np.clip(cimg, 0, 255).astype(np.uint8); nimg = np.clip(nimg * 255, 0, 255).astype(np.uint8)
    emap = np.clip(cimg.astype(np.float32) * eimg[..., None], 0, 255).astype(np.uint8) if eimg.max() > 0 else None
    print(f"  texture coverage {cov.mean() * 100:.0f}%")
    # split corners along the folds: one corner per (texture corner, flat face)
    grp_all = np.concatenate([l.groups + 100000 * li for li, l in enumerate(layers)])
    keys = np.c_[idx.ravel(), np.repeat(grp_all, 3)]
    uk, inv = np.unique(keys, axis=0, return_inverse=True)
    inv = inv.ravel()
    Ff = inv.reshape(-1, 3)
    Vf = GV[vmap[uk[:, 0]]]; UVf = uv[uk[:, 0]]
    gf = uk[:, 1]
    # each split corner takes its face's direction
    face_n = np.zeros((len(uk), 3)); np.add.at(face_n, Ff.ravel(), np.repeat(fnorm, 3, 0))
    Nf = L.normalize(face_n)
    # the back: a mirror copy sharing the texture
    nF = len(Vf)
    Vb = Vf * np.array([1, 1, -1.0]); Nb = Nf * np.array([1, 1, -1.0])
    Fb = Ff[:, [0, 2, 1]] + nF
    # outline points that sit at z = 0 on a solid piece are shared by front and back (no doubled faces there)
    V_all = np.r_[Vf, Vb]; N_all = np.r_[Nf, Nb]; UV_all = np.r_[UVf, UVf]
    F_all = np.r_[Ff, Fb]; GL_all = np.r_[GL, GL]
    g = dict(V=V_all, N=N_all, F=F_all, uv=UV_all, color=cimg, normal=nimg, emissive=emap)
    M = np.asarray(ROT, float) * scale
    g2 = L.transform_game(g, M, -(M @ np.asarray(origin, float)))
    names = [l.name for l in layers]
    gidx = {"blade": [i for i, l in enumerate(layers) if l.node == "blade"],
            "hilt": [i for i, l in enumerate(layers) if l.node == "hilt"]}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL_all, TITLE, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL_all, v).sum()) for k, v in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="blades", file=NAME + ".glb", sculpt_triangles=int(sculpt_tris),
                triangles=int(len(F_all)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x_), 4) for x_ in bb], seconds=round(time.time() - t0))
    info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    json.dump({l.name: [int(l.sculpt_tris), int(2 * len(l.T))] for l in layers}, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    Image.fromarray(cimg).save(os.path.join(SCR, "tex_color.jpg"), quality=90)
    Image.fromarray(nimg).save(os.path.join(SCR, "tex_normal.jpg"), quality=90)
    if emap is not None:
        Image.fromarray(emap).save(os.path.join(SCR, "tex_glow.jpg"), quality=90)
    print(info)
    return info


# =====================================================================================================  main
def draw_layout(layers, pics, path):
    """Every piece's faces drawn over the level copies of his picture (a check of the facet layout)."""
    out = []
    for f in ("blade", "hilt"):
        im = Image.fromarray(np.clip(pics[f] * 0.55, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
        cols = {"blade": (255, 120, 120), "frame": (255, 230, 0), "panel_gold": (255, 200, 0), "grip": (120, 255, 120),
                "pommel": (120, 200, 255), "guard": (255, 140, 255), "hilt_gold": (255, 255, 120)}
        for l in layers:
            if l.frame != f:
                continue
            c = cols.get(l.name, (140, 255, 255))
            for a, b, c_ in l.T:
                d.line([tuple(l.P[a]), tuple(l.P[b]), tuple(l.P[c_]), tuple(l.P[a])], fill=c, width=1)
        out.append(im)
    W_ = out[0].width
    M = Image.new("RGB", (W_, 2 * CH)); M.paste(out[0], (0, 0)); M.paste(out[1], (0, CH)); M.save(path)


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    img0 = load(ART)
    m0 = sword_mask(img0)
    save_cutout(NAME, img0, m0)
    # for the proof sheet: his picture with its dark grey background painted black (the sheet finds the sword's box
    # by how far it is from black, and his background is a little lighter than that)
    Image.fromarray(np.where(nd.binary_dilation(m0, iterations=2)[..., None], img0, 0).astype(np.uint8)).save(
        os.path.join(SCR, "sheet-picture.png"))
    pics = {f: straight(img0, f) for f in FRAMES}
    masks = {f: straight(m0.astype(np.float32), f, order=1) > 0.5 for f in FRAMES}
    dets = {f: L.detail_map(np.clip(pics[f], 0, 255), masks[f], 1.0, 5.0) for f in FRAMES}
    shape = (CH, CW)
    rows, cols = np.mgrid[0:CH, 0:CW]

    # ---------------------------------------------------------------- blade, frame, gold on the panel
    blade, FRAME, PANEL, blade_m = blade_layer(shape)
    frame = frame_layer(FRAME, PANEL, blade, shape)
    hb, sb, vb = hsv(pics["blade"])
    gold_b = (hb > 15) & (hb < 50) & (sb > 0.3) & (vb > 0.22)
    STARS = [((1440, 495), 92), ((1020, 503), 75), ((1125, 567), 22), ((1666, 495), 62)]
    keep_b = (cols < 1172) | (cols > 1590)
    for (cx, cy), r in STARS:
        keep_b |= np.hypot(cols - cx, rows - cy) < r
    panel_zone = nd.binary_dilation(blade.panel, iterations=3) & (cols > 772)
    gold_b = clean(gold_b & keep_b & panel_zone & ~frame.region, open_=1, close=2, min_px=70, hole=60)
    below_b = below_fn([blade, frame])
    pgold = roof("panel_gold", gold_b, "blade", "blade", below_b, slope=0.75, cap=14.0, step=19.0, rmin=8.0, rmax=20.0, tol=2.8,
                 relief=0.3, weight=1.3)
    pm_soft = nd.gaussian_filter(nd.binary_erosion(blade.panel, iterations=2).astype(np.float32), 2.0)
    blade.glow = lambda src: 0.5 * L.bilinear(pm_soft, src[:, 0], src[:, 1])

    # ---------------------------------------------------------------- grip
    mh = masks["hilt"]
    gr = np.arange(250, 490)
    top = np.array([np.nonzero(mh[420:580, u])[0].min() + 420 for u in gr], float)
    bot = np.array([np.nonzero(mh[420:580, u])[0].max() + 420 for u in gr], float)
    fit_t = np.polyfit(gr, top, 1); fit_b = np.polyfit(gr, bot, 1)
    half = lambda u: (np.polyval(fit_b, u) - np.polyval(fit_t, u)) / 2
    cen = lambda u: (np.polyval(fit_b, u) + np.polyval(fit_t, u)) / 2
    print(f"  grip: painted width {2 * half(260):.1f} px by the pommel, {2 * half(480):.1f} px by the guard; "
          f"centre row {cen(260):.1f} .. {cen(480):.1f}")
    TOOTH = 3.0
    grip_R = lambda u: half(u) - TOOTH
    grip_region = mh & (cols >= 236) & (cols <= 505) & (rows > 420) & (rows < 580)
    grip = grip_layer(dict(grip_R=grip_R, grip_region=grip_region), shape)

    # ---------------------------------------------------------------- pommel and guard (crimson and gold under it)
    POM_END = 238
    pom_m = mh & (cols <= POM_END)
    pom = roof("pommel", pom_m, "hilt", "hilt", below_fn([grip]), slope=0.95, cap=36.0, step=12.0, rmax=16.0, sink=6.0, mode="max",
               relief=0.3, weight=1.4)
    guard_m = mh & (cols >= 478) & (cols <= 792) & ~((cols > 772) & (rows > 395) & (rows < 605))
    guard_m &= ~(blade_m & (cols > 768) & ((rows < 400) | (rows > 600)))
    guard_m = kit.largest(nd.binary_opening(guard_m, iterations=1)) | (guard_m & (cols < 700))
    guard = roof("guard", guard_m, "hilt", "hilt", below_fn([blade, grip]), slope=0.7, cap=30.0, step=13.0, rmax=18.0, sink=6.0, mode="max",
                 relief=0.35, weight=1.25)
    hh, sh, vh = hsv(pics["hilt"])
    purple = (hh > 245) & (hh < 320) & (sh > 0.25) & (vh > 0.18)
    GIRDLE = [(695, 430), (750, 452), (775, 500), (752, 550), (697, 572), (645, 547), (627, 500), (645, 457)]
    gem_m = kit.poly(shape, GIRDLE)
    gold_h = (hh > 15) & (hh < 50) & (sh > 0.3) & (vh > 0.2)
    gold_h &= (pom_m | guard_m) & ~nd.binary_dilation(gem_m, iterations=2)
    arm_gems = clean(purple & guard_m & ~nd.binary_dilation(gem_m, iterations=14), open_=1, close=1, min_px=120, hole=80)
    pom_gem = clean(purple & pom_m, open_=1, close=1, min_px=200, hole=200)
    pom_gem = kit.largest(pom_gem)
    gold_h = clean(gold_h & ~nd.binary_dilation(arm_gems | pom_gem, iterations=1), open_=1, close=1, min_px=60, hole=40)
    below_h = below_fn([blade, grip, pom, guard])
    hgold = roof("hilt_gold", gold_h, "hilt", "hilt", below_h, slope=0.6, cap=7.0, step=20.0, rmin=8.0, rmax=20.0, tol=2.9,
                 relief=0.3, weight=1.35)
    below_g = below_fn([blade, grip, pom, guard, hgold])
    cg = np.array([701.0, 500.0])
    TABLE = [cg + 34 * np.array([np.cos(a), np.sin(a)]) for a in np.radians(np.arange(6) * 60 + 30)]
    MID = [cg + 0.5 * (np.asarray(GIRDLE[i]) - cg + np.asarray(GIRDLE[(i + 1) % 8]) - cg) * 0.78 for i in range(8)]
    gem = gem_layer("gem", GIRDLE, TABLE, below_g, 1.0, 20.0, "hilt", gem_m, weight=1.8, mid=MID)
    gem_soft = nd.gaussian_filter(gem_m.astype(np.float32), 1.5)
    gem.glow = lambda src: 0.45 * L.bilinear(gem_soft, src[:, 0], src[:, 1])
    gems = roof("arm_gems", arm_gems, "hilt", "hilt", below_g, slope=0.55, cap=6.0, step=8.0, rmax=10.0,
                relief=0.15, weight=1.6, lift=1.0)
    pgem = roof("pommel_gem", pom_gem, "hilt", "hilt", below_g, slope=0.35, cap=7.0, step=10.0, rmax=12.0,
                relief=0.15, weight=1.6, lift=1.5)
    layers = [blade, frame, pgold, grip, pom, guard, hgold, gem, gems, pgem]
    for l in layers:
        print(f"  {l.name:11s} {len(l.T):5d} faces  height {l.Z.min():.1f}..{l.Z.max():.1f} px  closed={l.closed}")
    print(f"  game model: {2 * sum(len(l.T) for l in layers):,} triangles (front and back)")
    draw_layout(layers, pics, os.path.join(SCR, "layout.png"))
    if os.environ.get("LAYOUT") == "1":
        return

    # ---------------------------------------------------------------- sculpt
    e = Sculpt.choose_e(layers, SCULPT_TARGET // 2)
    sc = Sculpt(layers, e).build(pics, dets)
    sculpt_tris = 2 * sc.ntri_front
    print(f"  sculpt: {sculpt_tris:,} triangles (front {sc.ntri_front:,} and its mirror), small edge {e:.2f} px")

    # ---------------------------------------------------------------- save
    pom_left = float(np.nonzero(pom_m.any(0))[0].min())
    tip = np.array([1850.0, -491.0, 0.0])
    L_px = tip[0] - pom_left
    global PX_MM
    PX_MM = LENGTH_M * 1000 / L_px
    scale = PX_MM / 1000.0
    GRIP_U = (236.0 + 505.0) / 2
    origin = np.array([GRIP_U, -500.0, 0.0])
    ROT = np.array([[0, -1.0, 0], [1.0, 0, 0], [0, 0, 1.0]])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    base_b = np.array([790.0, -500.0, 0.0])
    cm = lambda px: round(float(px) * scale * 100, 1)
    gw = lambda u: 2 * half(u)
    extra = dict(pic_view=dict(roll=round(float(90 + np.degrees(FRAMES["blade"][1])), 3)),
                 blade_base=w(base_b), tip=w(tip),
                 blade_length_m=round(float(np.linalg.norm(tip - base_b) * scale), 4),
                 blade_half_width_base_m=round(float((680 - 321) / 2 * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 grip_length_m=round(float((505 - 236) * scale), 4),
                 glow_note="the galaxy panel and the centre amethyst",
                 catalog_id="X4", owner=None, kind="greatsword", group_label="Blades",
                 origin=("The grip point: on the centre line in the middle of the studded grip, where the hands hold "
                         "it. Point up (+Y); flats face +Z/-Z; his painted side faces +Z (two-edged: not turned)."),
                 size_note=(f"150 cm from the point to the end of the pommel (proposal). Blade {cm(1850 - 790)} cm from "
                            f"the guard, {cm(680 - 321)} cm wide, 2.2 cm thick at its border, 1.6 cm at the panel. "
                            f"Guard {cm(925 - 100)} cm tip to tip. Grip {cm(505 - 236)} cm long, {cm(gw(260))} to "
                            f"{cm(gw(480))} cm wide with its studs, 0.75 as deep."))
    bake_and_save(layers, pics, scale, origin, ROT, extra, t0, sculpt_tris)


if __name__ == "__main__":
    main()
