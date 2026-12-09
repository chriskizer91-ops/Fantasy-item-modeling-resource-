"""N1-p3 Faire Lantern (a prop from The Cutler's Stall): sculpt, paint, bake.

His picture: refs/n1-the-cutlers-stall/objects/faire-lantern.png, 515 x 724 px, on a dark plum background (not black),
with a faint warm halo round the globe. The cut-out is made by colour distance from the plum (more than 30 away);
the halo is fainter than that (at most 17 away), so it is left out and the outline is his painted edge. The middle of
the hanging ring stays open. A copy with the background painted black is saved for the proof sheet
(sheet-picture.png in the scratch folder). His file is never changed.

How the picture was read (numbers are pixels of his picture; Y is height in pixels above the middle of the globe):
  The camera. Seen from the front and a little from BELOW (not from above): every brass hoop arches UP in the
      middle (it meets the outline lower than it crosses the middle), the top collar's upper rim arches up, and the
      underside of the bottom collar's lower rim shows as a band that dips in the middle. The angle is steeper at the
      top than at the bottom, as when the eye is close below (at about the tassel): about 10 degrees at the hanging
      ring, 9 at the top collar, 6 at the middle of the globe and 3 at the bottom collar (fitted to the seven hoops,
      both collars and the outline). The model is painted through a camera that tips by that much at each height.
      The lantern is also turned 3 degrees: the flower window's centre is right of the middle (column 263; the
      globe's middle is column 249). The parts are not quite on one line in his picture (ring and cap centred on
      column 254, collars 251.5, globe 249.3, bead and tassel 254); the model is built on one straight axis and each
      part is painted from where he put it.
  The globe. Round in plan and flattened: 356 px across at its widest over the brass, its outline an ellipse 293 px
      tall as seen, which from 6 degrees below is a globe 292 px tall over the brass (0.82 as tall as wide). The paper
      lies 3.5 px inside the brass. At the top and the bottom the paper turns in under the collars (hidden in his view).
      Ribs: 12, running from collar to collar like lines of longitude. Six show at the front, at 25, 51 and 77 degrees
      either side of the flower window; so the flower window is twice as wide as the others (50 degrees) and the rest
      are 26 degrees. 12 ribs = two wide flower windows (front and back) and five narrow sprig panels on each side.
      Hoops: 7, at heights 108.8, 87.1, 50.4, -4.3, -55.5, -87.3 and -112.2 (fitted to where each crosses the middle).
      Ribs and hoops are brass strips 5.5 to 6 px wide standing 3 to 4 px proud of the paper, the hoops passing over
      the ribs, with a small domed rivet at each crossing on the five middle hoops (he painted bright dots there).
      The paper bulges very slightly (about 1 mm) between the ribs and hoops.
  The top. A brass ring 51 px across (tube 9.6 px thick, opening 32 px), facing the front, threaded through a small
      round knob; a turned cap under it (a stepped top 31 px across, then a bell flaring to 63 px), standing on the
      top collar: a rolled upper rim 155 px across, a pierced band 146 px across of linked ovals with a diamond, a
      rolled lower rim 164 px across and a lip 169 px across under it (the collar heights fitted to the dark lines
      he painted between its rims, row by row down the middle).
  The bottom. The bottom collar: rolled upper rim 158 px, pierced band 144 px, rolled lower rim 152 px (its underside
      shows). Under it a bell-shaped finial with eight leaves (93 px across at the top), a small disc and a neck.
  The charm (it hangs loose and would swing): a small brass cap, a plum bead 43 px across and 34 px tall, a brass
      collar with two rims, and the tassel: 16 cords round the outside and 8 inside, plum-pink with gold strands and
      gold ends, flaring from 33 px across under the collar to 85 px at the bottom, ending at slightly different lengths.
How it is painted: every part takes its colour from where his picture shows it, a few pixels inside its own outline.
  The paper panels he could not show are copied from the ones he painted most squarely: the back flower window is the
  front flower window turned half round; the three far sprig panels on each side are copies of the first sprig panel
  on that side (next to the flower). So the repeat round the lantern is: flower, five sprig panels, flower, five sprig
  panels (a proposal). The brass lines are taken out of the paper's paint first (filled from the paper beside them),
  because the brass ribs and hoops are real shape and carry their own paint. Ribs he could not see copy the nearest
  seen rib; hoops copy the seen stretch of the same hoop panel by panel; collars, cap, finial and bead copy their seen
  front (mirrored, so there is no seam); hidden tassel cords copy a seen cord at the same point of their length.
  The paper's turn-in under each collar (hidden, seen from below) copies the paper just below it, mirrored along the
  paper's curve (not by height, which smeared the nearly flat shoulders into spokes). The top of the top collar (never
  seen) is plain turned brass in rings, from the seen front of its upper rim. Turned parts copy a front stretch of 45
  degrees either way, mirrored, so the copies meet with no seam at the back.
  Fine relief (wear on the brass, the leaves on the finial, the cords' strands) is raised from his picture's light and
  dark after the colours are taken; the pierced bands are painted dark in the openings and sunk 2.5 px there, not cut
  through.
Glow: the paper (the "glow" part) glows its own painted colour, about a third as strongly at the rose-purple top and
  edges and fully in the bright amber low in the middle (strength follows how bright he painted it); none on the brass.
Texture: each part is unrolled flat here (turned parts round the axis, strips and cords along their length; the paper
  is cut under three ribs) and the pieces packed by xatlas: about two thirds of the texture used, against one third
  with lib17.uv_layout, so the paint is about 1.4 times sharper.
Size (proposal): the globe is 30 cm across at its widest (over the brass); everything else in his proportions, which
  makes the lantern about 55.5 cm from the top of the ring to the end of the tassel.
Origin (proposal): the inside top of the hanging ring (where a hook holds it) is 0,0,0; the lantern hangs below it
  (up is +Y); the flower window faces +Z. Nodes: "body" (all the brass), "glow" (the paper), "charm" (the bead's
  cap, the bead, its collar and the tassel), whose own origin is where it hangs from the finial.
Run: cd tools/props_01 && PYTHONDONTWRITEBYTECODE=1 flock /home/claude/work/props01/build.lock python3 itemN1p3_faire_lantern.py
     (N1P3_RES=0.4 for a quick light draft; N1P3_DEBUG=1 also writes check pictures of the reading to the scratch folder)
"""
import os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L
from cutout import load, bleed, save_cutout

NAME, TITLE = "n1-p3-faire-lantern", "Faire Lantern"
REL = "refs/n1-the-cutlers-stall/objects/faire-lantern.png"
SCR = "/home/claude/work/props01/n1-p3-faire-lantern"
RES = float(os.environ.get("N1P3_RES", "1"))
DEBUG = bool(os.environ.get("N1P3_DEBUG"))
GLOBE_M = 0.30                     # proposal: the globe is 30 cm across at its widest, over the brass
BG = np.array([29.0, 5.0, 22.0])   # his plum background

# ---- the camera that took the picture: front, 3 degrees turned, looking up from below by 6 degrees at the middle of
# the globe, more at the top and less at the bottom (elevation = E0 + EK * Y degrees; negative = from below)
E0, EK, YAW = -6.0, -0.0175, 3.0
OX, OY = 251.5, 276.1              # picture column of the model's axis, picture row of the middle of the globe

