"""R19 The Gnarled Oak Staff: sculpt, paint, bake.

How his picture was read (the picture is turned 29.9 degrees so the staff stands straight up; the
crown's strands were traced in his picture as it is, then turned the same way):
  crown        the top of the staff splits into roots and branches that knot into a crown. It is
               built as real round strands (tubes) that follow paths traced from the picture, each as
               thick as the picture shows it, given depth so they pass in front of and behind one
               another:
                 ring       the thickest root: it rises out of the neck on the right, arches over the
                            top, comes down the left side, passes BEHIND the diagonal root and runs
                            back into the neck from the lower left. Its middle is the big round
                            opening (about 11 cm across), which stays open.
                 knot root  a thinner root with a knot on it: its free end lies across the top of the
                            opening (a thin black gap shows above it), then it runs down the inside of the
                            ring's right side, a little in front of the ring.
                 diagonal   the root that runs from the cut stub on the far left, IN FRONT of the
                            ring's left side, across the bottom of the opening, then tucks behind the
                            right side as it goes into the neck.
                 outer      thinner branches round the outside (top, left and right), with the
                            stubby cut twig ends sticking out (flat cut ends), and small rootlets
                            between them; the gaps between them, where black shows through, stay
                            open. The outer branches curve back a little, so the crown is a rounded
                            tangle (about 9 cm deep), not a flat plate.
               The points were traced by hand, then each was nudged (5 px on average, never more than
               6 px) so the strand sits on the picture's wood and off the black. The strands then cover
               92% of the crown's painted wood; the rest is the outline's soft fringe. (Any solid
               leftover would be filled with a rounded piece cut to the outline; none was needed.)
               The bark is raised from the picture's own light and dark. The picture's black shadow
               cracks between strands are not painted onto the strands as black: there they take the
               colour of the wood round them, a little darker.
  binding      just below the crown: a band of old grey-green metal (about 7 cm tall) with six turns
               of copper wire wound over it, crossing each other. Each wire turn is a round wire
               (about 5 mm) on a tilted loop, read from where the picture shows it crossing the front;
               the wires stand proud of the band.
  shaft        one long piece of oak, round in section, as wide as the picture shows it row by row
               (about 6 to 8 cm), keeping the picture's gentle side-to-side bends. Two strands of grain
               twist round it like rope (a slight twist in the shape, the grooves raised from the
               picture). The two knot eyes half way down swell out a little.
  foot         a plain iron cap (ferrule), 10 cm long, with a flat end; the pitting is raised from the
               picture.
Hidden sides: round each strand and round the shaft, the picture is used for the front band (up to
50 degrees either side); the sides and back copy that band, mirrored, so the paint never smears.
Nothing glows and nothing hangs, so there is no glow map and no charm.
Size (proposal): 175 cm from the top of the crown to the bottom of the iron cap.
Nodes: on a staff the "blade" (where the live effects play) is the crown: everything above the
metal binding. "hilt" is the binding, the shaft and the iron cap.
Origin: a walking staff is held a bit above the middle, about chest height: the grip point is the
middle of the shaft 118 cm above the foot, on a slightly narrower stretch above the shaft's first
swelling. The staff stands up +Y, crown at the top, the ring's opening faces +Z (his painted side).
"""
import sys, time
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "r19-the-gnarled-oak-staff", "The Gnarled Oak Staff"
LENGTH_M = 1.75                       # proposal
ANG, CEN, PAD = -29.91933, (424.68, 626.61), 300
SCRATCH = "/home/claude/work/fw02/r19-the-gnarled-oak-staff/"

a_ = np.radians(ANG); CA, SA = np.cos(a_), np.sin(a_); CX, CY = CEN[0] + PAD, CEN[1] + PAD


def o2u(x, y):
    """His picture (column, row) -> the upright picture (column, row)."""
    dx, dy = np.asarray(x, float) + PAD - CX, np.asarray(y, float) + PAD - CY
    return CX + dx * CA + dy * SA, CY - dx * SA + dy * CA


def u2o(x, y):
    X, Y = np.asarray(x, float) - CX, np.asarray(y, float) - CY
    return X * CA - Y * SA - PAD + CX, X * SA + Y * CA - PAD + CY


def staff_mask(img):
    """The usual cut-out, but in the crown the small gaps between the twigs stay open too (in the
    rest of the staff small dark spots are cracks in the bark and are filled as usual)."""
    full = make_mask(img, thr=12)
    fine = make_mask(img, thr=12, hole_max=30)
    holes = full & ~fine
    lab, n = nd.label(holes)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    crown = (yy < 250) & ~((xx > 185) & (yy > 215))         # above the neck, away from the binding
    keep = np.unique(lab[crown & holes]); keep = keep[keep > 0]
    # a hole counts only if it lies entirely in the crown area
    ok = [k for k in keep if crown[lab == k].all()]
    return full & ~np.isin(lab, ok)


