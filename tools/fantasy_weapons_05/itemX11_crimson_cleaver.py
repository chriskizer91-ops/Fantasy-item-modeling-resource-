"""X11 The Crimson Cleaver: sculpt, paint, bake (the first faceted weapon).

How his picture was read. His picture (1024 x 1536) shows the sword twice on a flat warm-grey background, both upright
with the point at the top: on the left straight-on, on the right the same sword turned (about 40 degrees, not 30: the
blade there is 113 px wide where the left one is 150, and the guard 243 px where the left one is 308). The model is
matched to the LEFT view: its outline and its paint. The right view is used for depth only. All numbers below are
pixels of his picture (the left view needs no turning: the grip stands straight at column 278). From the point (row 29)
to the end of the pommel (row 1488) the sword is 1,459 px; at 100 cm, 1 px is 0.69 mm.

  blade    a broad single-edged cleaver of crimson crystal-metal, cut into long slanting flat planes ("facets"). His
           facet lines (thin light lines where two planes meet) were traced from the picture: 12 lines, found with a
           line detector and checked by eye, making 13 crimson planes. Each plane is built as a real flat face with a
           crisp edge where it meets the next; how each plane tilts was worked out from his own tones (a plane he
           painted lighter faces the light, which in his painting comes from the right), within a believable
           thickness: the blade is thickest along the middle (up to about 1.1 cm through), thinner at the back (about
           8 mm through at the guard, thinner toward the point), and comes down to the gold edge.
           The cutting edge is the right side: a gold band 14 px (1 cm) wide runs all the way up it, built as the
           edge bevel, from 2.5 mm thick at its inner line to a sharp edge. At the top it sweeps back into a gold point;
           the point's back edge is gold too, a thin false edge. The back (left side) is thick and flat, with the
           shoulder bulging out 40 % of the way down (row 403), then curving in and flaring out again into the guard.
           The gold design near the base (a large eight-pointed star, smaller stars, dots, and thin arcs fanning up
           like a fountain) is his paint, raised 0.25 mm. The fine brush texture inside each plane is raised a little
           from his light and dark, with each plane's own average taken out first, so no plane is bent.
  guard    a bronze-gold cross-bar 31 cm wide, built from flat planes: a long bar with a flat front face and a
           chamfered underside (his lighter upper band and darker lower band), sagging a little toward the middle.
           Its left end is a block with a strap wrapped round it; its right end splits into three flat fins like
           feathers (the bar's own end, notched, and two thinner fins above it). In the middle a six-sided boss stands
           proud of the bar, with a raised bevelled rim and a raised four-pointed star (the "small diamond shape") on
           its face. The turned view shows the guard about 2 cm deep front to back; the bar is built 2.0 cm deep, the
           boss 2.8 cm, the fins 7 mm. A gold collar under the boss (two rings) leads into the grip.
  grip     crimson leather wound in a spiral with a gold band in the groove, slightly barrel-shaped, 300 px (20.6 cm)
           long and 56 px (3.8 cm) wide as painted. The turned view shows it almost as wide as the straight view (54
           against 56 px), so it is nearly round: built 0.9 times as deep as it is wide (3.8 x 3.5 cm). The hidden
           back is painted by following the spiral round (not mirrored), so the winding carries on all the way round.
  pommel   a gold collar (flaring), then an eight-sided block with one face to the front, 0.9 times as deep as it
           is wide, with a chamfered top and a faceted lower end that comes to a blunt point. A crimson strap runs down
           its front face; a crimson belt with gold edges goes round it, standing out 3 mm, with a gold buckle frame on
           its left; gold corner plates with studs. The C-shaped gold buckle on the front is a raised piece of its own.
  back     not shown in his picture. The blade's back copies its front straight through (so the back of the blade is
           the mirror image of the front, planes and all). The star design and the guard's boss are on both sides (a
           star and a boss are the same either way round). The C buckle is on the front only: the back of the belt is
           plain strap, painted from the plain stretch of belt beside the buckle.
Nothing glows and nothing hangs.
Size (proposal): 100 cm from the point to the end of the pommel.
Origin (proposal): the grip point 0,0,0 is the middle of the spiral-bound grip, on its centre line (row 1197), where
the middle of the hand sits. The point is up (+Y); the cutting edge faces +X; his painted side faces +Z (no turning).
Nodes: "blade" (the crimson blade with its gold edge and point), "hilt" (guard, collars, grip, pommel).
"""
import os, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import cKDTree, Delaunay
import kit, lib17 as L
from cutout import save_cutout

