"""X7 The Cosmic Voidhammer: sculpt, paint, bake. A faceted war hammer read from a four-view turnaround sheet.

His picture is a "3D modeling turnaround reference sheet": four drawings of the same hammer standing upright, head at
the top (FRONT VIEW, SIDE VIEW, BACK VIEW and a 3/4 PERSPECTIVE VIEW), on a dark blue-grey background with a grid,
dashed guide lines, a ruler, a frame, captions and a call-out box with a close-up of the head and a grey wireframe.
Only the hammer is used: the background, lines, text and boxes are not part of it. His file is never changed; the
views are cut out of a copy in memory.

How the views were used (all numbers below are pixels of his picture, where the hammer is 1,021 px tall; the three
straight views share the same rows, so a part's top and bottom rows are the same in every view):
  front view   (columns 230 to 680, centre line at column 449.5) the outline of every part and the front's paint.
  side view    (columns 860 to 1120, centre 988) every depth (how thick each part is front to back) and the paint of
               the two ends of the head (the purple striking crystals) and of the sides of the handle.
  back view    (columns 1315 to 1760, centre 1534.5) the back's paint, and the gold cross on the back of the head.
  3/4 views    (the perspective view and the call-out) only to check how the blocks, bands and crystals join.
The cut-out: the background is not black, so it is found by colour distance from the background around it, then
the soft purple glow round the crystals is peeled off down to his dark ink outline (the glow is not the outline).

The parts (every part is built from real flat faces that meet in crisp edges, as his faceted style is drawn):
  head         three dark iron blocks side by side, 43 cm across in all.
    side blocks  each an eight-sided block lying along the head: 23 cm tall, 22 cm deep (the side view's octagon),
                 7.3 cm long, its long edges cut off at 45 degrees (the light strip along the top of each block in
                 the front view is that cut face), both ends bevelled. Two gold X marks with a small purple diamond
                 gem between them on the FRONT face. The back view shows the side blocks' backs plain, so they have
                 no marks on the back (the brief said front and back; the picture wins). The X marks and gems were
                 measured on the front view and drawn back over it to check, like the star.
    striking crystals  one at each end: a cushion-cut purple gem set in the block's bevelled iron frame. The side
                 view shows it face-on: a square with cut corners, a flat table (68 percent of the stone's size),
                 a ring of eight sloping facets and eight star facets between. It stands 3.4 cm proud of the iron
                 (the front view's outline). It glows a little, as painted (lit from inside).
    middle block a box 17 cm wide, 18 cm tall, all twelve edges cut at 45 degrees. Its depth (17.8 cm) is not in any
                 view (the side blocks hide it); it is a choice, a little less than the side blocks, as the 3/4 view
                 shows. A raised gold star on the front: four long points and four short, each point a ridge with a
                 light and a dark face (its points measured on the front view and drawn back over it to check).
                 On the back a raised gold cross strap, its outline taken from the back view's gold, running from
                 the top edge to the bottom edge over the cut edges, with four small diamond studs.
    gold bands   two eight-sided gold rings between the middle block and the side blocks.
    spikes       a large purple crystal spike on top of the middle block (an eight-faced double point, corners to
                 the front, back and sides, as its ridge in the front and side views shows), seated on an
                 eight-sided gold plate; a small four-sided spike on top of each side block and one underneath.
  neck         eight-sided dark iron, the flat faces to the front, back and sides (as painted): a tapering throat
               under the head, a gold band, an iron collar with a gold diamond stud on each of its four faces, a
               gold band, a length of iron with a purple diamond gem on the front and the back (raised 1 cm, as the
               side view shows) and a low one on each side (the front view's outline shows no bump there), then a
               gold ring.
  haft         brown wood, eight-sided, 5.8 cm across, with its grain raised a little from his picture.
  grip         a gold ring, then purple leather wound with brown straps that cross over each other, 18.5 cm long and
               5.9 cm across (front and side views agree), then the pommel collar. The straps are raised from where
               the picture paints them brown, in every view.
  pommel       a gold collar with a diamond stud on each face, a short iron neck, then a purple faceted crystal point:
               an eight-sided gem, table up, widest 11.9 cm across the front and 10.2 cm front to back (the side
               view is narrower), coming to a point at the bottom. The 3/4 view paints it grey; the front, side and
               back views paint it purple, so it is purple.
How it is painted: every flat face takes its colour from the one view that sees it most squarely (front, back or
side; the side view is used for both ends; a face at 45 degrees goes to the front or back view, so any seam falls on a
facet edge), always a few pixels inside its own part's outline in that view so his ink lines and the background are
never smeared on. Faces no view sees (the tops and undersides of the head) are turned round the head's long axis onto
a face that is seen, clear of the gold marks (the top of a side block copies its plain back); what is still left
copies the nearest painted point of the same part. Fine relief (iron scratches, wood grain, the grip's
straps) is raised from the picture's own light and dark, after the colours are taken; the crystals and gold are left
as clean planes (a light facet is a facet facing the light, not a bump).
The game model: each part's flat faces are the game model's faces (their edges run along the facet edges), each face
keeps its own direction (the corners are split along every edge sharper than 20 degrees), so the light breaks
crisply at every edge. The sculpt is the same faces divided finely (and raised a little where the picture has fine
relief), so the normal map is flat inside each face and only the soft edge of one sculpt cell shows at the edges.
Glows: the purple crystals (the two striking crystals, the four spikes, the gems on the head and neck, the pommel).
Size (proposal): 110 cm from the tip of the top crystal spike to the tip of the pommel crystal (the coordinator's
proposal). At that size the grip is 5.9 cm across, thick for a hand: see the size note.
Origin (proposal): the grip point is 0,0,0: the middle of the purple wrapped grip, on the haft's centre line. Head up
(+Y), the head lies along X (the striking crystals point +X and -X), the star faces +Z (his front view).
Nodes: "blade" = the whole head (three blocks, bands, both striking crystals, the spikes, star, X marks, gems, cross
and studs, the gold plate); "hilt" = everything from the throat down. The effects' line runs across the head from
the middle of one striking crystal's table to the other (as the war hammer D2 ran its line through its head).
Run: PYTHONDONTWRITEBYTECODE=1 flock /home/claude/work/fw05/build.lock python3 itemX7_cosmic_voidhammer.py
     (X7_RES=0.5 for a quick, lighter draft sculpt)
"""
import os, sys, time, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import ConvexHull, Delaunay, cKDTree
import scipy.sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L
from cutout import load