# ---- shape numbers (picture pixels)
AP, BP = 174.5, 142.7              # the paper: half width and half height of the flattened globe
EDGES = np.array([-155, -129, -103, -77, -51, -25, 25, 51, 77, 103, 129, 155], float)   # the 12 ribs (degrees)
HOOPS = [108.8, 87.1, 50.4, -4.3, -55.5, -87.3, -112.2]
RIB_W, RIB_H, HOOP_W, HOOP_H, SINK = 5.5, 3.1, 6.0, 3.9, 1.5
RIVET_HOOPS = [1, 2, 3, 4, 5]
PAPER_TOP, PAPER_BOT = 114.5, -119.5
RING_Y, RING_R, RING_T = 234.2, 21.0, 4.8
HANG_Y = RING_Y + RING_R - RING_T  # inside top of the ring
BALL = (216.65, 9.4, 8.85)         # knob: height, half width, half height
PIVOT_Y = -200.1                   # bottom of the finial, top of the charm
BEAD = (-224.05, 21.5, 17.0)
CORD_TOP = -249.0
# the tassel's outline as painted (height, half width)
TASSEL = np.array([(-249, 13.0), (-254, 16.5), (-257, 19.0), (-263, 21.5), (-275, 25.0), (-286.9, 27.5),
                   (-298.9, 29.5), (-310.9, 31.5), (-322.9, 33.5), (-334.9, 34.5), (-346.9, 36.5), (-358.9, 38.5),
                   (-370.9, 39.5), (-382.9, 42.5), (-395, 43.5), (-410, 44.0)])
N_OUT, N_IN = 16, 8
# where each part is in his picture, left or right of the model's axis (pixels)
DX = {"top": 2.5, "collar": 0.0, "globe": -2.2, "finial": 1.5, "charm": 2.5}


class BentCam:
    """His camera: like lib17.Camera (orthographic) but its look-up angle changes with height."""
    def __init__(self):
        e = np.radians(E0); ps = np.radians(YAW)
        Rx = np.array([[1, 0, 0], [0, np.cos(e), -np.sin(e)], [0, np.sin(e), np.cos(e)]])
        Ry = np.array([[np.cos(ps), 0, np.sin(ps)], [0, 1, 0], [-np.sin(ps), 0, np.cos(ps)]])
        self.R, self.s, self.ox, self.oy = Rx @ Ry, 1.0, OX, OY

    def project(self, V):
        V = np.asarray(V, float)
        ps = np.radians(YAW); cp, sp = np.cos(ps), np.sin(ps)
        X = cp * V[:, 0] + sp * V[:, 2]; Z = -sp * V[:, 0] + cp * V[:, 2]; Y = V[:, 1]
        e = np.radians(E0 + EK * Y)
        cy = Y * np.cos(e) - Z * np.sin(e); cz = Y * np.sin(e) + Z * np.cos(e)
        return X + OX, OY - cy, cz

    def view_dir_world(self):
        return self.R.T @ np.array([0, 0, 1.0])


# ------------------------------------------------------------------ the cut-out
def lantern_mask(img):
    """Colour distance from the plum background (the halo is fainter than the threshold); pin-holes filled, the ring's
    opening kept."""
    d = np.sqrt(((img.astype(np.float32) - BG) ** 2).sum(-1))
    m = nd.binary_opening(d > 30, iterations=1)
    m = kit.largest(nd.binary_closing(m, iterations=1))
    holes = nd.binary_fill_holes(m) & ~m
    lab, n = nd.label(holes)
    if n:
        sz = nd.sum(holes, lab, range(1, n + 1))
        ring_hole = lab[40, 254]
        small = np.zeros(n + 1, bool); small[1:] = sz < 250
        small[ring_hole] = False
        m = m | small[lab]
    return m


# ------------------------------------------------------------------ helpers
def softmin(a, b, k):
    return -k * np.logaddexp(-a / k, -b / k)


def paper_r(Y):
    """Radius of the paper at height Y: the flattened globe, turned in under the two collars."""
    Y = np.asarray(Y, float)
    s = AP * np.sqrt(np.clip(1 - (Y / BP) ** 2, 1e-6, 1))
    r = softmin(s, 74.0 + 9.0 * (113.8 - Y), 2.0)
    return softmin(r, 70.0 + 6.0 * (Y + 119.0), 3.0)


def paper_dr(Y, h=0.05):
    return (paper_r(Y + h) - paper_r(Y - h)) / (2 * h)


def mirror_Y(Y, top, bot, k=0.6):
    """The paper's turn-in under each collar is hidden in his picture: a point there takes the paint of the point
    reflected (along the paper's curve, shortened by k) back across the last seen height (`top`, `bot`). Measured
    along the curve, so the nearly flat shoulders are not smeared into spokes."""
    Y = np.asarray(Y, float)
    Yd = np.linspace(PAPER_TOP + 3.0, PAPER_BOT - 3.0, 4000); rd = paper_r(Yd)
    sd = np.r_[0, np.cumsum(np.hypot(np.diff(rd), np.diff(Yd)))]
    s = np.interp(-Y, -Yd, sd)
    st, sb = np.interp(-top, -Yd, sd), np.interp(-bot, -Yd, sd)
    s2 = np.where(Y > top, st + k * (st - s), np.where(Y < bot, sb - k * (s - sb), s))
    return np.where((Y > top) | (Y < bot), np.interp(s2, sd, Yd), Y)


def panel_of(phi):
    """Which of the 12 panels an angle (degrees, 0 = front, + toward +X) is in, and how far across it (0..1)."""
    p = (np.asarray(phi, float) + 155.0) % 360.0 - 155.0
    k = np.clip(np.searchsorted(EDGES, p, side="right") - 1, 0, 11)
    left = EDGES[k]; right = np.where(k == 11, 205.0, EDGES[np.minimum(k + 1, 11)])
    return k, (p - left) / (right - left), p


def paper_src_phi(phi):
    """Panels he could not show copy a painted one: the back flower window <- the front one turned half round; the
    three far sprig panels on each side <- the first sprig panel on that side. Seen panels keep their own paint."""
    k, u, p = panel_of(phi)
    out = p.copy()
    out = np.where(k == 11, p - 180.0, out)
    out = np.where((k >= 8) & (k <= 10), 25.0 + 26.0 * u, out)
    out = np.where(k <= 2, -51.0 + 26.0 * u, out)
    return out


def fold(phi, w):
    """Mirror an angle back and forth into -w..w (a seen stretch copied round a turned part with no seam). w is
    rounded so that 4w goes into 360 a whole number of times (else there is a jump at the back)."""
    w = 90.0 / max(1, round(90.0 / w))
    t = (np.asarray(phi, float) + w) % (4 * w)
    return np.where(t < 2 * w, t, 4 * w - t) - w


def rot_y(V, dphi_deg):
    a = np.radians(dphi_deg); c, s = np.cos(a), np.sin(a)
    return np.c_[c * V[:, 0] + s * V[:, 2], V[:, 1], -s * V[:, 0] + c * V[:, 2]]


def phi_of(V):
    return np.degrees(np.arctan2(V[:, 0], V[:, 2]))