NAME, TITLE = "x11-the-crimson-cleaver", "The Crimson Cleaver"
SCR = "/home/claude/work/fw05/x11-the-crimson-cleaver"
DRAFT = os.environ.get("DRAFT") == "1"          # quick, coarse sculpt while shaping
LENGTH_M = 1.00                                 # proposal: point to the end of the pommel
BG = np.array([188.0, 175.0, 174.0])            # his warm-grey background
VIEW_COLS = 520                                 # the left view lies left of this column

TIP = np.array([409.0, 29.0])
BUTT = 1488.0
GC = 278.0                                      # the grip's centre line (column)
BOT = 994                                       # the blade's hidden foot, inside the guard
GRIP = (1046.0, 1348.0)                         # the spiral-bound leather
GRIP_ROW = (GRIP[0] + GRIP[1]) / 2
QZ = 0.9                                        # grip, collars, pommel: depth / width

# ---------------------------------------------------------------- the blade's planes, as he painted them
# his facet lines, as straight edges between the points where they meet (picture col, row). Each painted line was
# traced (a line detector, checked by eye) and the meeting points placed so the straight edges follow his lines as
# closely as they can: a flat plane can only have straight edges, and several of his lines bow a little (up to 6 px).
FV = dict(A=(382, 96), B=(282, 167), C=(307, 193), D=(273, 218), L1=(204, 270), G=(361, 211), E=(278, 317),
          F=(219, 348), S=(162, 404), H=(347, 357), Q=(321, 396), V1=(225, 620), Sp1=(199, 752), J=(280, 566),
          K=(340, 539), Mm=(280, 630), V2=(226, 770), Sp2=(193, 880), Pp=(280, 702), R1=(346, 840), Vb=(280, 1001))
FACET_EDGES = ["A-C", "B-D", "C-D", "C-E", "E-V1", "V1-Sp1", "G-E", "E-F", "F-S", "D-F", "D-L1", "H-Q", "Q-V1",
               "Q-J", "J-Mm", "Mm-Pp", "Pp-Vb", "K-Mm", "Mm-V2", "V2-Sp2", "J-V2", "Pp-R1"]
FACET_LINES = [[FV[a] for a in e.split("-")] for e in FACET_EDGES]
CAP_LINE = [(384, 92), (318, 140), (300, 150)]          # the gold point's lower edge (crimson below it)
RIDGE = [(382, 96), (400, 52), (409, 29)]               # the point's middle line, the band's inner line run on
BAND_W = 14.0                                           # the gold edge band's width (px)
# the guard's top edge in the picture: the blade shows above it
GUARD_TOP = np.array([(100, 966), (125, 965), (153, 960), (160, 963), (256.7, 986.7), (275, 968), (293, 987),
                      (330, 963), (418, 925), (470, 900)])
# thicknesses (half, px): edge, the gold band's inner line, the back (by row)
E0, HB = 0.32, 1.8
HS_ROWS, HS_VALS = [96, 150, 260, 400, 700, 960], [1.2, 2.6, 4.0, 5.2, 5.6, 6.0]
LIGHT = np.array([0.85, 0.5])                   # his light, in the picture (right, up)
WPLANE = float(os.environ.get("WPLANE", "25"))  # how strictly each plane is kept flat
GREG = float(os.environ.get("GREG", "0.08"))    # how strongly tilts are kept small
WH = float(os.environ.get("WH", "0.04"))        # how strongly the thickness follows the plan below
BULGE = float(os.environ.get("BULGE", "2.5"))   # the middle stands this much (half, px) above a straight taper
TONE_K = float(os.environ.get("TONE_K", "5"))   # how strongly a plane's tone sets its tilt


def mask_fn(img):
    """The left view, cut from his flat grey background by colour distance, cleaned and with pin-holes filled."""
    d = np.abs(img.astype(np.float32) - BG).sum(-1)
    m = nd.binary_opening(d > 24, iterations=1)
    m[:, VIEW_COLS:] = False
    m = nd.binary_fill_holes(m)
    return kit.largest(m)


# ---------------------------------------------------------------- small geometry helpers

def seg_intersections(S):
    """S (n,2,2) segments -> list of (i, j, ti, tj) where segment i meets segment j."""
    p = S[:, 0]; r = S[:, 1] - S[:, 0]
    out = []
    for i in range(len(S)):
        q = p; s = r
        rxs = r[i, 0] * s[:, 1] - r[i, 1] * s[:, 0]
        qp = q - p[i]
        ok = np.abs(rxs) > 1e-9
        t = np.where(ok, (qp[:, 0] * s[:, 1] - qp[:, 1] * s[:, 0]) / np.where(ok, rxs, 1), -1)
        u = np.where(ok, (qp[:, 0] * r[i, 1] - qp[:, 1] * r[i, 0]) / np.where(ok, rxs, 1), -1)
        hit = ok & (t >= -1e-6) & (t <= 1 + 1e-6) & (u >= -1e-6) & (u <= 1 + 1e-6)
        hit[:i + 1] = False
        for j in np.nonzero(hit)[0]:
            out.append((i, int(j), float(t[j]), float(u[j])))
    return out