NAME, TITLE = "x7-the-cosmic-voidhammer", "The Cosmic Voidhammer"
PIC = "x7-the-cosmic-voidhammer.jpg"
SCR = "/home/claude/work/fw05/x7-the-cosmic-voidhammer"
RES = float(os.environ.get("X7_RES", "1"))
SCULPT_EDGE = 1.0 / RES           # px: sculpt triangle size
LENGTH_M = 1.10                    # proposal

FC, SC, BC = 449.5, 988.0, 1534.5   # centre columns of the front, side and back views
VIEW_COLS = dict(front=(230, 680), side=(860, 1120), back=(1315, 1760))
TOP_ROW, BOTTOM_ROW = 137.5, 1158.0
SCALE = LENGTH_M / (BOTTOM_ROW - TOP_ROW)      # metres per pixel
YC = -313.5                        # middle of the head (row 313.5)
GRIP = (860.0, 1033.0)
GRIP_ROW = (GRIP[0] + GRIP[1]) / 2
C8 = np.cos(np.pi / 8)
GLOW = 0.5                         # how strongly the crystals glow (their own painted colour)
HEAD_AXIS = (np.array([0.0, YC, 0.0]), np.array([1.0, 0.0, 0.0]))   # the head's long axis


# ------------------------------------------------------------------ the cut-out
def item_mask(img):
    """Background = colour close to the blurred background round it; then the crystals' purple glow is peeled off
    the outline down to his dark ink line; the dashed guide lines are opened away."""
    a = img.astype(np.float32)
    small = a[::8, ::8]
    bg = np.stack([nd.median_filter(small[..., k], size=15) for k in range(3)], -1)
    bg = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((a.shape[1], a.shape[0]), Image.BILINEAR)
    bg = np.asarray(bg).astype(np.float32)
    m = np.sqrt(((a - bg) ** 2).sum(-1)) > 18
    m = nd.binary_closing(m, iterations=2)
    m = nd.binary_fill_holes(m)
    yy, xx = np.mgrid[-4:5, -4:5]
    m = nd.binary_opening(m, structure=(xx ** 2 + yy ** 2) <= 16)
    lab, _ = nd.label(m)
    keep = np.zeros_like(m)
    for c in (FC, SC, BC):
        if lab[700, int(c)]:
            keep |= lab == lab[700, int(c)]
    m = nd.gaussian_filter(keep.astype(float), 1.2) > 0.5
    R, G, B = (img[..., k].astype(int) for k in range(3))
    glowish = (G >= 27) & (G <= 52) & (R < 75) & (B < 105)
    for _ in range(14):
        rm = m & ~nd.binary_erosion(m) & glowish
        if not rm.any():
            break
        m &= ~rm
    m = nd.binary_opening(m, iterations=1)
    return nd.gaussian_filter(m.astype(float), 0.8) > 0.5


# ------------------------------------------------------------------ flat-faced shapes
def hull(P):
    P = np.asarray(P, float)
    h = ConvexHull(P)
    F = h.simplices.copy()
    n = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    flip = (n * h.equations[:, :3]).sum(1) < 0
    F[flip] = F[flip][:, [0, 2, 1]]
    used = np.unique(F); rm = -np.ones(len(P), np.int64); rm[used] = np.arange(len(used))
    return P[used], rm[F]


def oct_yz(x, a, b, c, yc=YC):
    """Octagon across the head (Z half a, Y half b, corners cut c) at position x along the head."""
    return np.array([[x, yc + y, z] for z, y in ((a - c, b), (a, b - c), (a, -(b - c)), (a - c, -b),
                                                 (-(a - c), -b), (-a, -(b - c)), (-a, b - c), (-(a - c), b))], float)


def shrink(a, b, c, e):
    return a - e, b - e, max(c - e * (2 - np.sqrt(2)), 0.5)


def ring8(y, a, sq=1.0, cx=0.0, cz=0.0):
    """Regular octagon round the upright axis, flat faces to the front, back and sides (a = half across flats);
    sq squashes it front to back."""
    t = np.pi / 8 + np.arange(8) * np.pi / 4
    r = a / C8
    return np.c_[cx + r * np.cos(t), np.full(8, float(y)), cz + sq * r * np.sin(t)]


def oct_prism(r0, r1, a0, a1=None, ch0=0.0, ch1=0.0, sq=1.0):
    """Eight-sided piece of the handle from row r0 down to row r1, half-across-flats a0 (top) to a1 (bottom),
    ends bevelled by ch0, ch1."""
    a1 = a0 if a1 is None else a1
    P = [ring8(-r0, a0 - ch0, sq), ring8(-r1, a1 - ch1, sq)]
    if ch0:
        P.append(ring8(-(r0 + ch0), a0, sq))
    if ch1:
        P.append(ring8(-(r1 - ch1), a1, sq))
    return hull(np.concatenate(P))