def turned_squeeze(w, dx, y_mirror=None, prof=None):
    """Paint source for a turned part: its point turned into the seen front stretch (-w..w), moved dx to where he
    painted the part; y_mirror=(Y0, prof): points below Y0 (hidden) take the paint of the point as far above Y0."""
    def sq(V):
        ph = phi_of(V)
        Q = rot_y(V, fold(ph, w) - ph)
        if y_mirror is not None:
            y0 = y_mirror
            lo = Q[:, 1] < y0
            if lo.any():
                ys = 2 * y0 - Q[lo, 1]
                r0 = np.hypot(Q[lo, 0], Q[lo, 2]); r1 = np.interp(ys, prof[1][::-1], prof[0][::-1]) if prof[1][0] > prof[1][-1] else np.interp(ys, prof[1], prof[0])
                k = np.where(r0 > 1e-6, r1 / np.maximum(r0, 1e-6), 1.0)
                Q[lo, 0] *= k; Q[lo, 2] *= k; Q[lo, 1] = ys
        Q[:, 0] += dx
        return Q
    return sq


def lid_squeeze(base):
    """The top face of the top collar never shows in his picture (it is seen from below): it takes plain brass from
    the seen front of the upper rolled rim, in rings (as turned brass is), from a narrow stretch of the front so no
    pattern repeats round it."""
    def sq(V):
        Q = base(V)
        r = np.hypot(V[:, 0], V[:, 2]); lid = (V[:, 1] > 170.8) & (r < 72.0)
        if lid.any():
            a = np.radians(np.interp(r[lid], [30.0, 72.0], [-25.0, 25.0]))
            ph = np.radians(0.25 * fold(phi_of(V[lid]), 60))
            rr, yy = 72.5 + 5.0 * np.cos(a), 166.5 + 5.0 * np.sin(a)
            Q[lid] = np.c_[rr * np.sin(ph) + DX["collar"], yy, rr * np.cos(ph)]
        return Q
    return sq


def lathe_prof(pts, n_theta, rmod=None):
    pts = np.asarray(pts, float)
    return L.lathe(pts[:, 0], pts[:, 1], len(pts), [0, 0, 0], n_theta=n_theta, rmod=rmod)


def resample(pts, step):
    """Points along a profile polyline (r, Y) about `step` apart (keeping the corners)."""
    pts = np.asarray(pts, float)
    out = [pts[0]]
    for a, b in zip(pts[:-1], pts[1:]):
        n = max(1, int(np.ceil(np.hypot(*(b - a)) / step)))
        for t in np.linspace(0, 1, n + 1)[1:]:
            out.append(a + (b - a) * t)
    return np.array(out)


def arc(cx, cy, rad, a0, a1, n=24):
    t = np.radians(np.linspace(a0, a1, n))
    return np.c_[cx + rad * np.cos(t), cy + rad * np.sin(t)]