def extend(P, k=5.0):
    P = np.asarray(P, float)
    d0 = P[0] - P[1]; d0 /= np.linalg.norm(d0); d1 = P[-1] - P[-2]; d1 /= np.linalg.norm(d1)
    return np.r_[[P[0] + k * d0], P, [P[-1] + k * d1]]


def resample(P, step, closed=False):
    P = np.asarray(P, float)
    if closed:
        P = np.r_[P, P[:1]]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    n = max(2, int(np.ceil(s[-1] / step)) + 1)
    t = np.linspace(0, s[-1], n)
    Q = np.c_[np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])]
    return Q[:-1] if closed else Q


def arrangement(polys, snap=1.0):
    """Polylines (list of (pts, closed, kind)) -> points and constraint edges, split wherever two lines cross, with
    points closer than `snap` merged. kind is kept per edge."""
    segs, kinds = [], []
    for pts, closed, kind in polys:
        P = np.asarray(pts, float)
        if closed:
            P = np.r_[P, P[:1]]
        for a, b in zip(P[:-1], P[1:]):
            if np.linalg.norm(b - a) > 1e-6:
                segs.append((a, b)); kinds.append(kind)
    S = np.array(segs)
    cuts = [[0.0, 1.0] for _ in S]
    for i, j, ti, tj in seg_intersections(S):
        cuts[i].append(ti); cuts[j].append(tj)
    pts, edges, ek = [], [], []
    for k, (a, b) in enumerate(S):
        ts = np.unique(np.clip(cuts[k], 0, 1))
        base = len(pts)
        for t in ts:
            pts.append(a + t * (b - a))
        for m in range(len(ts) - 1):
            edges.append((base + m, base + m + 1)); ek.append(kinds[k])
    pts = np.array(pts)
    # merge close points
    tree = cKDTree(pts)
    par = np.arange(len(pts))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for i, j in tree.query_pairs(snap):
        a, b = find(i), find(j)
        if a != b:
            par[max(a, b)] = min(a, b)
    root = np.array([find(i) for i in range(len(pts))])
    uniq, inv = np.unique(root, return_inverse=True)
    P2 = np.zeros((len(uniq), 2)); cnt = np.zeros(len(uniq))
    np.add.at(P2, inv, pts); np.add.at(cnt, inv, 1); P2 /= cnt[:, None]
    E = {}
    for (i, j), kd in zip(edges, ek):
        a, b = inv[i], inv[j]
        if a != b:
            E[(min(a, b), max(a, b))] = kd
    return P2, E


def conforming_delaunay(P, E, max_iter=30):
    """Delaunay triangles of P in which every constraint edge appears: missing ones are split at their middle until
    they do. E: {(i,j): kind}. Returns points, triangles, constraint edges (split)."""
    P = [tuple(p) for p in P]
    E = dict(E)
    for _ in range(max_iter):
        T = Delaunay(np.array(P)).simplices
        have = set()
        for a, b, c in T:
            for u, v in ((a, b), (b, c), (c, a)):
                have.add((min(u, v), max(u, v)))
        missing = [e for e in E if e not in have]
        if not missing:
            break
        for (i, j) in missing:
            kd = E.pop((i, j))
            m = len(P); P.append(tuple((np.array(P[i]) + np.array(P[j])) / 2))
            E[(min(i, m), max(i, m))] = kd; E[(min(j, m), max(j, m))] = kd
    return np.array(P), T, E


def facet_ids(T, E):
    """Triangles joined across edges that are not constraint edges -> one id per flat face."""
    import scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components
    owner = {}
    rows, cols = [], []
    for t, (a, b, c) in enumerate(T):
        for u, v in ((a, b), (b, c), (c, a)):
            k = (min(u, v), max(u, v))
            if k in E:
                continue
            if k in owner:
                rows.append(owner[k]); cols.append(t)
            else:
                owner[k] = t
    A = sp.coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(T), len(T)))
    return connected_components(A, directed=False)[1]