def chamfer_box(hx, hy, hz, c, cen):
    P = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                P += [[sx * hx, sy * (hy - c), sz * (hz - c)], [sx * (hx - c), sy * hy, sz * (hz - c)],
                      [sx * (hx - c), sy * (hy - c), sz * hz]]
    return hull(np.array(P) + np.asarray(cen, float))


def pyramid(base_pts, apex):
    return hull(np.r_[np.asarray(base_pts, float), [apex]])


def fan(center, outline):
    """A raised ridged shape (star, X, gem): triangles from the raised centre to each pair of outline points."""
    V = np.r_[[center], outline]
    n = len(outline)
    F = np.array([[0, 1 + i, 1 + (i + 1) % n] for i in range(n)])
    nrm = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    if (np.einsum("ij,ij->i", nrm, V[0] - np.asarray(outline).mean(0)[None]) < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return V, F


def merge(*meshes):
    Vs, Fs, off = [], [], 0
    for V, F in meshes:
        Vs.append(V); Fs.append(F + off); off += len(V)
    return np.concatenate(Vs), np.concatenate(Fs)


# ------------------------------------------------------------------ fine division (sculpt) and crisp game faces
def dense(V, F, target, jitter=0.12, seed=0):
    """Divide every flat triangle into small ones about `target` across, without moving it off its plane. Points
    along a shared edge are made once, so the pieces stay joined."""
    rng = np.random.default_rng(seed)
    V = np.asarray(V, float); F = np.asarray(F, np.int64)
    E = np.sort(np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], 1)
    Eu = np.unique(E, axis=0)
    key = {(int(i), int(j)): e for e, (i, j) in enumerate(Eu)}
    Ls = np.linalg.norm(V[Eu[:, 1]] - V[Eu[:, 0]], axis=1)
    ne = np.maximum(1, np.ceil(Ls / target).astype(int))
    outV = [V]; base = len(V); eids = []
    for e, (i, j) in enumerate(Eu):
        k = np.arange(1, ne[e]) / ne[e]
        outV.append(V[i] + (V[j] - V[i]) * k[:, None])
        eids.append(base + np.arange(len(k))); base += len(k)
    outF = []
    h = target * np.sqrt(3) / 2
    pre = np.concatenate(outV)
    for a, b, c in F:
        A, B, C = V[a], V[b], V[c]
        bound = []
        for i, j in ((a, b), (b, c), (c, a)):
            ids = eids[key[(min(i, j), max(i, j))]]
            bound += [i] + list(ids if i < j else ids[::-1])
        u = B - A; lu = np.linalg.norm(u)
        if lu < 1e-9:
            continue
        u /= lu
        n = np.cross(B - A, C - A); ln = np.linalg.norm(n)
        if ln < 1e-9:
            continue
        n /= ln; w = np.cross(n, u)
        P2 = np.c_[(pre[bound] - A) @ u, (pre[bound] - A) @ w]
        T2 = np.array([[0, 0], [(B - A) @ u, (B - A) @ w], [(C - A) @ u, (C - A) @ w]])
        lo, hi = T2.min(0), T2.max(0)
        ys = np.arange(lo[1] + h * 0.5, hi[1], h)
        pts = []
        for r_, y in enumerate(ys):
            xs = np.arange(lo[0] + (0.5 * target if r_ % 2 else 0.0), hi[0], target)
            pts.append(np.c_[xs, np.full(len(xs), y)])
        if pts:
            Q = np.concatenate(pts)
            Q = Q + rng.uniform(-jitter, jitter, Q.shape) * target
            ok = np.ones(len(Q), bool)
            for k in range(3):
                p0, p1 = T2[k], T2[(k + 1) % 3]
                d = p1 - p0; nn = np.array([-d[1], d[0]]) / np.linalg.norm(d)
                if (T2[(k + 2) % 3] - p0) @ nn < 0:
                    nn = -nn
                ok &= (Q - p0) @ nn > 0.45 * target
            Q = Q[ok]
        else:
            Q = np.zeros((0, 2))
        P = np.r_[P2, Q]
        if len(P) == 3:
            tri = np.array([[0, 1, 2]])
        else:
            tri = Delaunay(P).simplices
        ar = (P[tri[:, 1], 0] - P[tri[:, 0], 0]) * (P[tri[:, 2], 1] - P[tri[:, 0], 1]) - \
             (P[tri[:, 2], 0] - P[tri[:, 0], 0]) * (P[tri[:, 1], 1] - P[tri[:, 0], 1])
        tri = np.where((ar < 0)[:, None], tri[:, [0, 2, 1]], tri)
        tri = tri[np.abs(ar) > 1e-7 * target * target]
        ids = np.r_[np.array(bound), base + np.arange(len(Q))]
        outV.append(A + Q[:, 0:1] * u + Q[:, 1:2] * w); base += len(Q)
        outF.append(ids[tri])
    return np.concatenate(outV), np.concatenate(outF)