# ------------------------------------------------------------------ the crown, traced in his picture
# Each strand: points (column, row, radius, depth offset) in his picture as it is, in pixels
# (1 px is about 1 mm). Depth: + toward the viewer. The crown also bulges a little toward the viewer
# in the middle and curves back at the outside (see dome()); the offsets say which strand passes in
# front at each crossing. ends: "cut" (a flat sawn twig end), "round", or "hid" (ends inside wood).
STRANDS = {
    # the thick ring root: from the neck at the lower left, under the diagonal root, up the left side,
    # over the top, down the right side and back into the neck
    "ring": dict(ends=("hid", "hid"), pts=[
        (205, 300, 13, -10), (180, 283, 13, -8), (150, 268, 12, -6), (122, 254, 12, -6), (98, 240, 10, -8),
        (82, 223, 9, -12), (80, 204, 9, -16), (92, 180, 17, -14), (104, 155, 25, -6), (110, 130, 26, 0),
        (115, 105, 25, 0), (128, 84, 22, 0), (150, 64, 20, 0), (175, 49, 17, 0), (200, 43, 15, 0),
        (224, 50, 14, -2), (240, 66, 12, -4), (248, 90, 11, -4), (255, 120, 12, -4), (261, 150, 15, -4),
        (263, 180, 17, -4), (259, 210, 17, -4), (250, 236, 16, -4), (243, 262, 16, -4), (238, 290, 15, -4),
        (232, 318, 14, -4)]),
    # the knot root: from its free end at the top of the opening, across the opening's top in front of
    # the ring, then down the inside of the ring's right side into the neck
    "knot_root": dict(ends=("round", "hid"), pts=[
        (167, 91, 7, 6), (178, 88, 10, 8), (200, 86, 12, 9), (222, 94, 12, 9), (236, 110, 11, 9),
        (243, 135, 11, 9), (245, 160, 12, 9), (243, 190, 13, 9), (237, 215, 13, 8), (230, 240, 14, 7),
        (226, 268, 14, 5), (222, 295, 14, 3), (220, 318, 13, 2)]),
    # the diagonal root: from the cut stub on the far left, in front of the ring's left side, across the
    # bottom of the opening, then tucked behind the right side into the neck
    "diagonal": dict(ends=("cut", "hid"), pts=[
        (16, 140, 10, 10), (30, 146, 12, 14), (55, 158, 14, 18), (80, 172, 17, 24), (105, 185, 19, 26),
        (130, 196, 19, 22), (155, 205, 19, 16), (180, 213, 19, 6), (202, 222, 18, -8), (216, 238, 16, -16),
        (224, 266, 15, -16), (229, 292, 14, -12), (230, 316, 13, -8)]),
    # the short root from under the diagonal down into the bottom of the crown
    "under_root": dict(ends=("hid", "hid"), pts=[
        (122, 204, 9, 0), (124, 224, 10, -2), (138, 240, 10, -4), (160, 251, 10, -6), (185, 263, 10, -8),
        (205, 280, 10, -10)]),
    # the outer root: from the cut knob at the top left, down the outside of the left side, round the
    # bottom and into the neck
    "outer_left": dict(ends=("cut", "hid"), pts=[
        (55, 29, 11, 0), (54, 40, 11, 0), (50, 50, 10, 2), (45, 62, 10, 4), (39, 79, 10, 6), (37, 98, 10, 6),
        (40, 118, 10, 6), (44, 136, 9, 4), (46, 152, 8, 2), (46, 168, 8, 2), (48, 186, 8, 4), (52, 204, 8, 6),
        (60, 222, 10, 8), (75, 238, 11, 8), (97, 249, 11, 8), (126, 259, 12, 8), (156, 271, 12, 6),
        (185, 289, 12, 4), (205, 310, 12, 2)]),
    # the top branch: from the top-left knob along the top and down into the ring
    "top_branch": dict(ends=("hid", "hid"), pts=[
        (58, 42, 9, 2), (68, 50, 11, 4), (82, 55, 12, 4), (96, 60, 11, 4), (106, 72, 10, 2), (114, 86, 9, 0)]),
    # the highest cut knob and its stem down to the top branch
    "top_knob": dict(ends=("cut", "hid"), pts=[(109, 16, 11, -2), (109, 24, 10, -2), (103, 40, 9, -2), (97, 56, 8, 0)]),
    # a thin branch from the highest knob along the top to the ring, behind
    "top_branch2": dict(ends=("hid", "hid"), pts=[
        (114, 26, 6, -8), (128, 27, 7, -10), (144, 30, 7, -10), (158, 38, 8, -8), (168, 46, 8, -6)]),
    # the cut knob standing up from the ring's top
    "knob_top": dict(ends=("hid", "cut"), pts=[(194, 44, 11, -2), (195, 32, 12, 0), (196, 21, 12, 2)]),
    # the outer branch round the right side
    "right_outer": dict(ends=("hid", "hid"), pts=[
        (242, 68, 8, -8), (260, 77, 9, -6), (276, 85, 10, -4), (287, 97, 10, -2), (294, 115, 11, 0),
        (298, 136, 11, 0), (297, 160, 11, 0), (292, 180, 10, -2), (282, 197, 10, -4), (269, 211, 10, -6),
        (256, 228, 10, -8), (246, 248, 9, -10)]),
    # the cut knob on the right
    "knob_right": dict(ends=("hid", "cut"), pts=[(276, 84, 9, -2), (278, 73, 9, -2), (280, 63, 9, -2)]),
    # the small rootlet across the left gaps, and its cut stub pointing up
    "left_link": dict(ends=("hid", "hid"), pts=[(44, 105, 5, 6), (58, 104, 6, 8), (72, 102, 6, 8), (86, 99, 6, 6)]),
    "left_stub": dict(ends=("hid", "cut"), pts=[(74, 104, 6, 8), (77, 88, 6, 8), (80, 74, 6, 8)]),
}