def boundary_loop(T):
    """The outer boundary of a triangle set as one ordered loop of point ids (counter-clockwise as stored)."""
    cnt = {}
    for a, b, c in T:
        for u, v in ((a, b), (b, c), (c, a)):
            k = (min(u, v), max(u, v)); cnt[k] = cnt.get(k, 0) + 1
    nxt = {}
    for a, b, c in T:
        for u, v in ((a, b), (b, c), (c, a)):
            if cnt[(min(u, v), max(u, v))] == 1:
                nxt[int(u)] = int(v)
    loops, left = [], set(nxt)
    while left:
        start = min(left); loop = [start]; left.discard(start)
        while len(loop) <= len(nxt):
            n_ = nxt[loop[-1]]
            if n_ == start:
                break
            loop.append(n_); left.discard(n_)
        loops.append(np.array(loop))
    if len(loops) > 1:
        print(f"  warning: the outline has {len(loops)} loops: {[len(l) for l in loops]}")
    return max(loops, key=len)


def split_normals(V, F, groups=None, angle=25.0):
    """Give each flat face its own corner points where it meets another face at a crease (sharper than `angle`
    degrees, or a change of `groups` id), so the game model's lighting keeps the crease sharp instead of rounding
    it. Points are shared only between faces joined smoothly."""
    import scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components
    V = np.asarray(V, float); F = np.asarray(F, np.int64)
    fn = L.normalize(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]))
    nf = len(F)
    corner = np.arange(nf * 3).reshape(nf, 3)
    # edges -> faces
    E = np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]
    fid = np.r_[np.arange(nf), np.arange(nf), np.arange(nf)]
    ci = np.r_[corner[:, 0], corner[:, 1], corner[:, 2]]; cj = np.r_[corner[:, 1], corner[:, 2], corner[:, 0]]
    key = np.sort(E, 1)
    order = np.lexsort((key[:, 1], key[:, 0])); ks = key[order]
    same = np.all(ks[1:] == ks[:-1], axis=1)
    a_, b_ = order[:-1][same], order[1:][same]
    fa, fb = fid[a_], fid[b_]
    smooth = np.einsum("ij,ij->i", fn[fa], fn[fb]) > np.cos(np.radians(angle))
    if groups is not None:
        smooth &= groups[fa] == groups[fb]
    a_, b_ = a_[smooth], b_[smooth]
    # join corners sharing a point across a smooth edge
    rr, cc = [], []
    for x, y in ((a_, b_),):
        # corners of edge x: (ci[x], cj[x]) -> points E[x,0], E[x,1]; match by point id
        px0, px1 = E[x, 0], E[x, 1]; py0, py1 = E[y, 0], E[y, 1]
        c_x0, c_x1, c_y0, c_y1 = ci[x], cj[x], ci[y], cj[y]
        m00 = px0 == py0
        rr += [c_x0[m00], c_x1[m00]]; cc += [c_y0[m00], c_y1[m00]]
        m01 = ~m00
        rr += [c_x0[m01], c_x1[m01]]; cc += [c_y1[m01], c_y0[m01]]
    rr = np.concatenate(rr); cc = np.concatenate(cc)
    A = sp.coo_matrix((np.ones(len(rr)), (rr, cc)), shape=(nf * 3, nf * 3))
    _, comp = connected_components(A, directed=False)
    # a new point per (old point, component)
    pid = F.ravel()
    key2 = pid.astype(np.int64) * (nf * 3 + 1) + comp
    uk, inv = np.unique(key2, return_inverse=True)
    V2 = V[uk // (nf * 3 + 1)]
    return V2, inv.reshape(nf, 3)


def subdivide(V, F, edge):
    import trimesh
    V2, F2 = trimesh.remesh.subdivide_to_size(np.asarray(V, float), np.asarray(F, np.int64), max_edge=edge, max_iter=12)
    return np.asarray(V2, float), np.asarray(F2, np.int64)


def orient_out(V, F, centre_fn):
    """Flip faces so each points away from centre_fn(face centres)."""
    cen = V[F].mean(1)
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    flip = np.einsum("ij,ij->i", fn, cen - centre_fn(cen)) < 0
    F = F.copy(); F[flip] = F[flip][:, [0, 2, 1]]
    return F


def tri_poly(poly):
    """Triangulate a simple polygon (n,2) -> triangles (indices into poly)."""
    import manifold3d as m3
    t = m3.triangulate([np.ascontiguousarray(poly, np.float64)])
    return np.asarray(t, np.int64).reshape(-1, 3)


def inset(poly, d, maxk=2.5):
    """Each corner of a polygon (counter-clockwise, y up) moved inward by d along its bisector (clamped)."""
    P = np.asarray(poly, float); n = len(P)
    prv = np.roll(P, 1, 0); nxt = np.roll(P, -1, 0)
    e1 = L.normalize(P - prv); e2 = L.normalize(nxt - P)
    n1 = np.c_[-e1[:, 1], e1[:, 0]]; n2 = np.c_[-e2[:, 1], e2[:, 0]]       # inward normals for CCW
    b = L.normalize(n1 + n2)
    cosh = np.einsum("ij,ij->i", b, n1)
    k = np.clip(1.0 / np.maximum(cosh, 1e-3), 1, maxk)
    return P + b * (d * k)[:, None]


def signed_area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)