def sweep(P, Nrm, secu, secv, closed_path=False, closed_sec=True, cap=True):
    """A bar of cross-section (secu across, secv up from the surface) swept along path P lying on a surface with
    normal Nrm at each point."""
    P = np.asarray(P, float)
    T = (np.roll(P, -1, 0) - np.roll(P, 1, 0)) if closed_path else np.gradient(P, axis=0)
    T = L.normalize(T)
    N = L.normalize(Nrm - T * np.einsum("ij,ij->i", Nrm, T)[:, None])
    B = np.cross(T, N)
    ns, nj = len(P), len(secu)
    V = (P[:, None] + secu[None, :, None] * B[:, None] + secv[None, :, None] * N[:, None]).reshape(-1, 3)
    ids = np.arange(ns * nj).reshape(ns, nj)
    if closed_path:
        A, C = ids, np.roll(ids, -1, 0)
    else:
        A, C = ids[:-1], ids[1:]
    if closed_sec:
        a, b, c, d = A, np.roll(A, -1, 1), C, np.roll(C, -1, 1)
    else:
        a, b, c, d = A[:, :-1], A[:, 1:], C[:, :-1], C[:, 1:]
    F = np.r_[np.c_[a.ravel(), c.ravel(), b.ravel()], np.c_[b.ravel(), c.ravel(), d.ravel()]]
    if cap and not closed_path and closed_sec:
        p0 = len(V); V = np.r_[V, V[ids[0]].mean(0, keepdims=True), V[ids[-1]].mean(0, keepdims=True)]
        F = np.r_[F, np.c_[np.full(nj, p0), ids[0], np.roll(ids[0], -1)],
                  np.c_[np.full(nj, p0 + 1), np.roll(ids[-1], -1), ids[-1]]]
    cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    mid = P + N * (secv.max() + secv.min()) / 2
    near = cKDTree(mid).query(cen)[1]
    if (np.einsum("ij,ij->i", fn, cen - mid[near]) < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return V, F


def bar_section(w, h, sink, n, p=3.5):
    """Rounded-top bar: half width w/2, from `sink` below the surface to h above it."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    u = (w / 2) * np.sign(c) * np.abs(c) ** (2 / p)
    v = (h - sink) / 2 + (h + sink) / 2 * np.sign(s) * np.abs(s) ** (2 / p)
    return u, v


def bar_section_game(w, h, sink):
    """Game version: the two sides and a flat top (no bottom: it sits in the paper; the round shows in the normal map)."""
    return (np.array([-w / 2, -w / 2, w / 2, w / 2]), np.array([-sink, h * 0.92, h * 0.92, -sink]))


def rib_path(phi_deg, n):
    """A rib's line on the paper, top collar to bottom collar, about evenly spaced along it."""
    Y = np.linspace(PAPER_TOP - 0.3, PAPER_BOT + 0.3, 4000)
    r = paper_r(Y)
    s = np.r_[0, np.cumsum(np.hypot(np.diff(r), np.diff(Y)))]
    Ys = np.interp(np.linspace(0, s[-1], n), s, Y)
    return Ys


def surf_pts(Y, phi_deg):
    r = paper_r(Y); ph = np.radians(phi_deg)
    P = np.c_[r * np.sin(ph), Y, r * np.cos(ph)]
    dr = paper_dr(Y)
    N = L.normalize(np.c_[np.sin(ph) * np.ones_like(Y), -dr, np.cos(ph) * np.ones_like(Y)])
    return P, N


# ------------------------------------------------------------------ the parts
def build_parts(det, bandrel):
    parts = []
    R = RES

    def add(p, node, dx, squeeze=None, weight=1.0):
        p.node, p.dx, p.weight = node, dx, weight
        p.squeeze = squeeze if squeeze is not None else (lambda V, dx=dx: V + np.array([dx, 0, 0]))
        parts.append(p)
        return p

    # ---- the paper (glow): the flattened globe, turned in under the collars, bulging slightly between ribs and hoops
    Yd = np.linspace(PAPER_TOP, PAPER_BOT, 6000); rd = paper_r(Yd)
    sd = np.r_[0, np.cumsum(np.hypot(np.diff(rd), np.diff(Yd)))]
    nrow = int(440 * R)
    Yrow = np.interp(np.linspace(0, sd[-1], nrow), sd, Yd)
    hy = np.array([PAPER_TOP] + HOOPS + [PAPER_BOT])

    def bulge(Y, T):
        k, u, _ = panel_of(np.degrees(T))
        j = np.clip(np.searchsorted(-hy, -Y) - 1, 0, len(hy) - 2)
        v = (hy[j] - Y) / (hy[j] - hy[j + 1])
        return 1.1 * np.sin(np.pi * np.clip(u, 0, 1)) * np.sin(np.pi * np.clip(v, 0, 1)) ** 0.7

    def paper_mesh(Ys, thetas):
        """Lathe of the paper through the given heights and angles (radians)."""
        S, T = np.meshgrid(Ys, thetas, indexing="ij")
        r = paper_r(S) + bulge(S, T)
        V = np.stack([r * np.sin(T), S, r * np.cos(T)], -1).reshape(-1, 3)
        ns, nt = S.shape
        ids = np.arange(ns * nt).reshape(ns, nt)
        a, b, c, d = ids[:-1], np.roll(ids[:-1], -1, 1), ids[1:], np.roll(ids[1:], -1, 1)
        F = np.r_[np.c_[a.ravel(), c.ravel(), b.ravel()], np.c_[b.ravel(), c.ravel(), d.ravel()]]
        cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
        if (np.einsum("ij,ij->i", fn, cen * np.array([1, 0, 1])) < 0).mean() > 0.5:
            F = F[:, [0, 2, 1]]
        return V, F

    thetas = np.radians(np.linspace(-180, 180, int(840 * R), endpoint=False))
    V, F = paper_mesh(Yrow, thetas)
    # game: 4 columns per narrow panel and 8 per flower window, rows through every hoop
    gth = []
    for k in range(12):
        lo = EDGES[k]; hi = 205.0 if k == 11 else EDGES[k + 1]
        n = 8 if k in (5, 11) else 4
        gth += list(np.linspace(lo, hi, n + 1)[:-1])
    gth = np.radians(np.array(gth))
    grow = [PAPER_TOP, 112.0]
    for a, b in zip(hy[1:-1], hy[2:]):
        grow += list(np.linspace(a, b, 5 if a - b > 45 else (4 if a - b > 30 else 3))[:-1])
    grow += [-112.2, -115.5, -117.8, PAPER_BOT]
    grow = np.unique(np.round(np.array(grow), 2))[::-1]

    def paper_sq(V):
        ph = phi_of(V); Y = V[:, 1]
        ps = paper_src_phi(ph)
        Ys = mirror_Y(Y, 106.0, -118.0)
        r = paper_r(Ys); a = np.radians(ps)
        return np.c_[r * np.sin(a) + DX["globe"], Ys, r * np.cos(a)]

    p = L.Part("paper", V, F, fill="through", budget=3000, relief=[],
               game=lambda: paper_mesh(grow, gth))
    add(p, "glow", DX["globe"], paper_sq, weight=1.15)

    # ---- ribs: 12 brass strips on the paper
    su, sv = bar_section(RIB_W, RIB_H, SINK, max(8, int(28 * R) // 2 * 2))
    gu, gv = bar_section_game(RIB_W, RIB_H, SINK)
    rib_src = {25: 25, 51: 51, 77: 51, 103: 51, 129: 25, 155: 25}
    for e in EDGES:
        Ys = rib_path(e, int(420 * R))
        P, N = surf_pts(Ys, np.full_like(Ys, e))
        V, F = sweep(P, N, su, sv)
        Yg = np.unique(np.r_[rib_path(e, 14), np.array(HOOPS)])[::-1]

        def g(Yg=Yg, e=e):
            Pg, Ng = surf_pts(Yg, np.full_like(Yg, e))
            return sweep(Pg, Ng, gu, gv, closed_sec=False, cap=False)

        src = np.sign(e) * rib_src[int(abs(e))]

        def sq(V, e=e, src=src):
            Q = rot_y(V, src - e)
            Y = Q[:, 1]
            hi = Y > 110.0; lo = Y < -117.0
            if hi.any() or lo.any():
                ys = mirror_Y(Y, 110.0, -117.0)
                r0 = np.hypot(Q[:, 0], Q[:, 2]); k = (paper_r(ys) + (r0 - paper_r(Y))) / np.maximum(r0, 1e-6)
                Q = np.c_[Q[:, 0] * k, ys, Q[:, 2] * k]
            Q[:, 0] += DX["globe"]
            return Q
        add(L.Part(f"rib_{int(e)}", V, F, fill="through", budget=200, relief=[(det, 0.3)], game=g),
            "body", DX["globe"], sq, weight=0.9)

    # ---- hoops: 7 brass strips round the globe, passing over the ribs; rivets at the crossings
    hu, hv = bar_section(HOOP_W, HOOP_H, SINK, max(8, int(20 * R) // 2 * 2))
    gu, gv = bar_section_game(HOOP_W, HOOP_H, SINK)
    for j, Yh in enumerate(HOOPS):
        n = int(900 * R)
        ph = np.linspace(-180, 180, n, endpoint=False)
        P, N = surf_pts(np.full(n, Yh), ph)
        V, F = sweep(P, N, hu, hv, closed_path=True)
        if j in RIVET_HOOPS:
            Vs, Fs = [V], [F]; off = len(V)
            for e in EDGES:
                Pc, Nc = surf_pts(np.array([Yh]), np.array([e]))
                top = Pc[0] + Nc[0] * (HOOP_H - 0.4)
                Tt = L.normalize(np.cross([0, 1.0, 0], Nc[0]))
                sv_ = np.linspace(0, 1.9, int(10 * R) + 4)
                Vr, Fr = L.revolve(sv_, lambda S, T: 3.0 * np.sqrt(np.clip(1 - (S / 1.9) ** 2, 0, 1)) + 0.02,
                                   top, Nc[0], Tt, n_theta=int(28 * R) + 8)
                Vs.append(Vr); Fs.append(Fr + off); off += len(Vr)
            V, F = np.concatenate(Vs), np.concatenate(Fs)
        gph = np.linspace(-180, 180, 40, endpoint=False)

        def g(Yh=Yh, gph=gph):
            Pg, Ng = surf_pts(np.full(len(gph), Yh), gph)
            return sweep(Pg, Ng, gu, gv, closed_path=True, closed_sec=False)

        def sq(V):
            ph = phi_of(V); Q = rot_y(V, paper_src_phi(ph) - ph); Q[:, 0] += DX["globe"]; return Q
        add(L.Part(f"hoop_{j}", V, F, fill="through", budget=300, relief=[(det, 0.3)], game=g),
            "body", DX["globe"], sq, weight=0.9)

    # ---- the top: ring, knob, cap
    nth = int(40 * R) + 8
    th = np.linspace(0, 2 * np.pi, int(600 * R), endpoint=False)
    path = np.c_[RING_R * np.sin(th), RING_Y + RING_R * np.cos(th), np.zeros_like(th)]
    V, F = L.tube(path, RING_T, n_around=nth, closed=True, up=[0, 0, 1])
    gp = path[::max(1, len(path) // 28)]
    add(L.Part("ring", V, F, fill="through", budget=400, relief=[(det, 0.4)],
               game=lambda gp=gp: L.tube(gp, RING_T, n_around=8, closed=True, up=[0, 0, 1])), "body", DX["top"])
    V, F = L.ellipsoid([0, BALL[0], 0], [BALL[1], BALL[2], BALL[1]], n=int(180 * R) + 24)
    add(L.Part("knob", V, F, fill="through", budget=150, relief=[(det, 0.3)],
               game=lambda: L.ellipsoid([0, BALL[0], 0], [BALL[1], BALL[2], BALL[1]], n=14)),
        "body", DX["top"], turned_squeeze(60, DX["top"]))
    cap = np.array([(0, 207.4), (9.0, 207.2), (11.0, 207.0), (13.0, 206.2), (14.5, 205.0), (15.3, 203.6), (15.6, 202.0),
                    (16.0, 200.6), (16.4, 199.6), (17.2, 199.2), (18.0, 198.8), (20.5, 197.8), (22.5, 196.8),
                    (24.5, 194.7), (26.0, 192.7), (26.5, 190.6), (27.5, 188.6), (29.5, 186.5), (30.5, 184.5),
                    (31.5, 182.4), (32.5, 178.0), (33.2, 174.5), (33.5, 171.8), (0, 171.6)])
    capd = resample(cap, 0.8 / R)
    V, F = lathe_prof(capd, int(520 * R), None)
    add(L.Part("cap", V, F, fill="through", budget=500, relief=[(det, 0.6)],
               game=lambda: lathe_prof(cap[[0, 1, 3, 5, 7, 8, 10, 12, 14, 16, 18, 20, 22, 23]], 20)), "body", DX["top"],
        turned_squeeze(60, DX["top"], y_mirror=182.4, prof=(cap[1:-1, 0], cap[1:-1, 1])))

    # ---- top collar: rolled upper rim, pierced band, rolled lower rim
    def top_collar(na):
        return np.r_[[[0.0, 171.5]], np.c_[np.linspace(12, 66, 3), np.full(3, 171.5)],
                     arc(72.5, 166.5, 5.0, 90, -90, na), [[70.0, 161.5], [70.0, 135.0]],
                     arc(77.5, 130.5, 4.5, 90, -90, max(4, na - 2)), [[75.8, 124.8]],
                     arc(79.5, 118.5, 5.0, 75, -100, na), [[62.0, 113.5], [0.0, 113.5]]]
    tc = top_collar(20)
    tcd = resample(tc, 1.5 / R)
    V, F = lathe_prof(tcd, int(720 * R))
    tcg = top_collar(5)
    tcg = np.r_[tcg[:1], tcg[4:]]
    add(L.Part("top_collar", V, F, fill="through", budget=900, relief=[(det, 0.5)],
               game=lambda tcg=tcg: lathe_prof(tcg, 28)), "body", DX["collar"], lid_squeeze(turned_squeeze(60, DX["collar"])))
    band = np.c_[np.full(int(40 * R) + 6, 73.2), np.linspace(162.0, 130.0, int(40 * R) + 6)]
    V, F = lathe_prof(band, int(720 * R))
    add(L.Part("top_band", V, F, fill="through", budget=200, relief=[(bandrel, 1.0)],
               game=lambda band=band: lathe_prof(band[[0, len(band) // 2, -1]], 28)), "body", DX["collar"],
        turned_squeeze(60, DX["collar"]))

    # ---- bottom collar
    def bottom_collar(na):
        return np.r_[[[0.0, -117.2]], np.c_[np.linspace(12, 68, 3), np.full(3, -117.2)],
                     arc(73.5, -123.0, 5.8, 90, -90, na), [[69.0, -128.8], [69.0, -156.0]],
                     arc(70.5, -162.0, 6.0, 90, -110, na + 2), [[60.0, -169.5], [50.0, -171.3], [0.0, -171.5]]]
    bc = bottom_collar(20)
    bcd = resample(bc, 1.5 / R)
    V, F = lathe_prof(bcd, int(720 * R))
    bcg = bottom_collar(5)
    bcg = np.r_[bcg[:1], bcg[4:]]
    add(L.Part("bottom_collar", V, F, fill="through", budget=900, relief=[(det, 0.5)],
               game=lambda bcg=bcg: lathe_prof(bcg, 28)), "body", DX["collar"], turned_squeeze(60, DX["collar"]))
    band = np.c_[np.full(int(40 * R) + 6, 72.0), np.linspace(-128.0, -156.5, int(40 * R) + 6)]
    V, F = lathe_prof(band, int(720 * R))
    add(L.Part("bottom_band", V, F, fill="through", budget=200, relief=[(bandrel, 1.0)],
               game=lambda band=band: lathe_prof(band[[0, len(band) // 2, -1]], 28)), "body", DX["collar"],
        turned_squeeze(60, DX["collar"]))

    # ---- finial: bell with eight leaves, a disc and a neck
    fin = np.array([(0, -171.5), (46.5, -171.5), (46.0, -174.1), (43.5, -177.0), (39.0, -180.0), (34.5, -182.1),
                    (28.5, -185.1), (22.5, -187.0), (19.5, -188.1), (16.2, -188.6), (15.8, -189.5), (15.6, -191.5),
                    (14.8, -192.4), (12.5, -193.5), (11.2, -195.0), (10.5, -197.1), (9.0, -198.6), (7.0, -199.8),
                    (6.5, -200.1), (0, -200.1)])
    find = resample(fin, 0.8 / R)

    def leaves(I, T, Ys):
        y = Ys[I]
        w = np.clip((y + 188.0) / 16.0, 0, 1)
        return 2.6 * np.sin(np.pi * w) ** 0.8 * np.cos(4 * T) ** 2
    V, F = L.lathe(find[:, 0], find[:, 1], len(find), [0, 0, 0], n_theta=int(600 * R),
                   rmod=lambda I, T: leaves(I, T, find[:, 1]))
    add(L.Part("finial", V, F, fill="through", budget=700, relief=[(det, 1.4)],
               game=lambda: lathe_prof(fin[[0, 1, 2, 4, 6, 8, 9, 11, 13, 15, 17, 19]], 24)),
        "body", DX["finial"], turned_squeeze(60, DX["finial"]))

    # ---- the charm: cap, bead, collar, tassel
    cc = np.array([(0, PIVOT_Y), (5.8, PIVOT_Y), (6.6, -200.6), (6.9, -202.5), (7.2, -204.5), (7.6, -206.1),
                   (9.0, -207.2), (11.0, -208.0), (12.0, -208.6), (11.0, -209.2), (0, -209.5)])
    ccd = resample(cc, 0.4 / R)
    V, F = lathe_prof(ccd, int(320 * R))
    add(L.Part("bead_cap", V, F, fill="through", budget=150, relief=[(det, 0.3)],
               game=lambda: lathe_prof(cc[[0, 1, 3, 5, 6, 8, 10]], 16)), "charm", DX["charm"], turned_squeeze(60, DX["charm"]))
    V, F = L.ellipsoid([0, BEAD[0], 0], [BEAD[1], BEAD[2], BEAD[1]], n=int(220 * R) + 40)
    add(L.Part("bead", V, F, fill="through", budget=500, relief=[(det, 0.25)],
               game=lambda: L.ellipsoid([0, BEAD[0], 0], [BEAD[1], BEAD[2], BEAD[1]], n=20)),
        "charm", DX["charm"], turned_squeeze(50, DX["charm"]), weight=1.1)
    tcl = np.array([(0, -239.0), (11.0, -239.0), (13.5, -240.5), (15.5, -242.0), (17.2, -243.5), (17.8, -245.0),
                    (17.6, -246.5), (16.8, -247.5), (17.4, -248.5), (18.0, -250.0), (17.6, -251.8), (16.8, -253.2),
                    (15.5, -254.2), (0, -254.6)])
    tcld = resample(tcl, 0.4 / R)
    V, F = lathe_prof(tcld, int(400 * R))
    add(L.Part("tassel_collar", V, F, fill="through", budget=350, relief=[(det, 0.4)],
               game=lambda: lathe_prof(tcl[[0, 1, 3, 5, 7, 8, 9, 11, 13]], 20)), "charm", DX["charm"], turned_squeeze(60, DX["charm"]))

    # tassel cords: 16 round the outside, 8 inside, each a round cord from inside the collar to its own end
    rng = np.random.default_rng(13)
    cords = []
    for k in range(N_OUT):
        thc = -YAW + 22.5 * k
        f = rng.uniform(0, 1)
        yend = -386.0 - 15.0 * (0.4 + 0.6 * f) * (0.5 + 0.5 * abs(np.cos(np.radians(thc + YAW))))
        cords.append(("out", thc, yend, 1.0))
    for k in range(N_IN):
        thc = -YAW + 11.25 + 45.0 * k
        cords.append(("in", thc, -378.0 - 8.0 * rng.uniform(0, 1), 0.9))
    cam_ang = lambda t: (t + YAW + 180.0) % 360.0 - 180.0
    outs = [(i, c[1]) for i, c in enumerate(cords) if c[0] == "out"]

    def centre(kind, thc, Y, rc):
        Re = np.interp(-Y, -TASSEL[:, 0], TASSEL[:, 1])
        rr = Re - rc
        if kind == "in":
            rr = 0.55 * rr
        a = np.radians(thc)
        return np.c_[rr * np.sin(a), Y, rr * np.cos(a)]

    def cord_r(t, kind):
        r = 3.4 + 2.5 * t
        r = r * (1 + 0.10 * np.clip((t - 0.9) / 0.1, 0, 1))
        return r * (0.9 if kind == "in" else 1.0)

    vcam = L.normalize(np.array([BentCam().view_dir_world()[0], 0.0, BentCam().view_dir_world()[2]]))
    for i, (kind, thc, yend, _) in enumerate(cords):
        n = int(max(60, (CORD_TOP - yend) / 0.6) * R) + 20
        Ys = np.linspace(CORD_TOP, yend, n)
        t = (Ys - CORD_TOP) / (yend - CORD_TOP)
        rc = cord_r(t, kind)
        Pth = centre(kind, thc, Ys, rc)
        tip = np.clip((t - 0.975) / 0.025, 0, 1)
        rad = rc * np.sqrt(np.clip(1 - tip ** 2, 0.0004, 1))

        def radf(tt, q, rad=rad):
            return np.interp(tt[:, 0], np.linspace(0, 1, len(rad)), rad)[:, None] * np.ones_like(q)
        V, F = L.tube(Pth, radf, n_around=int(20 * R) + 6, up=[0, 0, 1])
        sel = np.unique(np.r_[np.linspace(0, n - 1, 7).round().astype(int), n - 3, n - 1])

        def g(P=Pth[sel], rr=rad[sel]):
            return L.tube(P, lambda tt, q: np.interp(tt[:, 0], np.linspace(0, 1, len(rr)), rr)[:, None] * np.ones_like(q),
                          n_around=5, up=[0, 0, 1])
        # paint: a hidden cord copies a seen cord at the front (same point of its length); the half facing away is
        # painted as the half facing the camera
        ca = cam_ang(thc)
        ca_f = ca if abs(ca) <= 90 else np.sign(ca) * (180 - abs(ca))
        ca_f = np.clip(ca_f, -50, 50)
        pj = min(outs, key=lambda o: abs(cam_ang(o[1]) - ca_f))[0]
        pk, pth_, pend, _ = cords[pj]

        def sq(V, kind=kind, thc=thc, yend=yend, pth_=pth_, pend=pend):
            Y = V[:, 1]
            tt = np.clip((Y - CORD_TOP) / (yend - CORD_TOP), 0, 1)
            C0 = centre(kind, thc, Y, cord_r(tt, kind))
            o = rot_y(V - C0, pth_ - thc)
            on = o @ vcam
            o = o - 2 * np.minimum(on, 0)[:, None] * vcam[None, :]
            Yp = CORD_TOP + tt * (pend - CORD_TOP)
            C1 = centre("out", pth_, Yp, cord_r(tt, "out"))
            Q = C1 + o
            Q[:, 0] += DX["charm"]
            return Q
        add(L.Part(f"cord_{i}", V, F, fill="through", budget=120, relief=[(det, 0.5)], game=g),
            "charm", DX["charm"], sq, weight=0.7)

    # how each game part is unrolled flat for the texture (see rect_layout)
    tt = np.linspace(0, np.pi, 64)
    ell = lambda c, rx, ry: np.c_[rx * np.sin(tt), c - ry * np.cos(tt)]
    turn = {"paper": (np.c_[paper_r(grow), grow], [-155.0, -51.0, 51.0]),     # the paper is cut under three ribs
            "knob": (ell(BALL[0], BALL[1], BALL[2]), None), "cap": (cap, None), "top_collar": (tcg, None),
            "top_band": (np.array([[73.2, 162.0], [73.2, 130.0]]), None), "bottom_collar": (bcg, None),
            "bottom_band": (np.array([[72.0, -128.0], [72.0, -156.5]]), None), "finial": (fin, None),
            "bead_cap": (cc, None), "bead": (ell(BEAD[0], BEAD[1], BEAD[2]), None), "tassel_collar": (tcl, None)}
    for p in parts:
        if p.name in turn:
            p.uvinfo = dict(kind="turn", prof=turn[p.name][0], cuts=turn[p.name][1])
        elif p.name.startswith("rib_"):
            p.uvinfo = dict(kind="grid", nj=4, ci=False, cj=False, caps=False)
        elif p.name.startswith("hoop_"):
            p.uvinfo = dict(kind="grid", nj=4, ci=True, cj=False, caps=False)
        elif p.name == "ring":
            p.uvinfo = dict(kind="grid", nj=8, ci=True, cj=True, caps=False)
        elif p.name.startswith("cord_"):
            p.uvinfo = dict(kind="grid", nj=5, ci=False, cj=True, caps=True)
    return parts, cords


def id_buffer(parts, cam, shape):
    zb = np.full(shape, -np.inf, np.float32); ib = np.full(shape, -1, np.int32)
    H, W = shape
    for i, p in enumerate(parts):
        pts = np.r_[p.V, p.V[p.F].mean(1)]
        c, r, z = cam.project(pts)
        c = c + getattr(p, "dx", 0.0) - 0.5; r = r - 0.5
        zp = np.full(shape, -np.inf, np.float32)
        for dc in (0, 1):
            for dr in (0, 1):
                ci = np.clip(np.floor(c).astype(int) + dc, 0, W - 1); ri = np.clip(np.floor(r).astype(int) + dr, 0, H - 1)
                np.maximum.at(zp, (ri, ci), z.astype(np.float32))
        win = zp > zb
        zb[win] = zp[win]; ib[win] = i
    return ib


def inpaint(img, hole, sigma=1.2):
    """Fill `hole` pixels from the nearest pixels outside it, then soften inside the hole."""
    idx = nd.distance_transform_edt(hole, return_distances=False, return_indices=True)
    out = img[idx[0], idx[1]].astype(np.float32)
    soft = np.stack([nd.gaussian_filter(out[..., k], sigma) for k in range(3)], -1)
    out[hole] = soft[hole]
    return out


def prof_s(prof, r, y):
    """Distance along a turned part's profile (r, y polyline) of the points (r, y): each is put on its nearest segment."""
    P = np.asarray(prof, float); A, D = P[:-1], np.diff(P, axis=0)
    L2 = np.maximum((D ** 2).sum(1), 1e-12)
    Q = np.c_[r, y]
    t = np.clip(((Q[:, None, :] - A[None]) * D[None]).sum(2) / L2[None], 0, 1)
    d = ((Q[:, None, :] - (A[None] + t[..., None] * D[None])) ** 2).sum(2)
    k = d.argmin(1)
    cum = np.r_[0, np.cumsum(np.sqrt(L2))]
    return cum[k] + t[np.arange(len(Q)), k] * np.sqrt(L2[k])


def rect_layout(parts, GV, GF, GL, size=1024, pad=4, maxw=560.0):
    """The texture layout, made here instead of with lib17.uv_layout (xatlas filled only about a third of the
    texture with these turned shapes, so the paint came out softer than his picture). Each turned part is unrolled
    round the axis (in pieces at most `maxw` long, cut at the back or the sides; the paper is cut under three ribs,
    where the cut cannot show); each strip, ring and cord is unrolled along its length and round its section. The
    pieces are then packed by xatlas (about two thirds of the texture used instead of one third).
    Returns (vmap, idx, uv) as lib17.uv_layout does, faces in the same order."""
    charts = []
    for li, p in enumerate(parts):
        fi = np.nonzero(GL == li)[0]
        F = GF[fi]; off = int(F.min()); Fl = F - off
        V = GV[off:off + int(Fl.max()) + 1]
        info, w = p.uvinfo, p.weight
        if info["kind"] == "turn":
            r = np.hypot(V[:, 0], V[:, 2]); th = np.arctan2(V[:, 0], V[:, 2])
            sv = prof_s(info["prof"], r, V[:, 1])
            cuts = info["cuts"]
            if cuts is None:
                n = max(1, int(np.ceil(2 * np.pi * r.max() * w / maxw)))
                cuts = [180.0 + 360.0 * k / n + (180.0 / n if n % 2 == 0 else 0.0) for k in range(n)]
            cuts = np.sort((np.radians(np.asarray(cuts, float)) + np.pi) % (2 * np.pi) - np.pi)
            C = V[Fl].mean(1); thc = np.arctan2(C[:, 0], C[:, 2])
            piece = (np.searchsorted(cuts, thc, side="right") - 1) % len(cuts)
            for k in range(len(cuts)):
                sel = np.nonzero(piece == k)[0]
                if not len(sel):
                    continue
                hi = cuts[k + 1] if k + 1 < len(cuts) else cuts[0] + 2 * np.pi
                mid = (cuts[k] + hi) / 2
                fl = Fl[sel]
                dth = (th[fl] - mid + np.pi) % (2 * np.pi) - np.pi
                rr = r[fl]
                axis = rr < 1e-6
                wrap = (np.where(axis, -9, dth).max(1) - np.where(axis, 9, dth).min(1)) > np.pi
                dth = np.where(wrap[:, None] & (dth < 0), dth + 2 * np.pi, dth)
                if axis.any():
                    m = np.where(axis, np.nan, dth)
                    dth = np.where(axis, np.nanmean(m, axis=1, keepdims=True), dth)
                uv = np.stack([dth * rr * w, sv[fl] * w], -1)
                charts.append((fi[sel], uv))
        else:
            nj, ci, cj = info["nj"], info["ci"], info["cj"]
            ns = (len(V) - (2 if info["caps"] else 0)) // nj
            G = V[:ns * nj].reshape(ns, nj, 3)
            Gj = np.concatenate([G, G[:, :1]], 1) if cj else G
            U = np.c_[np.zeros(ns), np.cumsum(np.linalg.norm(np.diff(Gj, axis=1), axis=2), 1)]
            Gi = np.concatenate([G, G[:1]], 0) if ci else G
            W = np.r_[np.zeros((1, nj)), np.cumsum(np.linalg.norm(np.diff(Gi, axis=0), axis=2), 0)]
            grid = Fl < ns * nj
            i = np.where(grid, Fl // nj, -1); j = np.where(grid, Fl % nj, -1)
            if cj:
                j = np.where((j == 0) & ((j == nj - 1).any(1, keepdims=True)), nj, j)
            if ci:
                i = np.where((i == 0) & ((i == ns - 1).any(1, keepdims=True)), ns, i)
            ig, jg = np.maximum(i, 0), np.maximum(j, 0)
            u = U[ig % ns, jg]; v = W[ig, jg % nj]
            if (~grid).any():          # tube end caps: the middle point sits just inside the end of the strip
                cen = ~grid
                um = np.where(grid, u, 0).sum(1) / np.maximum(grid.sum(1), 1)
                vm = np.where(grid, v, 0).sum(1) / np.maximum(grid.sum(1), 1)
                inward = np.where(vm < W.max() / 2, 0.3, -0.3)
                u = np.where(cen, um[:, None], u); v = np.where(cen, (vm + inward)[:, None], v)
            uv = np.stack([u * w, v * w], -1)
            npc = max(1, int(np.ceil(W.max() * w / maxw)))
            ipc = np.minimum((np.where(grid, i, 10 ** 6).min(1) * npc) // max(ns, 1), npc - 1)
            for k in range(npc):
                sel = np.nonzero(ipc == k)[0]
                if len(sel):
                    charts.append((fi[sel], uv[sel]))
    # each piece moved to its own place, then xatlas only packs them (it keeps the pieces as they are; the parts'
    # weights go in through the positions, as lib17.uv_layout does)
    tex = np.zeros((len(GF), 3, 2))
    for c, (fsel, uv) in enumerate(charts):
        tex[fsel] = uv - uv.reshape(-1, 2).min(0) + np.array([4000.0 * c, 0.0])
    corners = np.c_[GF.reshape(-1, 1), np.round(tex.reshape(-1, 2), 4)]
    uniq, inv = np.unique(corners, axis=0, return_inverse=True)
    vmap0 = uniq[:, 0].astype(np.int64); idx0 = inv.reshape(-1, 3).astype(np.int64)
    GW = GV.copy()
    for li, p in enumerate(parts):
        sel = np.unique(GF[GL == li]); c = GV[sel].mean(0)
        GW[sel] = c + (GV[sel] - c) * p.weight
    import xatlas
    at = xatlas.Atlas()
    at.add_mesh(GW[vmap0].astype(np.float32), idx0.astype(np.uint32), uvs=(uniq[:, 1:] / 1000.0).astype(np.float32))
    co = xatlas.ChartOptions(); co.use_input_mesh_uvs = True
    po = xatlas.PackOptions(); po.resolution = size; po.padding = pad; po.bilinear = True; po.bruteForce = True
    at.generate(co, po)
    vm2, idx, uvs = at[0]
    vmap = vmap0[vm2.astype(np.int64)]
    U = uvs * size; e1, e2 = U[idx[:, 1]] - U[idx[:, 0]], U[idx[:, 2]] - U[idx[:, 0]]
    used = np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]).sum() / 2 / size ** 2
    print(f"  texture layout: {len(charts)} unrolled pieces, {100 * used:.0f}% of the texture used")
    return vmap, idx.astype(np.int64), uvs.astype(np.float64)


def finish(parts, cam, shape, pic, pic_paper, scale, origin, groups, pivots, extra, t0):
    """Paint, raise relief, colour, glow, thin, bake (each part with its own share of the texture), save."""
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    for p in parts:      # colours first, from the picture (the paper from the copy with the brass lines taken out)
        src = pic_paper if p.node == "glow" else pic
        p.C = L.bilinear(src.astype(np.float32), p.src[:, 0], p.src[:, 1])
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)
    for p, v0 in zip(parts, V0):    # the bake looks colours up by where each point was before the relief was raised,
        p.V = v0                    # so sunk openings keep their dark paint; the raised surface's directions are kept
    paper = [p for p in parts if p.node == "glow"][0]
    lum = (paper.C @ np.array([0.3, 0.55, 0.15])) / 255
    s = np.clip((lum - 0.38) / 0.5, 0, 1) ** 1.4
    paper.emissive = (0.35 + 0.65 * s).astype(np.float32)
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    layout = rect_layout(parts, GV, GF, GL, 1024)
    g = L.bake(parts, GV, GF, GL, 1024, layout=layout)
    M = np.eye(3) * scale
    g2 = L.transform_game(g, M, -(M @ np.asarray(origin, float)))
    names = [p.name for p in parts]
    gidx = {k: [names.index(n) for n in v] for k, v in groups.items()}
    piv = {k: kit.to_world(v, origin, scale) for k, v in pivots.items()}
    os.makedirs(kit.OUTROOT, exist_ok=True)
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, pivots=piv, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="props", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0),
                pivots_m={k: [round(float(x), 4) for x in v] for k, v in piv.items()})
    info.update(extra)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    print(info)
    if DEBUG:
        Image.fromarray(g["color"]).save(os.path.join(SCR, "tex_color.png"))
        if g["emissive"] is not None:
            Image.fromarray(g["emissive"]).save(os.path.join(SCR, "tex_glow.png"))
        Image.fromarray(g["normal"]).save(os.path.join(SCR, "tex_normal.png"))
    return info, g, paper


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    img = load(REL)
    M = lantern_mask(img)
    save_cutout(NAME, img, M)
    Image.fromarray((img * M[..., None]).astype(np.uint8)).save(os.path.join(SCR, "sheet-picture.png"))
    pic = bleed(img, M, 2)
    H, W = M.shape
    cam = BentCam()
    # relief maps from his picture's light and dark
    det = L.detail_map(img, M, 1.0, 4.0).astype(np.float32)
    lumi = img.astype(np.float32) @ np.array([0.3, 0.55, 0.15]) / 255
    dark = np.clip((0.40 - nd.gaussian_filter(lumi, 0.7)) / 0.22, 0, 1)
    bandrel = (0.8 * L.detail_map(img, M, 0.8, 3.0) - 2.5 * dark).astype(np.float32)

    parts, cords = build_parts(det, bandrel)
    print(f"  {len(parts)} parts built ({time.time() - t0:.0f}s)")

    # where each part is seen in his picture (the frontmost part at each pixel), and the regions its paint may use
    ib = id_buffer(parts, cam, M.shape)
    names = [p.name for p in parts]
    idx_of = lambda pred: [i for i, n in enumerate(names) if pred(n)]
    lines = np.isin(ib, idx_of(lambda n: n.startswith(("rib_", "hoop_"))))
    globe = np.isin(ib, idx_of(lambda n: n == "paper" or n.startswith(("rib_", "hoop_")))) & M
    core = nd.binary_erosion(M, iterations=3)
    paper_reg = globe & core
    pic_paper = inpaint(pic, nd.binary_dilation(lines, iterations=2) & globe)
    cord_ids = idx_of(lambda n: n.startswith("cord_"))
    cord_reg = np.isin(ib, cord_ids) & M
    line_reg = lines & M
    for i, p in enumerate(parts):
        if p.name == "paper":
            p.region = paper_reg
        elif p.name.startswith(("rib_", "hoop_")):
            p.region = line_reg
        elif p.name.startswith("cord_"):
            p.region = cord_reg
        else:
            own = (ib == i) & M
            er = nd.binary_erosion(own, iterations=1)
            p.region = er if er.sum() > 0.5 * own.sum() and er.any() else own
            if not p.region.any():
                p.region = None
    if DEBUG:
        rng = np.random.default_rng(0); pal = rng.integers(60, 255, (len(parts) + 1, 3)); pal[-1] = 0
        Image.fromarray(pal[ib].astype(np.uint8)).save(os.path.join(SCR, "dbg_ids.png"))
        ov = img.copy(); ov[lines & M] = (0.5 * ov[lines & M] + [0, 127, 127]).astype(np.uint8)
        Image.fromarray(ov).resize((W * 2, H * 2), Image.LANCZOS).save(os.path.join(SCR, "dbg_lines.png"))
        Image.fromarray(np.clip(pic_paper, 0, 255).astype(np.uint8)).save(os.path.join(SCR, "dbg_paper.png"))
        mm = img.copy(); mm[~M] = (mm[~M] * 0.3 + [0, 90, 0]).astype(np.uint8)
        Image.fromarray(mm).resize((W * 2, H * 2)).save(os.path.join(SCR, "dbg_mask.png"))

    # size and origin
    hoop_r = max(paper_r(np.array([y]))[0] + HOOP_H for y in HOOPS)
    scale = GLOBE_M / (2 * hoop_r)
    origin = np.array([0.0, HANG_Y, 0.0])
    w = lambda pnt: [round(float(x), 4) for x in kit.to_world(pnt, origin, scale)]
    ring_top = RING_Y + RING_R + RING_T
    tassel_end = min(c[2] for c in cords)
    groups = {"body": [p.name for p in parts if p.node == "body"], "glow": ["paper"],
              "charm": [p.name for p in parts if p.node == "charm"]}
    pivot = np.array([0.0, PIVOT_Y, 0.0])
    cm = lambda px: round(px * scale * 100, 1)
    # the light: brightness-weighted middle of the paper as painted (front), on the axis
    extra = dict(
        catalog_id="N1-p3", kind="lantern", group_label="Props",
        origin=("The inside top of the hanging ring, where a hook would hold it, is 0,0,0; the lantern hangs below it "
                "(up is +Y); the painted flower window faces +Z. The charm (bead and tassel) has its own origin where "
                "it hangs from the bottom of the finial."),
        size_note=(f"Proposal: the globe is 30 cm across at its widest (over the brass) and {cm(113.5 + 117.2)} cm "
                   f"tall between the collars; everything else as he painted it: {cm(ring_top - tassel_end)} cm from the top of the ring to "
                   f"the end of the tassel; ring {cm(2 * (RING_R + RING_T))} cm across; top collar {cm(2 * 84.5)} cm "
                   f"across at its lower rim, bottom collar {cm(2 * 79.3)} cm; bead {cm(2 * BEAD[1])} cm; tassel {cm(-254 - tassel_end)} cm long."),
        hang_point=[0.0, 0.0, 0.0], top_point=w([0, ring_top, 0]), base_point=w(pivot),
        tassel_end=w([0, tassel_end, 0]),
        charm_pivot=w(pivot), charm_rest_direction=[0.0, -1.0, 0.0],
        sides=12, view_elevation_deg=E0,
        view_note=("Seen from 6 degrees BELOW the middle of the globe (10 at the ring, 3 at the bottom collar), "
                   "turned 3 degrees; the hoops arch up in the middle."),
        pic_view=dict(tilt=E0),
        glow_note="the paper globe glows its own painted colour, brightest low in the middle where he painted it brightest",
    )

    info, g, paper = finish(parts, cam, M.shape, pic, pic_paper, scale, origin, groups, {"charm": pivot}, extra, t0)
    # glow numbers from the painted paper
    lum = (paper.C @ np.array([0.3, 0.55, 0.15])) / 255
    top = lum >= np.percentile(lum[paper.vis], 95)
    col = paper.C[top & paper.vis].mean(0)
    wgt = (np.clip(lum - 0.5, 0, None) ** 2) * paper.vis
    yc = float((paper.V[:, 1] * wgt).sum() / max(wgt.sum(), 1e-9))
    info.update(glow_center=w([0, yc, 0]), glow_radius_m=round(float(AP * scale), 3),
                glow_color="#%02x%02x%02x" % tuple(int(round(x)) for x in np.clip(col, 0, 255)))
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    print("  glow", info["glow_center"], info["glow_color"], f"total {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