RING_C = (182.0, 142.0)           # middle of the ring's opening, in his picture


def neck_c(row):
    """Middle of the neck (upright picture column) where the roots gather into the binding, as painted."""
    return np.interp(row, [480, 500, 520, 540, 600], [740.0, 731.0, 723.0, 720.0, 718.0])


def neck_r(row):
    """Half the neck's width, as painted (the binding's wire left out)."""
    return np.interp(row, [480, 500, 520, 533, 560, 604], [60.0, 55.0, 48.0, 45.0, 42.0, 39.5])


def spline2d(P, step=1.0):
    """Catmull-Rom through points (columns: x, y, r, ...), sampled about every `step` px."""
    Q = np.r_[2 * P[:1] - P[1:2], P, 2 * P[-1:] - P[-2:-1]]
    out = []
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        n = max(2, int(np.ceil(np.hypot(*(p2[:2] - p1[:2])) / step)))
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2
                          + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(Q[-2:-1])
    return np.concatenate(out)


def fit_strands(m0, max_shift=6.0, rounds=4, log=print):
    """Nudge each hand-traced point (by at most max_shift px, radius by at most a quarter) so the strand
    sits on the picture's wood: each pixel it covers scores +1 on wood and -2.5 on black (background or
    a gap). Points in the neck are left alone."""
    from PIL import Image as _I, ImageDraw as _D
    H, W = m0.shape
    out = {}
    tot_shift = []
    for name, sp in STRANDS.items():
        P0 = np.asarray(sp["pts"], float); P = P0.copy()
        free = P0[:, 1] < 285
        def score(Pc):
            S = spline2d(Pc, 1.0)
            x0, y0 = int(max(0, (S[:, 0] - S[:, 2]).min() - 2)), int(max(0, (S[:, 1] - S[:, 2]).min() - 2))
            x1, y1 = int(min(W, (S[:, 0] + S[:, 2]).max() + 3)), int(min(H, (S[:, 1] + S[:, 2]).max() + 3))
            im = _I.new("L", (x1 - x0, y1 - y0), 0); d = _D.Draw(im)
            for x, y, r in S[:, :3]:
                d.ellipse([x - x0 - r, y - y0 - r, x - x0 + r, y - y0 + r], fill=255)
            c = np.asarray(im) > 0
            m = m0[y0:y1, x0:x1]
            return (c & m).sum() - 2.5 * (c & ~m).sum()
        best = score(P)
        for _ in range(rounds):
            moved = False
            for i in np.nonzero(free)[0]:
                for dx, dy, dr in [(2, 0, 0), (-2, 0, 0), (0, 2, 0), (0, -2, 0), (0, 0, 1), (0, 0, -1),
                                   (1, 1, 0), (1, -1, 0), (-1, 1, 0), (-1, -1, 0)]:
                    Q = P.copy(); Q[i, 0] += dx; Q[i, 1] += dy; Q[i, 2] += dr
                    if np.hypot(*(Q[i, :2] - P0[i, :2])) > max_shift or not (0.75 * P0[i, 2] <= Q[i, 2] <= 1.25 * P0[i, 2] + 0.5):
                        continue
                    sc = score(Q)
                    if sc > best:
                        best, P, moved = sc, Q, True
            if not moved:
                break
        tot_shift.append(np.hypot(*(P[:, :2] - P0[:, :2]).T).mean())
        out[name] = dict(sp, pts=[tuple(r) for r in P])
    log(f"  traced points nudged onto the picture's strands by {np.mean(tot_shift):.1f} px on average")
    return out