def prism(poly_xy, rings, z0=0.0):
    """A flat-faced solid from an outline (x, y in build units, any winding): rings = [(inset, z), ...] from the front
    face to the back face. The front and back faces are the first and last rings' polygons (flat); between rings the
    sides are flat strips (chamfers and walls)."""
    P = np.asarray(poly_xy, float)
    if signed_area(P) < 0:
        P = P[::-1]
    n = len(P)
    RV = [np.c_[inset(P, d) if d else P, np.full(n, z0 + z)] for d, z in rings]
    V = np.concatenate(RV)
    F = []
    j = np.arange(n); k = (j + 1) % n
    for r in range(len(rings) - 1):
        a, b = r * n + j, r * n + k; c, d = (r + 1) * n + j, (r + 1) * n + k
        F += [np.c_[a, b, c], np.c_[b, d, c]]
    tf = tri_poly(RV[0][:, :2]); F.append(tf)
    tb = tri_poly(RV[-1][:, :2]) + (len(rings) - 1) * n; F.append(tb[:, [0, 2, 1]])
    F = np.concatenate(F)
    c = V.mean(0)
    # outward: test against the prism's middle line (works for these flat, nearly convex pieces)
    cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    front = np.abs(fn[:, 2]) > 0.7 * np.linalg.norm(fn, axis=1)
    ref = np.where(front[:, None], np.c_[cen[:, :2], np.full(len(cen), c[2])], np.c_[np.tile(c[:2], (len(cen), 1)), cen[:, 2]])
    flip = np.einsum("ij,ij->i", fn, cen - ref) < 0
    F[flip] = F[flip][:, [0, 2, 1]]
    return V, F


def ring_poly(cx, r, sides, q, phase=0.5, y=0.0):
    """A horizontal polygon ring round the grip's line: face (phase 0.5) or corner (0) toward the front (+Z);
    r = distance to the middle of a face across the width; depth q times the width."""
    th = (np.arange(sides) + phase) * 2 * np.pi / sides
    rv = r / np.cos(np.pi / sides)
    return np.c_[cx + rv * np.sin(th), np.full(sides, y), q * rv * np.cos(th)]


def loft(rings, cap0=True, cap1=True):
    """Rings of points (same count, in order round) joined into a closed surface; flat ends closed by a centre point."""
    n = len(rings[0]); V = np.concatenate(rings)
    F = []
    j = np.arange(n); k = (j + 1) % n
    for r in range(len(rings) - 1):
        a, b = r * n + j, r * n + k; c, d = (r + 1) * n + j, (r + 1) * n + k
        F += [np.c_[a, b, c], np.c_[b, d, c]]
    extra = []
    if cap0:
        c0 = len(V) + len(extra); extra.append(rings[0].mean(0)); F.append(np.c_[np.full(n, c0), k, j])
    if cap1:
        c1 = len(V) + len(extra); extra.append(rings[-1].mean(0)); F.append(np.c_[np.full(n, c1), (len(rings) - 1) * n + j, (len(rings) - 1) * n + k])
    if extra:
        V = np.r_[V, np.array(extra)]
    return V, np.concatenate(F)


# ---------------------------------------------------------------- the blade