def split_sharp(V, F, deg=20.0):
    """Give each face corner its own point where the surface turns more than `deg` (hard edges in the game model:
    each flat face keeps its own direction). From the D2 war hammer's script."""
    fn = L.normalize(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]))
    nf = len(F)
    E = np.r_[np.c_[F[:, 0], F[:, 1]], np.c_[F[:, 1], F[:, 2]], np.c_[F[:, 2], F[:, 0]]]
    fid = np.tile(np.arange(nf), 3)
    key = np.sort(E, 1)
    order = np.lexsort((key[:, 1], key[:, 0])); ks = key[order]
    same = np.all(ks[1:] == ks[:-1], 1)
    i1, i2 = order[:-1][same], order[1:][same]
    f1, f2 = fid[i1], fid[i2]
    smooth = np.einsum("ij,ij->i", fn[f1], fn[f2]) > np.cos(np.radians(deg))
    rows, cols = [], []
    for v_of in (0, 1):
        va = E[i1[smooth], v_of]
        c1 = f1[smooth] * 3 + np.argmax(F[f1[smooth]] == va[:, None], 1)
        c2 = f2[smooth] * 3 + np.argmax(F[f2[smooth]] == va[:, None], 1)
        rows.append(c1); cols.append(c2)
    rows = np.concatenate(rows); cols = np.concatenate(cols)
    G = sp.coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(3 * nf, 3 * nf))
    _, lab = sp.csgraph.connected_components(G, directed=False)
    Vn = np.zeros((lab.max() + 1, 3)); Vn[lab] = V[F.ravel()]
    return Vn, lab.reshape(nf, 3)


class FPart(L.Part):
    """A part made of flat faces: low (the game faces), V/F (the finely divided sculpt of the same faces)."""
    def __init__(self, name, low, kind, game_edge=18.0, glow=0.0, relief=None, weight=1.0, sculpt=None):
        Vl, Fl = low
        Vs, Fs = sculpt if sculpt is not None else dense(Vl, Fl, SCULPT_EDGE, seed=sum(map(ord, name)))
        super().__init__(name, Vs, Fs, fill="nearest", budget=0)
        self.low = (np.asarray(Vl, float), np.asarray(Fl, np.int64))
        self.kind, self.glow, self.weight = kind, glow, weight
        self.relief_spec = relief or {}
        ge = game_edge
        self.game = lambda: split_sharp(*dense(self.low[0], self.low[1], ge, jitter=0.0), deg=20.0)


# ------------------------------------------------------------------ star, X marks and gems, measured on his front view
# (picture columns and rows; each outline was drawn back over his picture to check it, see the hand-back)
STAR = dict(cx=449.5, cy=311.0, up=76.0, down=75.0, left=69.0, right=70.0, short=54.0, inner=17.0)
XMARKS = [(267.0, 20.0, 23.0), (355.0, 20.0, 24.0)]     # row of the middle, half width, half height
X_INNER = 8.5
X_OFF = 130.0                                          # columns from the centre line to the X marks and gems
GEM = (312.5, 19.0, 17.0)                              # row of the middle, half width, half height


def star_outline(p):
    pts = []
    L_ = [p["right"], None, p["up"], None, p["left"], None, p["down"], None]
    for k in range(8):
        a = np.radians(k * 45); r = L_[k] or p["short"]
        pts.append((p["cx"] + r * np.cos(a), p["cy"] - r * np.sin(a)))
        a2 = np.radians(k * 45 + 22.5)
        pts.append((p["cx"] + p["inner"] * np.cos(a2), p["cy"] - p["inner"] * np.sin(a2)))
    return pts


def x_outline(cx, cy, hw, hh, inner):
    pts = []
    for k, (sx, sy) in enumerate(((1, -1), (-1, -1), (-1, 1), (1, 1))):
        pts.append((cx + sx * hw, cy + sy * hh))
        a = np.radians(90 * (k + 1)); pts.append((cx + inner * np.cos(a), cy - inner * np.sin(a)))
    return pts


# ------------------------------------------------------------------ painting from the views
class View:
    def __init__(self, name, d, proj):
        self.name, self.d, self.proj = name, np.asarray(d, float), proj


VIEWS = [View("front", (0, 0, 1), lambda V: (FC + V[:, 0], -V[:, 1], V[:, 2])),
         View("back", (0, 0, -1), lambda V: (BC - V[:, 0], -V[:, 1], -V[:, 2])),
         View("sideP", (1, 0, 0), lambda V: (SC - V[:, 2], -V[:, 1], V[:, 0])),
         View("sideN", (-1, 0, 0), lambda V: (SC + V[:, 2], -V[:, 1], -V[:, 0]))]


def splat(zb, c, r, z, off=(0, 0)):
    H, W = zb.shape
    ci = np.floor(c).astype(int) - off[1]; ri = np.floor(r).astype(int) - off[0]
    for dc in (0, 1):
        for dr in (0, 1):
            ok = (ri + dr >= 0) & (ri + dr < H) & (ci + dc >= 0) & (ci + dc < W)
            np.maximum.at(zb, (ri[ok] + dr, ci[ok] + dc), z[ok].astype(np.float32))


