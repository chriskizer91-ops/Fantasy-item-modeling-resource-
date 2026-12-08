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
WPLANE = float(os.environ.get("WPLANE", "15"))  # how strictly each plane is kept flat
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
    return outward(V, F)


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
    return outward(V, np.concatenate(F))


def outward(V, F):
    """Wind a closed solid's faces consistently, all pointing outward."""
    import trimesh
    m = trimesh.Trimesh(np.asarray(V, float), np.asarray(F, np.int64), process=False)
    trimesh.repair.fix_winding(m)
    trimesh.repair.fix_inversion(m)
    return np.asarray(m.vertices, float), np.asarray(m.faces, np.int64)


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


# ---------------------------------------------------------------- the hilt: measurements from his picture
# guard bar: (column, top row, bottom row) along each half; the fold between the flat front face and the chamfered
# underside sits FOLD of the way down
BAR_L = [(152, 960.5, 1008), (164, 962.5, 1006), (176, 965.4, 1004), (188, 968.3, 1003.5), (200, 971.2, 1004),
         (212, 974.0, 1007), (224, 976.9, 1012), (236, 979.8, 1018), (248, 982.7, 1024), (262, 986.0, 1028)]
BAR_R = [(294, 986.0, 1028), (306, 984.5, 1024), (318, 983.9, 1018.5), (330, 983.2, 1013), (342, 982.6, 1007.5),
         (356, 981.9, 1004.5), (370, 981.1, 1003.5), (384, 980.4, 1004), (398, 979.6, 1007), (412, 978.9, 1010.5),
         (424, 978.3, 1011.5)]
BAR_END = [(433.5, 978.0), (425.5, 1010.5)]      # the right end's slanted cut (top, bottom)
FOLD = 0.62
BAR_Z = (9.0, 14.0, 6.0)                         # half depth: top face, front face, bottom face (px)
BLOCK = [(126, 972), (132, 965), (153, 960.5), (153, 1008.5), (137, 1012.5), (126, 1008)]
BLOCK_Z = 15.5
BAND = [(147, 961.5), (159.5, 959.5), (159.5, 1006.5), (147, 1008.5)]
BAND_Z = 17.5
FIN2 = [(316, 991), (421, 977), (430.5, 952.5), (330, 975)]
FIN1 = [(326, 985), (405.5, 959), (416.5, 930.5), (330, 979)]
FIN_Z = ((0.0, 4.5), (1.5, 4.0))                 # (centre z, half depth) for fin 2 and fin 1
BOSS = [(278, 966.5), (256.5, 985), (256.5, 1018), (278, 1035.5), (299.5, 1018), (299.5, 985)]
BOSS_Z = (24.0, 30.0, 5.5)                       # wall half depth, face z, rim width
STAR_C, STAR_R = (278.0, 1001.0), (15.0, 11.0, 3.6)   # centre; vertical, sideways and inner radius (px)
COLLAR_T = (1019.0, 1048.0)                      # the gold collar under the boss
COLLAR_P = (1346.0, 1379.0)                      # the gold collar above the pommel
COLLAR_Q = 0.82                                  # the collars' depth / width (the boss stands in front)
POMMEL_C = 279.0                                 # the pommel's centre line (column)
POMMEL = [(1376, 36.0), (1385, 46.5), (1392, 48.5), (1450, 48.0), (1462, 42.0), (1474, 28.0), (1483, 12.0), (1488, 3.0)]
BELT = (1402.5, 1447.5, 54.0)                    # rows and half width of the belt round the pommel
BUCKLE_BOX = (259, 303, 1399, 1456)              # the C buckle (cols, rows)
HELIX_P, HELIX_V = 156.0, 52.0                   # the grip's spiral: rows per turn, rows between windings (3 starts)