def blade_outline(M):
    """The blade's outline in his picture (above the guard), run on behind the guard to row BOT, as a polygon
    (col, row) smoothed by a fraction of a pixel and thinned where it runs straight; the point kept sharp."""
    from skimage import measure
    H, W = M.shape; rows, cols = np.mgrid[0:H, 0:W]
    gt = np.interp(cols, GUARD_TOP[:, 0], GUARD_TOP[:, 1])
    vis = kit.largest(nd.binary_opening(M & (rows < gt) & (rows <= 958), iterations=2))
    rr = np.arange(int(TIP[1]), 959)
    lf = np.array([np.nonzero(vis[r])[0].min() if vis[r].any() else np.nan for r in rr], float)
    rt = np.array([np.nonzero(vis[r])[0].max() if vis[r].any() else np.nan for r in rr], float)
    ext = np.arange(959, BOT + 1)
    geo = vis.copy()
    l0, r0 = np.nanmean(lf[-6:-2]), np.nanmean(rt[-6:-2])
    for r in ext:
        geo[r, int(np.ceil(l0 - 0.3 * (r - 956))):int(r0 - 0.5 * (r - 956)) + 1] = True
    geo = nd.binary_closing(geo, iterations=1)
    geo = kit.largest(nd.binary_fill_holes(geo))
    c = max(measure.find_contours(np.pad(geo, 2).astype(np.float32), 0.5), key=len) - 2      # (row, col)
    c = c[:, ::-1]
    c = resample(c, 0.5, closed=True)
    k = np.argmin(np.hypot(c[:, 0] - TIP[0], c[:, 1] - TIP[1]))
    cs = np.c_[nd.gaussian_filter1d(c[:, 0], 2.0, mode="wrap"), nd.gaussian_filter1d(c[:, 1], 2.0, mode="wrap")]
    cs[k] = TIP                                                       # the point stays sharp
    w = np.exp(-0.5 * (np.minimum(np.abs(np.arange(len(c)) - k), len(c) - np.abs(np.arange(len(c)) - k)) / 4.0) ** 2)
    cs = cs * (1 - w[:, None]) + c * w[:, None]; cs[k] = TIP
    cs = np.roll(cs, -k, 0)
    poly = measure.approximate_polygon(np.r_[cs, cs[:1]], 0.45)[:-1]
    # never let a straight run go longer than 18 px (the outline carries the paint along its wall)
    poly = resample_max(poly, 18.0)
    return poly, vis, geo, (rr, nd.uniform_filter1d(np.nan_to_num(rt, nan=r0), 5))


def in_poly(Q, poly):
    """Points Q (n,2) inside polygon poly (m,2) (ray casting)."""
    Q = np.atleast_2d(np.asarray(Q, float)); x, y = Q[:, 0][:, None], Q[:, 1][:, None]
    a = np.asarray(poly, float); b = np.roll(a, -1, 0)
    ax, ay, bx, by = a[:, 0][None], a[:, 1][None], b[:, 0][None], b[:, 1][None]
    cross = ((ay > y) != (by > y)) & (x < (bx - ax) * (y - ay) / np.where(by == ay, 1e-12, by - ay) + ax)
    return cross.sum(1) % 2 == 1


def dist_poly(Q, poly):
    """Distance from points Q to the outline of polygon poly."""
    Q = np.atleast_2d(np.asarray(Q, float))
    a = np.asarray(poly, float); b = np.roll(a, -1, 0); ab = b - a
    t = np.clip(np.einsum("qmk,mk->qm", Q[:, None] - a[None], ab) / np.maximum((ab ** 2).sum(1), 1e-12)[None], 0, 1)
    c = a[None] + t[..., None] * ab[None]
    return np.linalg.norm(Q[:, None] - c, axis=-1).min(1)


def resample_max(P, mx):
    out = []
    n = len(P)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        m = int(np.ceil(np.linalg.norm(b - a) / mx))
        for t in np.arange(m) / m:
            out.append(a + t * (b - a))
    return np.array(out)