def dome(cu, ru):
    """The crown bulges a little toward the viewer in the middle and curves back at the outside;
    near the neck everything comes back to the staff's middle."""
    c0, r0 = o2u(*RING_C)
    d = np.hypot(cu - c0, ru - r0)
    fade = np.clip((520.0 - ru) / 60.0, 0, 1)
    return (12.0 - 27.0 * (d / 150.0) ** 2) * fade


def strand_path(pts, step):
    """A smooth path through the traced points, turned upright, in build units, with its radius."""
    P = np.asarray(pts, float)
    cu, ru = o2u(P[:, 0], P[:, 1])
    S = spline2d(np.c_[cu, ru, P[:, 2], P[:, 3]], step)
    z = dome(S[:, 0], S[:, 1]) + S[:, 3]
    # in the neck (where the roots gather into the binding) every strand is drawn in so it stays
    # inside the neck as painted: no root pokes out through the metal band
    nc = neck_c(S[:, 1]); dx = S[:, 0] - nc
    d = np.hypot(dx, z); lim = np.maximum(neck_r(S[:, 1]) - 2.0 - S[:, 2], 3.0)
    k = np.clip((S[:, 1] - 495.0) / 25.0, 0, 1)
    f = 1 - k * (1 - np.minimum(1, lim / np.maximum(d, 1e-6)))
    return np.c_[nc + dx * f, -S[:, 1], z * f], S[:, 2]


def end_shape(rad, path, ends):
    """Radius along the path with the ends shaped: 'round' closes in a dome, 'cut' is a flat sawn end
    with a small bevel, 'hid' is left as it is (it ends inside other wood)."""
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    r = rad.copy()
    for k, e in enumerate(ends):
        u = s if k == 0 else s[-1] - s
        R0 = rad[0] if k == 0 else rad[-1]
        if e == "round":
            q = np.clip(u / R0, 0, 1)
            r = np.where(u < R0, np.minimum(r, R0 * np.sqrt(q * (2 - q)) + 0.3), r)
        elif e == "cut":
            b = 2.0
            r = np.where(u < b, np.minimum(r, R0 - b + np.sqrt(np.clip(b * b - (b - np.clip(u, 0, b)) ** 2, 0, None))), r)
    return np.maximum(r, 0.3)


FOLD = np.radians(50.0)


def fold_angle(phi):
    """Where round a strand or the shaft a point is painted from: the picture shows the front well up to
    about 50 degrees either side; beyond that (the sides, which the picture only shows squeezed, and the
    back) the paint folds back into that front band, mirrored, so nothing is smeared."""
    a = np.abs(phi)
    return np.sign(phi) * np.where(a <= FOLD, a, FOLD - (a - FOLD) * FOLD / (np.pi - FOLD))


def tube_squeeze(path):
    from scipy.spatial import cKDTree
    tree = cKDTree(path); T = L.normalize(np.gradient(path, axis=0))
    def sq(V):
        k = tree.query(V)[1]; Pc, t = path[k], T[k]
        d = V - Pc; along = np.einsum("ij,ij->i", d, t)
        ez = np.array([0, 0, 1.0]) - t * t[:, 2:3]
        bad = np.linalg.norm(ez, axis=1) < 0.2
        ez[bad] = np.cross(t[bad], [1.0, 0, 0]); ez = L.normalize(ez)
        nin = L.normalize(np.cross(t, ez))
        dp = d - along[:, None] * t
        u, w = np.einsum("ij,ij->i", dp, nin), np.einsum("ij,ij->i", dp, ez)
        r, ph = np.hypot(u, w), fold_angle(np.arctan2(u, w))
        return Pc + along[:, None] * t + r[:, None] * (np.sin(ph)[:, None] * nin + np.cos(ph)[:, None] * ez)
    return sq


def turned_squeeze(cen):
    def sq(V):
        c = cen(-V[:, 1]); u, w = V[:, 0] - c, V[:, 2]
        r, ph = np.hypot(u, w), fold_angle(np.arctan2(u, w))
        return np.c_[c + r * np.sin(ph), V[:, 1], r * np.cos(ph)]
    return sq