def paint(parts, img, mask, maps, tol=1.6, erode=2, power=8.0, bias=1.5, gold=None):
    """For every sculpt point: its colour (and the extra maps) from the views that see it, sampled a few pixels
    inside its own part's outline in that view. Each flat face is painted almost wholly by the one view that sees it
    most squarely (a face at 45 degrees goes to the front or back view), so seams fall on the facet edges. Faces no
    view sees (tops, undersides of the head) are turned round the head's long axis onto a face that is seen (the top
    of a block copies its plain back, clear of anything raised on it); what is still left copies the nearest painted
    point of the same part."""
    H, W = mask.shape
    imgf = img.astype(np.float32)
    zbs = {}
    for v in VIEWS:
        zb = np.full((H, W), -np.inf, np.float32)
        for p in parts:
            c, r, z = v.proj(p.V)
            splat(zb, c, r, z)
        zbs[v.name] = zb
    for p in parts:
        N = L.vertex_normals(p.V, p.F); p.N = N
        prep = []
        for v in VIEWS:
            c, r, z = v.proj(p.V)
            c0, c1 = int(np.floor(c.min())) - 3, int(np.ceil(c.max())) + 4
            r0, r1 = int(np.floor(r.min())) - 3, int(np.ceil(r.max())) + 4
            c0, r0 = max(c0, 0), max(r0, 0); c1, r1 = min(c1, W), min(r1, H)
            zp = np.full((r1 - r0, c1 - c0), -np.inf, np.float32)
            splat(zp, c, r, z, off=(r0, c0))
            reg = np.isfinite(zp) & (zp >= zbs[v.name][r0:r1, c0:c1] - tol) & mask[r0:r1, c0:c1]
            if reg.sum() < 4:
                continue
            er = nd.binary_erosion(reg, iterations=erode)
            if er.sum() > 0.15 * reg.sum():
                reg = er
            near = nd.distance_transform_edt(~reg, return_distances=False, return_indices=True)
            # for turning hidden faces onto seen ones: keep well clear of anything raised on the face (and its ink)
            other = np.isfinite(zp) & (zp < zbs[v.name][r0:r1, c0:c1] - tol)
            clean = reg & ~nd.binary_dilation(other, iterations=6)
            if gold is not None and p.kind == "iron":          # never copy a gold mark onto plain iron
                clean &= ~gold[r0:r1, c0:c1]
            prep.append((v, r0, c0, reg, near, clean))

        def sample(Q, NQ, k):
            v, r0, c0, reg, near, clean = prep[k]
            c, r, z = v.proj(Q)
            nd_ = NQ @ v.d
            ci = np.clip(np.round(c).astype(int), 0, W - 1); ri = np.clip(np.round(r).astype(int), 0, H - 1)
            vis = (nd_ > 0.05) & (z >= zbs[v.name][ri, ci] - tol)
            lr = np.clip(ri - r0, 0, reg.shape[0] - 1); lc = np.clip(ci - c0, 0, reg.shape[1] - 1)
            inreg = clean[lr, lc] & (ri - r0 == lr) & (ci - c0 == lc)
            inreg_ = reg[lr, lc] & (ri - r0 == lr) & (ci - c0 == lc)
            sr = np.where(inreg_, r, near[0][lr, lc] + r0).astype(float)
            sc = np.where(inreg_, c, near[1][lr, lc] + c0).astype(float)
            col = L.bilinear(imgf, sc, sr)
            ext = np.stack([L.bilinear(m, sc, sr) for m in maps], -1) if maps else np.zeros((len(sc), 0))
            return np.c_[col, ext], vis, inreg, nd_

        nv = 3 + len(maps)
        acc = np.zeros((len(p.V), nv)); wsum = np.zeros(len(p.V)); fallback = []
        for k in range(len(prep)):
            val, vis, inreg, nd_ = sample(p.V, N, k)
            b_ = bias if prep[k][0].name in ("front", "back") else 1.0
            w = np.where(vis, b_ * np.maximum(nd_, 0) ** power, 0.0)
            acc += w[:, None] * val; wsum += w
            fallback.append((nd_, val))
        miss = wsum < 1e-9
        turned = 0
        rot = getattr(p, "rot", None)
        if miss.any() and rot is not None:
            O, ax = rot
            idx = np.nonzero(miss)[0]
            got = np.zeros(len(idx), bool)
            order = sorted(range(len(prep)), key=lambda k: {"back": 0, "front": 1}.get(prep[k][0].name, 2))
            for k in order:
                for ang in (90.0, -90.0):
                    Rm = L.rot_axis(ax, np.radians(ang))
                    Q = (p.V[idx] - O) @ Rm.T + O; NQ = N[idx] @ Rm.T
                    val, vis, inreg, nd_ = sample(Q, NQ, k)
                    ok = vis & inreg & (nd_ > 0.5) & ~got
                    acc[idx[ok]] = val[ok]; wsum[idx[ok]] = 1.0; got |= ok
            turned = got.sum()
            miss = wsum < 1e-9
        if miss.any() and (~miss).any():
            j = cKDTree(p.V[~miss]).query(p.V[miss])[1]
            acc[miss] = (acc[~miss] / wsum[~miss][:, None])[j]; wsum[miss] = 1.0
        elif miss.any() and fallback:
            fw = np.stack([np.exp(4 * f[0][miss]) for f in fallback], -1)
            fw /= fw.sum(1, keepdims=True)
            acc[miss] = sum(fw[:, k:k + 1] * fallback[k][1][miss] for k in range(len(fallback)))
            wsum[miss] = 1.0
        val = acc / wsum[:, None]
        p.C = val[:, :3]; p.maps = val[:, 3:]
        print(f"  painted {p.name:14s} {(1 - miss.mean()) * 100:5.1f}% from a view "
              f"({turned / len(p.V) * 100:4.1f}% turned onto a seen face)")