def blade_mesh(P, log=print):
    """The faceted blade: points along his facet lines, the gold band's inner line and the outline, joined into flat
    triangles whose edges lie on his lines; heights from a least-squares fit (each plane flat, tilted by its tone,
    within the thickness). Returns a dict with the game mesh pieces and the facet map."""
    import scipy.sparse as sp
    from scipy.sparse.linalg import lsqr
    M = P.M; H, W = M.shape; rows, cols = np.mgrid[0:H, 0:W]
    poly, vis, geo, (rr, rt) = blade_outline(M)
    outer = lambda r: np.interp(r, np.r_[rr, BOT], np.r_[rt, rt[-1] - 0.5 * (BOT - 958)])
    # the gold band's inner line, from the point's base (A) down to the foot
    br = np.r_[96.0, np.arange(100, BOT + 6, 6.0)]
    band_line = np.c_[outer(br) - BAND_W, br]
    band_line[0] = RIDGE[0]
    band_line = np.c_[nd.uniform_filter1d(band_line[:, 0], 3, mode="nearest"), band_line[:, 1]]
    band_line[0] = RIDGE[0]
    from skimage import measure
    band_line = measure.approximate_polygon(band_line, 0.4)
    band_line = np.r_[band_line[:-1], [band_line[-1] + [0, 8.0]]]            # run out past the foot
    polys = [(poly, True, "out"), (band_line, False, "band"), (extend(CAP_LINE, 6), False, "cap"),
             (np.asarray(RIDGE, float), False, "ridge")]
    polys += [(extend(Lp, 10.0), False, "line") for Lp in FACET_LINES]
    pts, E = arrangement(polys, snap=1.0)
    ek = list(E.keys()); mids = np.array([(pts[i] + pts[j]) / 2 for i, j in ek])
    keep = in_poly(mids, poly)
    E = {e: E[e] for e, kp in zip(ek, keep) if E[e] == "out" or kp}
    for _ in range(3):           # prune the short stubs left where an extended line ran past what it ends on
        deg = {}
        for (i, j) in E:
            deg[i] = deg.get(i, 0) + 1; deg[j] = deg.get(j, 0) + 1
        E = {e: k for e, k in E.items() if k == "out" or not ((deg[e[0]] == 1 or deg[e[1]] == 1)
                                                               and np.linalg.norm(pts[e[0]] - pts[e[1]]) < 11.0)}
    used = np.unique(np.array(list(E.keys())))
    remap = -np.ones(len(pts), np.int64); remap[used] = np.arange(len(used))
    pts = pts[used]; E = {(remap[i], remap[j]): k for (i, j), k in E.items()}
    pts, T, E = conforming_delaunay(pts, E)
    cen = pts[T].mean(1)
    T = T[in_poly(cen, poly)]
    # orient counter-clockwise in (x, y up) = (col, -row)
    xy = np.c_[pts[:, 0], -pts[:, 1]]
    e1, e2 = xy[T[:, 1]] - xy[T[:, 0]], xy[T[:, 2]] - xy[T[:, 0]]
    ar = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]
    T[ar < 0] = T[ar < 0][:, [0, 2, 1]]
    T = T[np.abs(ar) > 1e-3]                    # three points in a row along a straight stretch of outline
    fid = facet_ids(T, E)
    nfac = fid.max() + 1
    # the gold band and the point: right of the band's inner line, or above the point's lower edge
    def band_at(c, r):
        xin = np.interp(r, band_line[:, 1], band_line[:, 0])
        capr = np.interp(c, [CAP_LINE[2][0] - 40, CAP_LINE[2][0], CAP_LINE[1][0], CAP_LINE[0][0], 500],
                         [CAP_LINE[2][1] + 20, CAP_LINE[2][1], CAP_LINE[1][1], CAP_LINE[0][1], 40])
        return ((c > xin) & (r >= 96)) | (r < 96) | ((r < capr) & (c > 290))
    tc = pts[T].mean(1)
    fband = np.zeros(nfac, bool)
    for f in range(nfac):
        s = fid == f
        fband[f] = band_at(tc[s, 0], tc[s, 1]).mean() > 0.5
    # facet map in picture pixels (for tones and relief)
    im = Image.new("I", (W, H), -1); d = ImageDraw.Draw(im)
    for t, (a, b, c) in enumerate(T):
        d.polygon([tuple(pts[a]), tuple(pts[b]), tuple(pts[c])], fill=int(fid[t]))
    fmap = np.asarray(im, np.int64)
    lum = P.R.astype(np.float32) @ np.array([0.3, 0.55, 0.15]) / 255
    flum = np.array([lum[(fmap == f) & vis].mean() if ((fmap == f) & vis).sum() > 30 else np.nan for f in range(nfac)])
    crim = ~fband
    lmean = np.nanmean(flum[crim])
    # ---- heights: unknowns z (one per point) then (gx, gy) per facet
    npt = len(pts)
    onk = {}
    for (i, j), k in E.items():
        for v in (i, j):
            onk.setdefault(v, set()).add(k)
    X, Y = pts[:, 0], -pts[:, 1]
    rws, cls, vals, rhs = [], [], [], []
    def eq(idx, coef, b, w):
        r = len(rhs)
        for i, c in zip(idx, coef):
            rws.append(r); cls.append(i); vals.append(c * w)
        rhs.append(b * w)
    hs = lambda r: np.interp(r, HS_ROWS, HS_VALS)
    gi = lambda f: npt + 2 * f
    for t, (a, b, c) in enumerate(T):
        f = fid[t]
        if fband[f]:
            continue
        for u in (b, c):
            dx, dy = X[u] - X[a], Y[u] - Y[a]; ln = max(np.hypot(dx, dy), 1.0)
            eq([u, a, gi(f), gi(f) + 1], [1, -1, -dx, -dy], 0.0, WPLANE / ln)
    ld = LIGHT / np.linalg.norm(LIGHT)
    for f in range(nfac):
        if fband[f] or np.isnan(flum[f]):
            continue
        area = (fmap == f).sum()
        eq([gi(f), gi(f) + 1], [-ld[0], -ld[1]], TONE_K * (flum[f] - lmean), 2.0 * np.sqrt(area / 5000.0))
        eq([gi(f)], [1.0], 0.0, GREG); eq([gi(f) + 1], [1.0], 0.0, GREG)
    # thickness: distance to the band and to the back
    spine_px = ~geo | band_at(cols, rows)
    d_band = nd.distance_transform_edt(~band_at(cols, rows) & geo | ~geo)
    back = ~geo & (cols < np.interp(rows, band_line[:, 1], band_line[:, 0]) - 10)
    d_back = nd.distance_transform_edt(~back)
    for v in range(npt):
        c_, r_ = pts[v]; ks = onk.get(v, set())
        ri, ci = int(np.clip(round(r_), 0, H - 1)), int(np.clip(round(c_), 0, W - 1))
        isband = band_at(np.array([c_]), np.array([r_]))[0]
        if "out" in ks:
            if isband or r_ < 150 and c_ > 300:
                eq([v], [1.0], E0, 10.0)
            else:
                eq([v], [1.0], hs(r_), 1.0)
        elif "ridge" in ks:
            eq([v], [1.0], E0 + (HB - E0) * np.clip((r_ - TIP[1]) / (96 - TIP[1]), 0, 1), 4.0)
        elif "band" in ks:
            eq([v], [1.0], HB, 0.8)
        elif "cap" in ks:
            eq([v], [1.0], HB, 0.3)
        else:
            db, dk = d_band[ri, ci], d_back[ri, ci]
            t_ = dk / max(db + dk, 1.0)
            t_ = db / max(db + dk, 1.0)
            ht = HB + (hs(r_) - HB) * t_ + BULGE * 4 * t_ * (1 - t_)
            eq([v], [1.0], ht, WH)
    A = sp.csr_matrix((vals, (rws, cls)), shape=(len(rhs), npt + 2 * nfac))
    sol = lsqr(A, np.array(rhs), atol=1e-10, btol=1e-10, iter_lim=20000)[0]
    Z = np.clip(sol[:npt], E0, 10.0)
    G = sol[npt:].reshape(-1, 2)
    tilt = np.degrees(np.arctan(np.hypot(G[:, 0], G[:, 1])))
    log(f"  blade: {npt} points, {len(T)} triangles a side, {nfac} flat faces ({int(crim.sum())} crimson); "
        f"half thickness {Z.min():.2f} to {Z.max():.2f} px; crimson planes tilt {tilt[crim].min():.1f} to {tilt[crim].max():.1f} deg")
    # ---- the game mesh: front, back, and the wall round the outline
    loop = boundary_loop(T)
    if signed_area(xy[loop]) < 0:
        loop = loop[::-1]
    Vf = np.c_[X, Y, Z]; Vb = np.c_[X, Y, -Z]
    Ff = T; Fb = T[:, [0, 2, 1]] + npt
    j = np.arange(len(loop)); k = (j + 1) % len(loop)
    a, b = loop[j], loop[k]
    Fw = np.r_[np.c_[a, b + npt, b], np.c_[a, a + npt, b + npt]]
    V = np.r_[Vf, Vb]
    # wall faces point outward (away from the inside of a counter-clockwise loop)
    e = V[b] - V[a]; outn = np.c_[e[:, 1], -e[:, 0]]
    fw = np.cross(V[Fw[:, 1]] - V[Fw[:, 0]], V[Fw[:, 2]] - V[Fw[:, 0]])[:, :2]
    nw = len(j)
    for s_ in (slice(0, nw), slice(nw, 2 * nw)):
        bad = np.einsum("ij,ij->i", fw[s_], outn) < 0
        Fs = Fw[s_]; Fs[bad] = Fs[bad][:, [0, 2, 1]]; Fw[s_] = Fs
    F = np.r_[Ff, Fb, Fw]
    side = np.r_[np.zeros(len(Ff), int), np.ones(len(Fb), int), np.full(len(Fw), 2)]
    grp = np.r_[fid, fid + nfac, np.full(len(Fw), 2 * nfac)]
    return dict(V=V, F=F, side=side, grp=grp, fmap=fmap, fid=fid, fband=fband, pts=pts, T=T, E=E, Z=Z, vis=vis,
                geo=geo, poly=poly, band_line=band_line, band_at=band_at, nfront=len(Ff), tilt=tilt, flum=flum)