def strand_part(name, spec, region, relief):
    path, rad = strand_path(spec["pts"], 0.7)
    r = end_shape(rad, path, spec["ends"])
    na = int(np.clip(2 * np.pi * rad.max() / 0.75, 36, 200))
    V, F = L.tube(path, r, n_around=na, up=[0, 0, 1])
    gpath, grad = strand_path(spec["pts"], max(7.0, 0.75 * float(np.mean(rad))))
    gr = end_shape(grad, gpath, spec["ends"])
    gna = int(np.clip(round(np.mean(rad) / 2.2), 5, 9))
    p = L.Part(name, V, F, fill="through", region=region, relief=relief, budget=10 ** 6,
               game=lambda: L.tube(gpath, gr, n_around=gna, up=[0, 0, 1]))
    p.centre_path, p.rad = path, rad
    p.squeeze = tube_squeeze(path)
    return p


def tube_cover(parts, shape):
    """Which picture pixels the traced strands cover (seen straight on)."""
    cov = np.zeros(shape, bool)
    H, W = shape
    for p in parts:
        for (x, y, _), r in zip(p.centre_path[::2], p.rad[::2]):
            c0, r0 = -y, x
            ri = int(r) + 1
            r_lo, r_hi = max(0, int(c0) - ri), min(H, int(c0) + ri + 2)
            c_lo, c_hi = max(0, int(r0) - ri), min(W, int(r0) + ri + 2)
            yy, xx = np.mgrid[r_lo:r_hi, c_lo:c_hi]
            cov[r_lo:r_hi, c_lo:c_hi] |= np.hypot(yy - c0, xx - r0) <= r
    return cov


# ------------------------------------------------------------------ turned parts with a free radius
def turned_free(name, r0, r1, cen, radius, region, budget, relief, step=0.6, n_theta=320, game_rows=40,
                game_theta=14, fill="through"):
    """Like kit.turned, but radius(row, theta) is any function (rope twist, knots). theta = 0 faces
    the viewer (+Z), theta = 90 degrees faces +X."""
    def make(rw, nt):
        V, F = L.revolve(-rw, lambda S, T: radius(-S, T), np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=nt)
        V[:, 0] += cen(-V[:, 1])
        return V, F
    V, F = make(np.arange(r0, r1 + step, step), n_theta)
    gr = np.linspace(r0, r1, game_rows)
    p = L.Part(name, V, F, fill=fill, region=region, budget=budget, relief=relief,
               game=lambda: make(gr, game_theta))
    p.squeeze = turned_squeeze(cen)
    return p


def capped(r, row, r0, r1, ea, eb):
    if ea:
        r = r - ea * (1 - np.sqrt(np.clip(1 - (np.clip((r0 + ea) - row, 0, ea) / ea) ** 2, 0, 1)))
    if eb:
        r = r - eb * (1 - np.sqrt(np.clip(1 - (np.clip(row - (r1 - eb), 0, eb) / eb) ** 2, 0, 1)))
    return np.maximum(r, 0.4)