# ------------------------------------------------------------------ build
def build_parts(img, mask):
    hsv = np.asarray(Image.fromarray(img).convert("HSV")).astype(float)
    hue, sat, val = hsv[..., 0] * 360 / 255, hsv[..., 1] / 255, hsv[..., 2] / 255
    gold = mask & (hue > 22) & (hue < 62) & (sat > 0.3) & (val > 0.4)
    purple = mask & (hue > 250) & (hue < 330) & (sat > 0.28) & (val > 0.3)
    rows, cols = np.mgrid[0:mask.shape[0], 0:mask.shape[1]]
    parts = []
    head = []

    def add(p, in_head):
        parts.append(p)
        if in_head:
            head.append(p.name)
        return p

    # ---- side blocks and their crystals (s = -1 left, +1 right as seen in the front view)
    A, B, Cc = 101.5, 108.5, 32.0
    for s, nm in ((-1, "L"), (1, "R")):
        P = np.concatenate([oct_yz(s * 98.5, *shrink(A, B, Cc, 5.0)), oct_yz(s * 103.5, A, B, Cc),
                            oct_yz(s * 157.5, A, B, Cc), oct_yz(s * 166.5, *shrink(A, B, Cc, 9.0))])
        add(FPart(f"block_{nm}", hull(P), "iron", relief={"det": 0.25}, weight=1.6, game_edge=26.0),
            True).rot = HEAD_AXIS
        ga, gb, gc = 88.0, 96.0, 27.0
        G0 = oct_yz(s * 163.0, ga, gb, gc); G1 = oct_yz(s * 169.5, ga, gb, gc)
        mids = (G1 + np.roll(G1, -1, 0)) / 2
        cen = np.array([s * 169.5, YC, 0.0])
        M_ = cen + (mids - cen) * np.array([0, 0.87, 0.87]); M_[:, 0] = s * 184.0
        T_ = cen + (G1 - cen) * np.array([0, 0.68, 0.68]); T_[:, 0] = s * 198.5
        add(FPart(f"crystal_{nm}", hull(np.concatenate([G0, G1, M_, T_])), "crystal", glow=GLOW, weight=2.4,
                  game_edge=24.0), True).rot = HEAD_AXIS
        # small spikes on top of and under the block
        bx = s * 131.5
        for y_base, y_tip, half, tag in ((-206.0, -182.0, 13.5, "top"), (-421.0, -446.0, 13.0, "bot")):
            base = [[bx + half, y_base, 0], [bx, y_base, half], [bx - half, y_base, 0], [bx, y_base, -half]]
            add(FPart(f"spike_{tag}_{nm}", pyramid(base, [bx, y_tip, 0]), "crystal", glow=GLOW, weight=1.6), True)
        # gold X marks and the diamond gem between them, on the front face (z = A), read from his outline
        ccol = FC + s * X_OFF
        for k, (crow, hw, hh) in enumerate(XMARKS):
            outline = np.array([[c_ - FC, -r_, A - 0.6] for c_, r_ in x_outline(ccol, crow, hw, hh, X_INNER)])
            add(FPart(f"xmark_{nm}{k + 1}", fan([ccol - FC, -crow, A + 5.0], outline), "gold", weight=3.0,
                      game_edge=8.0), True)
        grow, ghw, ghh = GEM
        outline = np.array([[ccol - FC + ghw, -grow, A - 0.6], [ccol - FC, -grow + ghh, A - 0.6],
                            [ccol - FC - ghw, -grow, A - 0.6], [ccol - FC, -grow - ghh, A - 0.6]])
        add(FPart(f"gem_{nm}", fan([ccol - FC, -grow, A + 7.0], outline), "crystal", glow=GLOW, weight=3.0,
                  game_edge=8.0), True)

    # ---- middle block, gold bands, top spike and its plate
    HX, HY, HZ, CH = 80.5, 84.5, 82.5, 17.0
    add(FPart("middle", chamfer_box(HX, HY, HZ, CH, (0, YC, 0)), "iron", relief={"det": 0.25}, weight=1.6,
              game_edge=26.0), True).rot = HEAD_AXIS

    def zsurf(x, y, sign):
        """The middle block's front (+1) or back (-1) surface depth at x, y (the 45 degree cut edges included)."""
        return sign * (HZ - np.maximum(0, np.maximum(np.abs(x) - (HX - CH), np.abs(y - YC) - (HY - CH))))
    for s, nm in ((-1, "L"), (1, "R")):
        P = np.concatenate([oct_yz(s * 80.0, *shrink(88.0, 81.5, 24.0, 2.0)), oct_yz(s * 82.0, 88.0, 81.5, 24.0),
                            oct_yz(s * 97.0, 88.0, 81.5, 24.0), oct_yz(s * 99.0, *shrink(88.0, 81.5, 24.0, 2.0))])
        add(FPart(f"band_{nm}", hull(P), "gold", weight=1.6, game_edge=32.0), True).rot = HEAD_AXIS
    q = 1 / np.sqrt(2)
    sq4 = lambda y, h: np.array([[h, y, 0], [0, y, h], [-h, y, 0], [0, y, -h]], float)
    add(FPart("spike_top", hull(np.r_[[[0, -137.5, 0]], sq4(-200.0, 34.0), sq4(-216.5, 27.0)]), "crystal", glow=GLOW,
              weight=2.0), True)
    add(FPart("spike_plate", hull(np.r_[ring8(-215.0, 36.0), ring8(-230.5, 42.0)]), "gold", weight=1.6), True)

    # ---- the gold star on the front of the middle block
    pts = star_outline(STAR)
    xs = np.array([c_ - FC for c_, r_ in pts]); ys = np.array([-r_ for c_, r_ in pts])
    outline = np.c_[xs, ys, zsurf(xs, ys, 1) - 0.6]
    add(FPart("star", fan([STAR["cx"] - FC, -STAR["cy"], HZ + 11.0], outline), "gold", weight=3.0, game_edge=8.0), True)

    # ---- the gold cross strap on the back of the middle block, its outline from the back view
    win = gold & (rows > 228) & (rows < 400) & (np.abs(cols - BC) < 72)
    win = kit.largest(nd.binary_fill_holes(nd.binary_closing(win, iterations=2)))
    win = nd.gaussian_filter(win.astype(float), 1.5) > 0.5
    r_, c_ = np.nonzero(win); rA, rB, cA, cB = r_.min() - 4, r_.max() + 5, c_.min() - 4, c_.max() + 5
    TH, BW = 4.5, 2.5

    def cprof(sd, x, y, e):
        return np.minimum(TH, sd * TH / BW) * (sd > 0)

    def cross_mesh(step):
        V, F = L.slab(win[rA:rB, cA:cB], (rA, cA), step, cprof)
        X = -(V[:, 0] - BC); Y = V[:, 1]
        Z = zsurf(X, Y, -1) - V[:, 2]
        return np.c_[X, Y, Z], F
    Vc, Fc = cross_mesh(SCULPT_EDGE * 0.9)
    cp = FPart("cross", cross_mesh(8.0), "gold", weight=2.6, sculpt=(Vc, Fc))
    cp.game = lambda: split_sharp(*cross_mesh(8.0), deg=30.0)
    add(cp, True)
    for k, (cx_, cy_) in enumerate(((0.0, 262.0), (0.0, 362.0), (41.5, 312.5), (-41.5, 312.5))):
        zb = zsurf(cx_, -cy_, -1) - TH + 0.6
        base = [[cx_ + 7.5, -cy_, zb], [cx_, -cy_ + 7.5, zb], [cx_ - 7.5, -cy_, zb], [cx_, -cy_ - 7.5, zb]]
        add(FPart(f"cross_stud{k + 1}", pyramid(base, [cx_, -cy_, zb - 4.5]), "gold", weight=2.5, game_edge=8.0), True)

    # ---- neck, haft, grip, pommel (eight-sided, flat faces to the front, back and sides)
    add(FPart("throat", oct_prism(395.0, 422.5, 50.0, 43.0), "iron", relief={"det": 0.2}, weight=1.4), False)
    add(FPart("band_n1", oct_prism(421.0, 438.0, 41.5, ch0=3.0, ch1=2.0), "gold", weight=1.4), False)
    add(FPart("collar_n", oct_prism(437.0, 479.0, 36.5, ch0=1.5, ch1=1.5), "iron", relief={"det": 0.2}, weight=1.6),
        False)
    add(FPart("band_n2", oct_prism(477.5, 493.0, 40.0, ch0=3.0, ch1=3.0), "gold", weight=1.4), False)
    add(FPart("neck", oct_prism(492.0, 576.0, 30.0), "iron", relief={"det": 0.2}, weight=1.5), False)
    add(FPart("ring_n3", oct_prism(575.0, 601.0, 36.5, ch0=4.0, ch1=4.0), "gold", weight=1.2), False)
    add(FPart("haft", oct_prism(600.0, 831.0, 27.0), "wood", relief={"det": 0.6}, weight=0.75, game_edge=24.0), False)
    add(FPart("ring_g1", oct_prism(830.0, 861.0, 36.0, ch0=4.0, ch1=4.0), "gold", weight=1.2), False)
    add(FPart("grip", oct_prism(860.0, GRIP[1], 27.5), "leather", relief={"det": 0.35, "strap": 2.4}, weight=1.9,
              game_edge=16.0), False)
    add(FPart("collar_p", oct_prism(1032.0, 1072.5, 36.0, ch0=3.0, ch1=3.0), "gold", weight=1.6), False)
    add(FPart("pommel_neck", oct_prism(1071.5, 1083.0, 34.0, 31.0), "iron", weight=1.2), False)
    sq = 47.5 / 55.0
    add(FPart("pommel_gem", hull(np.r_[ring8(-1082.0, 37.5, sq), ring8(-1112.0, 55.0, sq), ring8(-1116.5, 55.0, sq),
                                       [[0.0, -BOTTOM_ROW, 0.0]]]), "crystal", glow=0.45, weight=2.2), False)

    # studs and gems on the eight-sided neck and pommel collar: on the front (+Z), back, and sides (+X, -X)
    def face_diamond(name, row, a, hw, hh, out, side, kind, glow=0.0):
        """A four-sided pyramid on a flat face of the handle at distance a: half width hw, half height hh."""
        ax = np.array({"F": [0, 0, 1.0], "B": [0, 0, -1.0], "R": [1.0, 0, 0], "Lf": [-1.0, 0, 0]}[side])
        tang = np.cross([0, 1.0, 0], ax)
        c = ax * (a - 0.6) + np.array([0, -row, 0])
        base = [c + tang * hw, c + np.array([0, hh, 0]), c - tang * hw, c - np.array([0, hh, 0])]
        return FPart(name, pyramid(base, ax * (a + out) + np.array([0, -row, 0])), kind, glow=glow, weight=2.6,
                     game_edge=8.0)
    for side in ("F", "B", "R", "Lf"):
        add(face_diamond(f"stud_n_{side}", 456.5, 36.5, 9.0, 10.5, 7.5, side, "gold"), False)
        add(face_diamond(f"stud_p_{side}", 1053.0, 36.0, 10.0, 11.0, 8.5, side, "gold"), False)
        big = side in ("F", "B")
        add(face_diamond(f"gem_n_{side}", 535.0, 30.0, 12.5, 25.0, 9.0 if big else 2.5, side, "crystal", glow=GLOW),
            False)
    return parts, head