def bar_sweep(stations, zs, end_cut=None, close0=True, close1=True):
    """The guard bar as one flat-faced sweep: at each station (col, top, bottom) an 8-sided section with a flat top,
    a small chamfer, the flat front face, the chamfered underside and the flat bottom; the back the same."""
    zt, zf, zb = zs
    rings = []
    for k, (c, t, b) in enumerate(stations):
        f = t + FOLD * (b - t)
        sec = [(t, -zt), (t, zt), (t + 2.5, zf), (f, zf), (b, zb), (b, -zb), (f, -zf), (t + 2.5, -zf)]
        ring = np.array([[c, -r, z] for r, z in sec], float)
        if end_cut is not None and k == len(stations) - 1:
            (xt, rt_), (xb, rb_) = end_cut
            fr = (ring[:, 1] - (-t)) / ((-b) - (-t))
            ring[:, 0] = xt + (xb - xt) * np.clip(fr, 0, 1)
        rings.append(ring)
    return loft(rings, cap0=close0, cap1=close1)


def star_mesh(cx, cy, ry, rx, ri, z0, zc, back=False):
    """The four-pointed star on the boss: a low pyramid of 8 flat faces (tips and inner corners at z0, centre zc)."""
    pts = []
    for k in range(8):
        a = np.pi / 2 + k * np.pi / 4
        if k % 2 == 0:
            r = ry if k % 4 == 0 else rx
        else:
            r = ri
        pts.append((cx + r * np.cos(a), cy + r * np.sin(a), z0 + (0.4 if k % 2 else 0.0)))
    V = np.r_[np.array(pts), [[cx, cy, zc]]]
    F = np.array([[8, k, (k + 1) % 8] for k in range(8)])
    if back:
        V[:, 2] *= -1; F = F[:, [0, 2, 1]]
    F = orient_out(V, F, lambda c: np.c_[c[:, 0], c[:, 1], np.zeros(len(c))])
    return V, F


def octa_loft(prof, cx, q, sides=8, phase=0.5, close=(True, True)):
    """An n-sided turned block: rings at the profile's rows (row, half width), flat faces between them."""
    rings = [ring_poly(cx, max(a, 0.3), sides, q, phase, y=-r) for r, a in prof]
    return loft(rings, *close)


def oval_turned(rows, a_fn, cx, q, n_theta, ends=None):
    """A smooth turned part, oval in section (depth q x width): rings at `rows`, half width a_fn(row)."""
    th = np.linspace(0, 2 * np.pi, n_theta, endpoint=False)
    rings = []
    for r in rows:
        a = max(float(a_fn(r)), 0.3)
        rings.append(np.c_[cx + a * np.sin(th), np.full(n_theta, -r), q * a * np.cos(th)])
    return loft(rings)


def crease_fade(V, F, rings=3, angle=12.0):
    """1 on smooth surface, 0 on a crease between flat faces (and a few points either side): fine relief is kept off
    the edges so it never bends or blurs them."""
    import scipy.sparse as sp
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    fa = np.linalg.norm(fn, axis=1); fn = fn / np.maximum(fa, 1e-12)[:, None]
    vn = L.vertex_normals(V, F)
    dev = np.zeros(len(V))
    for k in range(3):
        np.maximum.at(dev, F[:, k], 1 - np.einsum("ij,ij->i", fn, vn[F[:, k]]))
    crease = dev > (1 - np.cos(np.radians(angle)))
    E = np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]
    A = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(len(V), len(V))).tocsr()
    A = A + A.T
    w = crease.astype(np.float32); zone = crease.copy(); out = np.ones(len(V), np.float32)
    for k in range(rings):
        zone = zone | (A @ zone.astype(np.float32) > 0)
        out[zone & (out == 1)] = k / rings
    out[crease] = 0.0
    return out


def inset_squeeze(cx, a_fn, q, inset):
    """Paint a turned part from a little inside his outline (not from its very edge)."""
    def sq(Q):
        row = -Q[:, 1]; A = np.maximum(a_fn(row), 1.0)
        k = np.clip((A - inset) / A, 0.5, 1.0)
        return np.c_[cx + k * (Q[:, 0] - cx), Q[:, 1], Q[:, 2]]
    return sq