def main(mode="build"):
    t0 = time.time()
    P = kit.Pic("r19-the-gnarled-oak-staff.png", angle=ANG, center=CEN, pad=PAD, thr=12,
                name=NAME if mode == "build" else None, save=(mode == "build"), mask_fn=staff_mask)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    TOP, BOT = P.top, P.bottom
    BIND0, BIND1 = 533.0, 604.0          # the metal band: top and bottom rows (upright picture)
    FER0 = 1857.0                         # top of the iron cap

    # ---- the shaft's middle line and width, row by row (below the binding)
    cen_s, rad_s = kit.row_table(P, 650, BOT, colmask=(cols > 640) & (cols < 800), smooth_c=41, smooth_r=9)

    def cen(row):
        row = np.asarray(row, float)
        k = np.clip((row - 600) / 60.0, 0, 1)
        return neck_c(row) * (1 - k) + cen_s(np.maximum(row, 650)) * k

    def rad0(row):
        row = np.asarray(row, float)
        k = np.clip((row - 590) / 70.0, 0, 1)
        inner = neck_r(row) - np.interp(row, [500, 533, 560], [10.0, 5.0, 3.0])   # the core inside the roots
        return inner * (1 - k) + rad_s(np.maximum(row, 650)) * k

    # ---- the crown
    crown_reg = M & (rows < BIND0 + 4)
    wire_zone = (rows > BIND0 - 6) & (rows < 660)
    gro = L.detail_map(P.R, P.M, 2.0, 9.0)            # the bigger bark grooves
    fitted = fit_strands(P.m0)
    crown = [strand_part(n, sp, crown_reg, [(P.det, 2.2), (gro, 4.0)]) for n, sp in fitted.items()]
    cov = tube_cover(crown, M.shape)
    resid = crown_reg & ~nd.binary_dilation(cov, iterations=2) & (rows < BIND0 - 2)
    resid = nd.binary_opening(resid, iterations=2)
    lab, n = nd.label(resid); sz = nd.sum(resid, lab, range(1, n + 1))
    # pieces left over: only solid ones, and none along the edge of the big opening (thin slivers there
    # would float in the opening)
    hl = nd.binary_fill_holes(M) & ~M; hlab, hn = nd.label(hl)
    opening = hlab == (1 + np.argmax(nd.sum(hl, hlab, range(1, hn + 1))))
    near_open = nd.binary_dilation(opening, iterations=4)
    big = [k + 1 for k in range(n) if sz[k] > 120 and nd.distance_transform_edt(lab == k + 1).max() > 4.0
           and not (near_open & (lab == k + 1)).any()]
    resid = np.isin(lab, big)
    print(f"  crown: {len(crown)} traced strands cover {100 * (cov & crown_reg).sum() / crown_reg.sum():.0f}% of the "
          f"crown's wood; {resid.sum()} px of solid leftovers to fill with rounded pieces")

    if mode == "overlay":
        x0, y0, x1, y1 = 590, 200, 905, 680
        im = Image.fromarray(P.R[y0:y1, x0:x1]).resize(((x1 - x0) * 3, (y1 - y0) * 3), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        cols_ = [(255, 255, 0), (0, 255, 255), (255, 0, 255), (0, 255, 0), (255, 128, 0), (128, 160, 255)]
        for i, p in enumerate(crown):
            c = cols_[i % len(cols_)]
            pa = p.centre_path
            tg = L.normalize(np.gradient(pa[:, :2], axis=0)); nrm = np.c_[-tg[:, 1], tg[:, 0]]
            for sg in (-1, 1):
                q = pa[:, :2] + sg * nrm * p.rad[:, None]
                d.line([((x - x0) * 3, (-y - y0) * 3) for x, y in q], fill=c, width=2)
            d.line([((x - x0) * 3, (-y - y0) * 3) for x, y in pa[:, :2]], fill=c, width=1)
            d.text(((pa[len(pa) // 2, 0] - x0) * 3, (-pa[len(pa) // 2, 1] - y0) * 3), p.name, fill=c)
        rr = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
        rr[resid[y0:y1, x0:x1]] = [255, 0, 0, 120]
        hole = ~M[y0:y1, x0:x1] & nd.binary_fill_holes(M)[y0:y1, x0:x1]
        rr[hole] = [0, 120, 255, 160]
        im = Image.alpha_composite(im.convert("RGBA"), Image.fromarray(rr).resize(im.size, Image.NEAREST))
        im.convert("RGB").save(SCRATCH + "overlay.png")
        print(SCRATCH + "overlay.png")
        return

    # ---- filler: crown wood the traced strands leave uncovered, as rounded pieces cut to the outline
    lab, n = nd.label(resid)
    for k in range(1, n + 1):
        mk = lab == k
        rr_, cc_ = np.nonzero(mk)
        z0 = float(dome(cc_.mean(), rr_.mean()))
        sdmax = float(nd.distance_transform_edt(mk).max())
        prof = kit.round_prof(max(3.0, min(9.0, sdmax * 1.2)))
        pp = kit.plate(f"fill{k}", mk, prof, 0.6, crown_reg, int(np.clip(mk.sum() / 18, 24, 160)), [(P.det, 1.8), (gro, 3.0)])
        pp.V[:, 2] += z0
        crown.append(pp)

    # ---- the shaft: round, as wide as the picture shows it, with a gentle two-strand rope twist and
    # the two knot eyes swelling out
    knots = []
    for (kx, ky) in [(470.0, 760.0), (643.0, 963.0)]:
        kc, kr = o2u(kx, ky)
        rk = float(rad0(kr))
        knots.append((float(kr), float(np.arcsin(np.clip((kc - cen(kr)) / rk, -1, 1)))))
    print("  knot eyes at rows " + ", ".join(f"{k[0]:.0f} ({np.degrees(k[1]):.0f} deg round from the front)" for k in knots))
    PITCH = 520.0
    SH0, SH1 = 522.0, FER0 + 8

    def shaft_r(row, T):
        base = rad0(row) - 0.8
        r = base * (1 + 0.035 * np.cos(2 * (T - 2 * np.pi * row / PITCH)))
        for kr, kt in knots:
            dT = np.angle(np.exp(1j * (T - kt)))
            r = r + 6.0 * np.exp(-((row - kr) ** 2 + (base * dT) ** 2) / (2 * 14.0 ** 2))
        return capped(r, row, SH0, SH1, 10.0, 0.0)
    shaft_reg = M & (rows > BIND1) & (rows < FER0)
    parts = list(crown)
    parts.append(turned_free("shaft", SH0, SH1, cen, shaft_r, shaft_reg, 1900, [(P.det, 1.8), (gro, 3.5)],
                             step=1.0, n_theta=360, game_rows=70, game_theta=14))

    # ---- the metal band under the wires
    band_r = lambda row: np.interp(row, [BIND0, BIND1], [43.0, 39.5])
    def band_rad(row, T):
        return capped(band_r(row) + 0 * T, row, BIND0, BIND1, 2.5, 2.5)
    band_reg = M & (rows >= BIND0 - 2) & (rows <= BIND1 + 2)
    parts.append(turned_free("band", BIND0, BIND1, cen, band_rad, band_reg, 220, [(P.det, 0.8)], step=0.5,
                             n_theta=360, game_rows=6, game_theta=18))

    # ---- the copper wire: six turns, each a round wire on a tilted loop. Read from the picture as
    # (row where it leaves the left edge, row at the right edge, row where it crosses the front)
    WIRES = [(580, 533, 541), (533, 606, 560), (600, 554, 561), (566, 612, 590), (588, 654, 601), (620, 596, 599)]
    RW = 2.6
    def surface(row):
        return np.where((row >= BIND0) & (row <= BIND1), band_r(row), rad0(row) * 1.035 + 1.0)
    wire_names = []
    for k, (yl, yr, ym) in enumerate(WIRES):
        yc = (yl + yr) / 2; aa = (yr - yl) / 2; bb = ym - yc
        def wpath(n, yc=yc, aa=aa, bb=bb):
            th = np.linspace(0, 2 * np.pi, n, endpoint=False)
            y = yc + aa * np.sin(th) + bb * np.cos(th)
            R = surface(y) + RW
            return np.c_[cen(y) + R * np.sin(th), -y, R * np.cos(th)]
        Vw, Fw = L.tube(wpath(900), RW, n_around=28, closed=True)
        pw = L.Part(f"wire{k}", Vw, Fw, fill="nearest", region=M & wire_zone, budget=160,
                    relief=[], game=lambda wpath=wpath: L.tube(wpath(26), RW, n_around=4, closed=True))
        parts.append(pw); wire_names.append(pw.name)

    # ---- the iron cap at the foot, with a flat end
    fc, fr = kit.row_table(P, FER0, BOT, colmask=(cols > 640) & (cols < 820), smooth_c=21, smooth_r=5)
    FR = float(np.median(fr(np.arange(FER0 + 8, BOT - 12))))
    print(f"  iron cap: {FR * 2:.0f} px across, rows {FER0:.0f} to {BOT}")
    fer_cen = lambda row: fc(np.clip(row, FER0 + 8, BOT - 12))
    def fer_rad(row, T):
        return capped(np.full_like(np.asarray(row, float), FR) + 0 * T, row, FER0, BOT - 4, 1.5, 3.0)
    parts.append(turned_free("ferrule", FER0, BOT - 4, fer_cen, fer_rad, M & (rows >= FER0 - 2), 220,
                             [(P.det, 0.9)], step=0.5, n_theta=320, game_rows=6, game_theta=18))

    # ---- copper colour for the wire where the picture behind it is not copper (its back, its edges)
    Rr = P.R.astype(float)
    cop = M & wire_zone & (h > 8) & (h < 32) & (s > 0.5) & (v > 0.35) & (Rr[..., 0] - Rr[..., 2] > 60)
    cop_col = np.median(P.R[cop].astype(float), 0)
    print(f"  copper colour read from {cop.sum()} px of the wire: {cop_col.round()}")

    band_px = M & (rows > BIND0 + 4) & (rows < BIND1 - 4) & (s < 0.33) & (v > 0.22)
    band_col = np.median(P.R[band_px].astype(float), 0)
    print(f"  grey-green band colour read from {band_px.sum()} px: {band_col.round()}")

    def post(parts):
        for p in parts:
            if p.name == "band":       # the band shows between the wires: where the picture behind a band
                C = p.C.astype(float)  # point is wire or wood, it takes the band's own grey-green
                mx, mn = C.max(1), C.min(1)
                grey = (mx - mn) / np.maximum(mx, 1) < 0.36
                k = np.clip((C @ [0.3, 0.55, 0.15]) / (band_col @ [0.3, 0.55, 0.15]), 0.6, 1.3)[:, None]
                p.C = np.where(grey[:, None], C, band_col[None] * k)
            if p.name.startswith("wire"):
                C = p.C.astype(float)
                lum = C @ [0.3, 0.55, 0.15]
                ok = (C[:, 0] - C[:, 2] > 55) & (C[:, 0] > 90)
                k = np.clip(lum / (cop_col @ [0.3, 0.55, 0.15]), 0.55, 1.35)[:, None]
                p.C = np.where(ok[:, None], C, cop_col[None] * k)

    # ---- save: the crown is the "blade" node
    rws = np.arange(TOP, BOT + 1)
    cline = np.array([np.nonzero(M[r])[0].mean() if M[r].any() else np.nan for r in rws])
    ok = ~np.isnan(cline)
    la, lb = np.polyfit(rws[ok], [(np.nonzero(M[r])[0].min() + np.nonzero(M[r])[0].max()) / 2 for r in rws[ok]], 1)
    lean = -np.arctan(la)
    print(f"  straight line through the whole staff leans {np.degrees(lean):.2f} degrees in the turned picture")
    ROT = np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    # 175 cm is measured on the model itself, from the top of the crown to the flat end of the iron cap
    ally = np.concatenate([(p.V @ ROT.T)[:, 1] for p in parts])
    scale = LENGTH_M / float(ally.max() - ally.min())
    foot_row = -float(np.concatenate([p.V[:, 1] for p in parts]).min())
    GRIP_ROW = float(foot_row - 1.18 / scale)
    origin = np.array([float(cen(GRIP_ROW)), -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    axis_col = lambda row: la * row + lb
    base_b = np.array([axis_col(BIND0), -BIND0, 0.0])
    crown_top = float(np.concatenate([(p.V @ ROT.T)[:, 1] for p in crown]).max())   # top of the crown (turned upright)
    tx = float(axis_col(TOP))
    tip_b = np.array([tx, (crown_top - ROT[1, 0] * tx) / ROT[1, 1], 0.0])      # on the staff's line, at the crown's top
    ring_c = np.r_[o2u(*RING_C), 0.0]; ring_c[1] *= -1; ring_c[2] = float(dome(*o2u(*RING_C)))
    crown_names = [p.name for p in crown]
    extra = dict(pic_view=dict(roll=round(ANG + float(np.degrees(lean)), 3)),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_half_width_base_m=round(float(band_r(BIND0) * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 crown_opening_centre_m=w(ring_c),
                 crown_opening_diameter_m=round(float(2 * np.sqrt(9432 / np.pi) * scale), 4),
                 catalog_id="R19", owner=None, kind="staff", group_label="Staffs",
                 origin="The grip point: the middle of the shaft 118 cm above the foot, about chest height, where "
                        "the main hand holds a walking staff (a slightly narrower stretch just above the shaft's first "
                        "swelling). The staff stands up +Y, crown at the top; the crown's ring opening faces +Z "
                        "(his painted side).",
                 size_note="175 cm from the top of the crown to the bottom of the iron cap (proposal). The crown is "
                           "about 28 cm across and 9 cm deep, its opening about 11 cm across; the shaft is 6 to 8 cm "
                           "thick, as painted. On a staff the \"blade\" (where the live effects play) is the crown: "
                           "everything above the metal binding.")
    # ---- the paint for the crown: the picture's black shadow cracks between the strands would paint
    # parts of the round strands near-black (they read as holes from other angles), so in the crown
    # those very dark pixels take the colour of the wood around them, kept a little darker
    pic = P.pic.astype(np.float32)
    lum = pic @ np.array([0.3, 0.55, 0.15], np.float32)
    good = (M & (lum > 55)).astype(np.float32)
    wsum = nd.gaussian_filter(good, 7) + 1e-4
    wood = np.stack([nd.gaussian_filter(pic[..., c] * good, 7) / wsum for c in range(3)], -1)
    dark = np.clip((60 - lum) / 40, 0, 1) * (rows < BIND0 + 10)
    pic = pic * (1 - dark[..., None]) + wood * 0.72 * dark[..., None]
    pic = np.clip(pic, 0, 255).astype(np.uint8)
    print(f"  crown shadow cracks repainted from the wood round them: {(dark[M] > 0.5).mean() * 100:.0f}% of the crown's px")
    kit.finish_nodes(NAME, TITLE, "blades", parts, L.Camera(), M.shape, pic, scale, origin, rot=ROT,
                     groups={"blade": crown_names, "hilt": None}, t0=t0, extra=extra, post=post)



if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "build")