def relief_maps(img, mask):
    """The picture's fine light and dark (scratches, grain), and where the grip's brown straps are painted."""
    det = L.detail_map(img, mask, 1.0, 4.0)
    a = img.astype(np.float32)
    strap = mask & ((a[..., 0] - a[..., 2]) > 14) & (a.max(-1) > 50)
    strap = nd.binary_opening(strap, iterations=1)
    strap = nd.gaussian_filter(strap.astype(np.float32), 1.2)
    return [det.astype(np.float32), strap]


def save_view_pictures(img, mask):
    os.makedirs(SCR, exist_ok=True)
    c0, c1 = VIEW_COLS["front"]
    r0, r1 = 110, 1180
    m = mask[r0:r1, c0:c1]
    crop = img[r0:r1, c0:c1]
    blk = np.where(m[..., None], crop, 0).astype(np.uint8)
    Image.fromarray(blk).save(os.path.join(SCR, "sheet-picture.png"))
    out = os.path.join(kit.OUTROOT, "cutouts"); os.makedirs(out, exist_ok=True)
    a = nd.gaussian_filter(m.astype(np.float32), 0.7)
    core = nd.binary_erosion(m, iterations=1)
    idx = nd.distance_transform_edt(~core, return_distances=False, return_indices=True)
    rgba = np.dstack([crop[idx[0], idx[1]], (a * 255).astype(np.uint8)])
    Image.fromarray(rgba).save(os.path.join(out, NAME + ".png"), optimize=True)