def make_part(name, Vg, Fg, sculpt_edge, fill, region, relief, groups=None, angle=25.0, sculpt=None, **kw):
    """A part whose sculpt is its flat-faced game shape divided very finely (so its faces stay flat and its edges
    crisp, with a bevel one sculpt step wide), and whose game shape keeps separate corner points along its creases."""
    Vs, Fs = sculpt if sculpt is not None else subdivide(Vg, Fg, sculpt_edge)
    p = L.Part(name, Vs, Fs, fill=fill, region=region, relief=relief, **kw)
    g = split_normals(Vg, Fg, groups=groups, angle=angle)
    p.game = lambda g=g: g
    p.game_split = True
    return p


def blade_sculpt(B, step):
    """The blade's million-triangle sculpt: a fine grid over his outline whose height is read off the flat planes of
    the game blade (so every plane is exactly flat and every crease sits on his line, softened over one grid step),
    and its back the mirror image."""
    pts, T, Z = B["pts"], B["T"], B["Z"]
    k = 4
    c0, r0 = np.floor(pts.min(0)).astype(int) - 3
    c1, r1 = np.ceil(pts.max(0)).astype(int) + 3
    im = Image.new("I", ((c1 - c0) * k, (r1 - r0) * k), -1); d = ImageDraw.Draw(im)
    for t, (a, b, c) in enumerate(T):
        d.polygon([tuple((pts[i] - [c0, r0]) * k) for i in (a, b, c)], fill=int(t))
    tid = np.asarray(im, np.int64)
    idx = nd.distance_transform_edt(tid < 0, return_distances=False, return_indices=True)
    tid = tid[idx[0], idx[1]]
    A_, B_, C_ = pts[T[:, 0]], pts[T[:, 1]], pts[T[:, 2]]
    def height(col, row):
        ci = np.clip(np.round((col - c0) * k).astype(int), 0, tid.shape[1] - 1)
        ri = np.clip(np.round((row - r0) * k).astype(int), 0, tid.shape[0] - 1)
        t = tid[ri, ci]
        a, b, c = A_[t], B_[t], C_[t]
        den = (b[:, 1] - c[:, 1]) * (a[:, 0] - c[:, 0]) + (c[:, 0] - b[:, 0]) * (a[:, 1] - c[:, 1])
        w0 = ((b[:, 1] - c[:, 1]) * (col - c[:, 0]) + (c[:, 0] - b[:, 0]) * (row - c[:, 1])) / den
        w1 = ((c[:, 1] - a[:, 1]) * (col - c[:, 0]) + (a[:, 0] - c[:, 0]) * (row - c[:, 1])) / den
        w2 = 1 - w0 - w1
        return w0 * Z[T[t, 0]] + w1 * Z[T[t, 1]] + w2 * Z[T[t, 2]]
    geo = B["geo_poly"]
    r_, c_ = np.nonzero(geo)
    rr0, cc0 = r_.min() - 4, c_.min() - 4
    def prof(sd, x, y, e):
        h = np.maximum(height(x, -y), E0)
        return np.minimum(h, E0 + 6.0 * sd)          # the back's corner: a wall one grid step wide
    V, F = L.slab(geo[rr0:r_.max() + 5, cc0:c_.max() + 5], (rr0, cc0), step, prof)
    V, F = subdivide(V, F, 1.6)                        # points along the back's wall, for its paint
    return V, F, height


def facet_detail(lum, fmap, ids, s1=1.0, s2=4.0):
    """Fine light-and-dark inside each flat plane, with that plane's own tone taken out (so a lighter plane is not
    raised, and the steps between planes make no ridges)."""
    out = np.zeros_like(lum)
    for f in ids:
        m = (fmap == f)
        if m.sum() < 20:
            continue
        r_, c_ = np.nonzero(m); y0, y1, x0, x1 = r_.min() - 12, r_.max() + 13, c_.min() - 12, c_.max() + 13
        y0, x0 = max(y0, 0), max(x0, 0)
        mm = m[y0:y1, x0:x1].astype(np.float32); ll = lum[y0:y1, x0:x1] * mm
        g1 = nd.gaussian_filter(ll, s1) / np.maximum(nd.gaussian_filter(mm, s1), 1e-3)
        g2 = nd.gaussian_filter(ll, s2) / np.maximum(nd.gaussian_filter(mm, s2), 1e-3)
        sub = out[y0:y1, x0:x1]; sub[mm > 0] = (g1 - g2)[mm > 0]
    return out


def apply_relief_faded(parts):
    """lib17.apply_relief, with each part's relief faded to nothing on its creases (p.fade) and its own detail maps."""
    for p in parts:
        p.smoother = L.seam_smoother(p) if p.fill in ("map", "rot") else None
        disp = np.zeros(len(p.V))
        for img, amp in p.relief:
            disp += amp * L.bilinear(img, p.src[:, 0], p.src[:, 1])
        if np.any(disp) and p.smoother is not None:
            disp = p.smoother(disp, 6)
        fade = getattr(p, "fade", None)
        if fade is not None:
            disp = disp * fade
        if np.any(disp):
            p.V = p.V + p.N * disp[:, None]
            p.N = L.vertex_normals(p.V, p.F)


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = kit.Pic(NAME + ".png", angle=0.0, center=(512.0, 768.0), pad=0, name=NAME, mask_fn=mask_fn)
    PIC[0] = P.pic
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    H, W = M.shape
    # the one view the model is matched to, for the proof sheet (background painted black)
    one = P.img0[:, :VIEW_COLS].copy(); one[~P.m0[:, :VIEW_COLS]] = 0
    Image.fromarray(one).save(os.path.join(SCR, "sheet-picture.png"))
    print(f"  his left view: rows {P.top} to {P.bottom} ({P.bottom - P.top} px point to pommel)")
    gold = M & (h > 12) & (h < 62) & (v > 0.25)
    lum = P.R.astype(np.float32) @ np.array([0.3, 0.55, 0.15]) / 255
    se = 2.6 if DRAFT else 0.75            # the sculpt's step for flat-faced parts (px)
    nth = 64 if DRAFT else 320
    parts = []

    # ================= BLADE =================
    B = blade_mesh(P)
    gp = np.zeros(M.shape, bool)
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon([tuple(p) for p in B["poly"]], fill=255)
    B["geo_poly"] = np.asarray(im) > 0
    Vs, Fs, height = blade_sculpt(B, 2.5 if DRAFT else 0.8)
    blade_reg = B["vis"]
    bpart = L.Part("blade", Vs, Fs, fill="through", region=blade_reg, relief=[])
    gV, gF = split_normals(B["V"], B["F"], groups=B["grp"], angle=40.0)
    bpart.game = lambda: (gV, gF)
    nf = B["nfront"]
    bpart.halves = (nf, 2 * nf)
    fmap = B["fmap"]
    crim_ids = [f for f in range(len(B["fband"])) if not B["fband"][f]]
    band_ids = [f for f in range(len(B["fband"])) if B["fband"][f]]
    det_c = facet_detail(lum, fmap, crim_ids); det_b = facet_detail(lum, fmap, band_ids)
    sc_ = np.percentile(np.abs(det_c[blade_reg & (fmap >= 0)]), 98) + 1e-6
    det_c = np.clip(det_c / sc_, -1.5, 1.5); det_b = np.clip(det_b / sc_, -1.5, 1.5)
    # the gold design near the base (fine gold lines on the crimson): raised a little
    crimpx = blade_reg & np.isin(fmap, crim_ids)
    eng = nd.gaussian_filter((gold & crimpx & (rows > 760)).astype(np.float32), 0.6)
    # keep the relief off the creases: distance (px) from any change of plane
    edge_px = (fmap != np.roll(fmap, 1, 0)) | (fmap != np.roll(fmap, 1, 1)) | (fmap != np.roll(fmap, -1, 0)) | (fmap != np.roll(fmap, -1, 1))
    dcr = nd.distance_transform_edt(~edge_px)
    fade_px = np.clip((dcr - 0.8) / 2.0, 0, 1).astype(np.float32)
    bpart.relief = [(det_c * fade_px, 0.22), (det_b * fade_px, 0.12), (eng * np.clip(dcr / 1.5, 0, 1), 0.35)]
    parts.append(bpart)

    # ================= GUARD =================
    gt_px = np.interp(cols, GUARD_TOP[:, 0], GUARD_TOP[:, 1])
    greg = M & gold & (rows >= gt_px - 3) & (rows < 1050)
    xy = lambda poly: np.array([(c, -r) for c, r in poly], float)
    Vb_, Fb_ = bar_sweep(BAR_L, BAR_Z)
    parts.append(make_part("bar_l", Vb_, Fb_, se, "through", greg, [(P.det, 0.5)]))
    Vb_, Fb_ = bar_sweep(BAR_R, BAR_Z, end_cut=BAR_END)
    parts.append(make_part("bar_r", Vb_, Fb_, se, "through", greg, [(P.det, 0.5)]))
    Vk, Fk = prism(xy(BLOCK), [(2.5, BLOCK_Z), (0, BLOCK_Z - 2.5), (0, -(BLOCK_Z - 2.5)), (2.5, -BLOCK_Z)])
    parts.append(make_part("block", Vk, Fk, se, "through", greg, [(P.det, 0.5)]))
    Vk, Fk = prism(xy(BAND), [(1.6, BAND_Z), (0, BAND_Z - 1.6), (0, -(BAND_Z - 1.6)), (1.6, -BAND_Z)])
    parts.append(make_part("strap", Vk, Fk, se, "through", greg, [(P.det, 0.4)]))
    for nm, poly, (zc, hz) in (("fin2", FIN2, FIN_Z[0]), ("fin1", FIN1, FIN_Z[1])):
        Vk, Fk = prism(xy(poly), [(1.4, hz), (0, hz - 1.4), (0, -(hz - 1.4)), (1.4, -hz)], z0=zc)
        parts.append(make_part(nm, Vk, Fk, se * 0.8, "through", greg, [(P.det, 0.4)]))
    bw, bf, brim = BOSS_Z
    Vk, Fk = prism(xy(BOSS), [(brim, bf), (0, bw), (0, -bw), (brim, -bf)])
    boss_reg = M & gold & (rows > 960) & (rows < 1040) & (np.abs(cols - 278) < 24)
    parts.append(make_part("boss", Vk, Fk, se * 0.8, "through", boss_reg, [(P.det, 0.35)]))
    for nm, back in (("star_f", False), ("star_b", True)):
        Vk, Fk = star_mesh(STAR_C[0], -STAR_C[1], STAR_R[0], STAR_R[1], STAR_R[2], bf + 0.05, bf + 3.2, back=back)
        parts.append(make_part(nm, Vk, Fk, 0.35, "through", boss_reg, [(P.det, 0.15)], angle=10.0))

    # ================= COLLARS AND GRIP (turned) =================
    def prof_fn(pr):
        pr = np.asarray(pr, float)
        return lambda row: np.interp(row, pr[:, 0], pr[:, 1])
    def turned_part(name, pr, cx, q, region, relief, fill="rot", inset=2.0, n_game=16, rows_s=None):
        a_fn = prof_fn(pr)
        rs = rows_s if rows_s is not None else np.unique(np.r_[np.arange(pr[0][0], pr[-1][0], 2.5 if DRAFT else 0.5), [p_[0] for p_ in pr]])
        Vs_, Fs_ = oval_turned(rs, a_fn, cx, q, nth)
        Vg_, Fg_ = oval_turned([p_[0] for p_ in pr], a_fn, cx, q, n_game)
        p = make_part(name, Vg_, Fg_, None, fill, region, relief, sculpt=(Vs_, Fs_),
                      axis=(np.array([cx, 0.0, 0.0]), np.array([0, 1.0, 0])))
        p.squeeze = inset_squeeze(cx, a_fn, q, inset)
        p.a_fn = a_fn
        return p
    ct = [(1019, 30.5), (1022, 34.5), (1033, 34.5), (1035, 33.0), (1037, 34.5), (1046, 34.0), (1048, 31.0)]
    creg = M & gold & (rows >= 1017) & (rows <= 1050) & (np.abs(cols - 277.5) < 40)
    parts.append(turned_part("collar_t", ct, 277.5, COLLAR_Q, creg, [(P.det, 0.5)]))
    g0, g1 = GRIP
    gr = [(g0, 27.0)] + [(r, 27.6 + 0.9 * np.sin(np.pi * (r - g0) / (g1 - g0))) for r in np.linspace(g0 + 4, g1 - 4, 24)] + [(g1, 27.0)]
    grip_reg = M & (rows >= g0) & (rows <= g1) & (np.abs(cols - GC) < 36)
    gpt = turned_part("grip", gr, GC, QZ, grip_reg, [(P.det, 1.0)], fill="map", inset=2.5)
    a_g = gpt.a_fn
    def helix_map(Q):
        """A hidden point of the grip copies the seen point that the spiral carries round to it (3 windings, 156 px a
        turn), so the winding carries on all the way round instead of being mirrored."""
        row = -Q[:, 1]; A = np.maximum(a_g(row), 1.0)
        th = np.arctan2((Q[:, 0] - GC) / A, Q[:, 2] / (QZ * A))
        c1, c2 = th - 2 * np.pi / 3, th + 2 * np.pi / 3
        th2 = np.where(np.abs(c1) < np.abs(c2), c1, c2)
        th2 = np.where(np.abs(th2) < np.abs(th), th2, th)
        row2 = row + HELIX_P * (th - th2) / (2 * np.pi)
        lo, hi = g0 + 4, g1 - 4
        row2 = np.where(row2 > hi, row2 - HELIX_V * np.ceil((row2 - hi) / HELIX_V), row2)
        row2 = np.where(row2 < lo, row2 + HELIX_V * np.ceil((lo - row2) / HELIX_V), row2)
        A2 = np.maximum(a_g(row2), 1.0); k = np.clip((A2 - 2.5) / A2, 0.5, 1)
        return np.c_[GC + k * A2 * np.sin(th2), -row2, QZ * A2 * np.cos(th2)]
    gpt.mapfn = helix_map
    gpt.game = (lambda g=oval_turned([p_[0] for p_ in gr], a_g, GC, QZ, 16): split_normals(*g, angle=25.0))
    parts.append(gpt)
    cp = [(1346, 30.0), (1349, 32.0), (1365, 32.5), (1370, 35.0), (1379, 37.0)]
    preg = M & gold & (rows >= 1344) & (rows <= 1381)
    parts.append(turned_part("collar_p", cp, 278.5, QZ, preg, [(P.det, 0.5)]))

    # ================= POMMEL =================
    Vk, Fk = octa_loft(POMMEL, POMMEL_C, QZ)
    pom_reg = M & (rows >= 1372) & (rows <= 1490)
    pp = make_part("pommel", Vk, Fk, se, "rot", pom_reg, [(P.det, 0.6)], angle=20.0,
                   axis=(np.array([POMMEL_C, 0.0, 0.0]), np.array([0, 1.0, 0])))
    pp.squeeze = inset_squeeze(POMMEL_C, prof_fn(POMMEL), QZ, 2.0)
    parts.append(pp)
    b0, b1, ba = BELT
    Vk, Fk = octa_loft([(b0, ba - 3.5), (b0 + 2.0, ba), (b1 - 2.0, ba), (b1, ba - 3.5)], POMMEL_C, QZ)
    belt_reg = M & (rows >= b0 - 1) & (rows <= b1 + 1)
    bp = make_part("belt", Vk, Fk, se, "rot", belt_reg, [(P.det, 0.6)], angle=20.0,
                   axis=(np.array([POMMEL_C, 0.0, 0.0]), np.array([0, 1.0, 0])))
    bp.squeeze = inset_squeeze(POMMEL_C, lambda r: np.full_like(np.asarray(r, float), ba), QZ, 2.0)
    parts.append(bp)
    x0, x1, y0, y1 = BUCKLE_BOX
    bk = gold & (cols >= x0) & (cols <= x1) & (rows >= y0) & (rows <= y1)
    bk = nd.binary_opening(bk, iterations=1)
    lab_, n_ = nd.label(bk); sz = nd.sum(bk, lab_, range(1, n_ + 1)); bk = np.isin(lab_, 1 + np.nonzero(sz >= 25)[0])
    bk = nd.binary_closing(bk, iterations=1)
    zb = QZ * ba
    def slab_at(step):
        r_, c_ = np.nonzero(bk)
        V_, F_ = L.slab(bk[r_.min() - 3:r_.max() + 4, c_.min() - 3:c_.max() + 4], (r_.min() - 3, c_.min() - 3), step, kit.round_prof(2.4))
        V_[:, 2] += zb + 0.4
        return V_, F_
    Vk, Fk = slab_at(0.9 if DRAFT else 0.3)
    Vg_, Fg_ = L.simplify(*slab_at(1.5), 260)
    bkp = make_part("buckle", Vg_, Fg_, None, "through", bk, [(P.det, 0.4)], sculpt=(Vk, Fk), angle=50.0)
    parts.append(bkp)
    print(f"  buckle: {bk.sum()} px of his gold C, on the belt's front face (z {zb:.1f} px)")

    # every part: keep the relief off its creases
    for p in parts:
        if p.name != "blade":
            p.fade = crease_fade(p.V, p.F)

    # ================= paint fixes =================
    def fix_src(parts):
        for p in parts:
            if p.name == "belt":
                # the back of the belt is plain strap: painted from the plain stretch beside the buckle
                hid = ~p.vis
                p.src[hid, 0] = 306.0 + 3.0 * np.sin(p.V[hid, 0] * 0.3)
                print(f"  belt: {hid.sum()} hidden points painted as plain strap (no buckle on the back)")
            if p.name == "blade":
                # the blade's foot behind the guard copies the steel just above it
                p.src[:, 1] = np.minimum(p.src[:, 1], np.interp(p.src[:, 0], GUARD_TOP[:, 0], GUARD_TOP[:, 1]) - 4)
                L_ = L.region_index(blade_reg)
                sc2, sr2 = L.clamp_region(p.src[:, 0], p.src[:, 1], L_)
                p.src = np.c_[sc2, sr2]
                p.fade = np.clip(np.abs(p.N[:, 2]) * 2 - 1, 0, 1)      # no relief on the back's wall

    # ================= save =================
    scale = LENGTH_M / (BUTT - TIP[1])
    origin = np.array([GC, -GRIP_ROW, 0.0])
    ROT = np.eye(3)
    w = lambda p_: [round(float(x), 4) for x in kit.to_world(p_, origin, scale, ROT)]
    # the blade's middle line, from the guard to the point
    poly = B["poly"]
    mr = np.arange(965, 95, -5.0)
    mid = []
    for r in mr:
        xs = np.nonzero(B["geo_poly"][int(r)])[0]
        mid.append(((xs.min() + xs.max()) / 2.0, r))
    mid = np.array(mid)
    mid[:, 0] = nd.uniform_filter1d(mid[:, 0], 9, mode="nearest")
    curve = np.r_[mid, [TIP]]
    sl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(curve, axis=0), axis=1))]
    t16 = np.linspace(0, sl[-1], 16)
    c16 = np.c_[np.interp(t16, sl, curve[:, 0]), np.interp(t16, sl, curve[:, 1])]
    curve_m = [w([c, -r, 0.0]) for c, r in c16]
    base_b = np.array([c16[0, 0], -c16[0, 1], 0.0]); tip_b = np.array([TIP[0], -TIP[1], 0.0])
    xs = np.nonzero(B["geo_poly"][960])[0]
    hw_base = (xs.max() - xs.min()) / 2.0
    cm = lambda px: round(px * scale * 100, 1)
    ga = float(np.max([a for _, a in gr]))
    extra = dict(pic_view=dict(roll=0.0), blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_half_width_base_m=round(float(hw_base * scale), 4),
                 blade_curve_m=curve_m, blade_curve_length_m=round(float(sl[-1] * scale), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=round(float((g1 - g0) * scale), 4),
                 catalog_id="X11", owner=None, kind="cleaver sword", group_label="Blades",
                 origin=("The grip point: the middle of the spiral-bound grip, on its centre line, where the middle of "
                         "the hand sits. The point is up (+Y); the cutting edge faces +X; his painted side faces +Z."),
                 size_note=(f"100 cm from the point to the end of the pommel (proposal). Blade {cm(np.linalg.norm(tip_b - base_b))} cm "
                            f"from the guard to the point, {cm(2 * hw_base)} cm wide at the guard and {cm(191)} cm at the "
                            f"shoulder, up to {cm(2 * B['Z'].max())} cm thick; guard {cm(434 - 125)} cm wide; grip "
                            f"{cm(g1 - g0)} cm long, {cm(2 * ga)} x {cm(2 * QZ * ga)} cm."))
    weights = dict(blade=1.0, bar_l=1.6, bar_r=1.6, block=1.8, strap=1.8, fin1=1.8, fin2=1.8, boss=2.6, star_f=2.6,
                   star_b=2.6, collar_t=2.0, grip=1.3, collar_p=2.0, pommel=2.4, belt=2.4, buckle=3.0)
    finish(parts, scale, origin, ROT, {"blade": ["blade"], "hilt": None}, weights, extra, t0, pre_relief=fix_src)


def finish(parts, scale, origin, rot, groups, weights, extra, t0, pre_relief=None):
    """kit.finish_nodes with the changes earlier batches found (colours taken before the relief is raised and the
    bake looks the sculpt up where it was before raising; texture shared by weight; the blade's front faces baked from
    the sculpt's front half only and its back from the back half), and the game model's creases kept sharp (each
    part's game shape has separate corner points along its creases, so the lighting does not round them off)."""
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    L.paint(parts, L.Camera(), parts[0].region.shape, tol=3.0, log=lambda *a: None)
    if pre_relief:
        pre_relief(parts)
    V0 = [p.V.copy() for p in parts]
    apply_relief_faded(parts)
    pic = PIC[0]
    for p in parts:
        p.C = L.bilinear(pic.astype(np.float32), p.src[:, 0], p.src[:, 1])
        if getattr(p, "smoother", None) is not None:
            p.C = p.smoother(p.C, 8)
    for p, v0 in zip(parts, V0):
        p.V = v0
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    GVs = GV.copy()
    for li, p in enumerate(parts):
        vi = np.unique(GF[GL == li])
        if len(vi):
            c = GV[vi].mean(0)
            GVs[vi] = c + (GV[vi] - c) * np.sqrt(weights.get(p.name, 1.0))
    layout = L.uv_layout(GVs, GF, 1024)
    class Half:
        def __init__(self, p, sel):
            self.V, self.C, self.N, self.emissive = p.V[sel], p.C[sel], p.N[sel], False
    b = parts[0]; nf, nb = b.halves
    bparts = list(parts) + [Half(b, b.V[:, 2] >= -1e-6), Half(b, b.V[:, 2] <= 1e-6)]
    GLb = GL.copy()
    bi = np.nonzero(GL == 0)[0]
    GLb[bi[:nf]] = len(parts); GLb[bi[nf:nb]] = len(parts) + 1
    g = L.bake(bparts, GV, GF, GLb, 1024, layout=layout)
    print(f"  texture coverage {g['coverage'] * 100:.0f}%")
    M = np.asarray(rot, float) * scale
    g2 = L.transform_game(g, M, -(M @ np.asarray(origin, float)))
    names = [p.name for p in parts]
    taken = set(n for vv in groups.values() if vv for n in vv)
    gidx = {k: [names.index(n) for n in (vv if vv else [n for n in names if n not in taken])] for k, vv in groups.items()}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, vv).sum()) for k, vv in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="blades", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    json.dump({p.name: [int(p.ntri), int(p.game_tris)] for p in parts}, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    Image.fromarray(g["color"]).save(os.path.join(SCR, "texture.jpg"), quality=90)
    Image.fromarray(g["normal"]).save(os.path.join(SCR, "normal.jpg"), quality=90)
    print({k: info[k] for k in ("sculpt_triangles", "triangles", "node_triangles", "kb", "size_m", "seconds")})
    return info


PIC = [None]

if __name__ == "__main__":
    main()