def finish(parts, head, extra, t0):
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    GVs = GV.copy()
    for li, p in enumerate(parts):
        vi = np.unique(GF[GL == li])
        if len(vi):
            c = GV[vi].mean(0); GVs[vi] = c + (GV[vi] - c) * np.sqrt(p.weight)
    layout = L.uv_layout(GVs, GF, 1024)
    g = L.bake(parts, GV, GF, GL, 1024, layout=layout)
    print(f"  game {len(GF):,} triangles, texture coverage {g['coverage'] * 100:.0f}%")
    origin = np.array([0.0, -GRIP_ROW, 0.0])
    M = np.eye(3) * SCALE
    g2 = L.transform_game(g, M, -(M @ origin))
    names = [p.name for p in parts]
    gidx = {"blade": [names.index(n) for n in head], "hilt": [i for i, n in enumerate(names) if n not in head]}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="blades", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info.update(extra)
    if RES == 1:
        os.makedirs(kit.STATS, exist_ok=True)
        json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    per = {p.name: [int(p.ntri), int(p.game_tris)] for p in parts}
    json.dump(dict(info=info, parts=per), open(os.path.join(SCR, "build.json"), "w"), indent=1)
    Image.fromarray(g["color"]).save(os.path.join(SCR, "atlas_color.jpg"), quality=90)
    Image.fromarray(g["normal"]).save(os.path.join(SCR, "atlas_normal.jpg"), quality=90)
    if g.get("emissive") is not None:
        Image.fromarray(g["emissive"]).save(os.path.join(SCR, "atlas_glow.jpg"), quality=90)
    print(str(info))
    return info


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    img = load(PIC)
    mask = item_mask(img)
    for nm, (c0, c1) in VIEW_COLS.items():
        r_, c_ = np.nonzero(mask[:, c0:c1])
        print(f"  {nm:5s} view: rows {r_.min()} to {r_.max()}, columns {c_.min() + c0} to {c_.max() + c0}")
    save_view_pictures(img, mask)
    parts, head = build_parts(img, mask)
    print(f"  built in {time.time() - t0:.0f} s: {sum(p.ntri for p in parts):,} triangles")
    maps = relief_maps(img, mask)
    hsv = np.asarray(Image.fromarray(img).convert("HSV")).astype(float)
    goldish = nd.binary_dilation(mask & (hsv[..., 0] * 360 / 255 > 20) & (hsv[..., 0] * 360 / 255 < 65)
                                 & (hsv[..., 1] > 0.3 * 255) & (hsv[..., 2] > 0.35 * 255), iterations=4)
    paint(parts, img, mask, maps, gold=goldish)
    print(f"  painted at {time.time() - t0:.0f} s")
    # relief: colours are already taken; raise only the fine detail, never bend a face
    for p in parts:
        p.V0 = p.V.copy()
        disp = np.zeros(len(p.V))
        spec = p.relief_spec
        if "det" in spec:
            d = p.maps[:, 0]
            disp += spec["det"] * np.clip(d, -1.2, 1.2)
        if "strap" in spec:
            disp += spec["strap"] * np.clip(p.maps[:, 1], 0, 1)
        if np.any(disp):
            p.V = p.V + p.N * disp[:, None]
            p.N = L.vertex_normals(p.V, p.F)
        p.V = p.V0          # the bake looks colours up on the un-raised faces; the raised directions are kept
        p.emissive = np.full(len(p.V), p.glow) if p.glow else False
    m = lambda v: [round(float(x), 4) for x in kit.to_world(v, [0.0, -GRIP_ROW, 0.0], SCALE)]
    base_pt = np.array([-198.5, YC, 0.0]); tip_pt = np.array([198.5, YC, 0.0])
    extra = dict(
        pic_view=dict(roll=0),
        blade_base=m(base_pt), tip=m(tip_pt),
        blade_length_m=round(float(np.linalg.norm(tip_pt - base_pt)) * SCALE, 4),
        blade_half_width_base_m=round(108.5 * SCALE, 4),
        grip_point=[0.0, 0.0, 0.0],
        glow_note=("the purple crystals: both striking crystals, the four spikes, the gems on the head and neck, "
                   "the pommel crystal"),
        catalog_id="X7", owner=None, kind="war hammer", group_label="Hammers",
        origin=("The middle of the purple wrapped grip, on the haft's centre line, where the middle of the two hands "
                "sits. Head up (+Y); the head lies along X, its striking crystals facing +X and -X; the gold star "
                "faces +Z (his front view). The effects' line runs across the head from the middle of one striking "
                "crystal's table to the other."),
        size_note=("110 cm from the tip of the top crystal spike to the tip of the pommel crystal (proposal). Head "
                   "43 cm across and 23 cm tall, 22 cm deep at the striking ends; haft 5.8 cm across; grip 18.5 cm "
                   "long and 5.9 cm across, thick for a hand (a 75 cm hammer would bring it to 4 cm)."))
    return finish(parts, head, extra, t0)


if __name__ == "__main__":
    main()
