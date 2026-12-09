"""U5-p3 Foxfire Lantern (a hanging lantern on a wall bracket): sculpt, paint, bake.

How his picture was read (picture pixels; 1 px is about 0.32 mm at the proposed size):
  The view   The lantern is seen almost level, painted with a little perspective: the upper band curves UP in the
             middle (seen from about 7.5 degrees below), the lower band and the flange curve down (seen from about
             3 degrees above). So each height is painted from its own slight angle (the table S_ROWS / S_VALS below,
             read from the curves of the dome ring, dome band, both wide bands and the flange). Rows on the outline
             (the sides) give the true heights; the front of a band sits a little higher or lower in the picture.
             The lantern is turned 4 degrees about its upright axis: the front pane's middle is 13 px right of the
             axis (the posts beside it are about 104 px left and 130 px right of the axis at col 606).
  Sides      SIX, not eight: one full pane faces the viewer, the two panes beside it show at half width (they face
             60 degrees away) and the outermost posts stand right on the outline (the posts fit a hexagon with posts
             227 px out, turned 4 degrees). No further slivers are painted.
  From the top down (rows on the outline):
    big ring    a real open ring: 77 px to the middle of a wire 29 px thick, centre (596, 110). He painted it 168 px
                wide and about 188 px tall, so it is turned 25 degrees about the upright (its right side going back).
    bracket     a flat forged iron strap: its upper left end is a flat round eye lying level (cols 615-707, rows
                65-97); the big ring passes down through the eye's hole with about 4 px to spare all round. The strap
                runs from the eye to the right, arcs down the right side, has a riveted plate with two big rivets on
                its upright part (rows 252-414), and ends in a small upturned curl. Its depth is not in the picture:
                22 px (7 mm) chosen, the plate 6 px proud of it. It lies 27 px (9 mm) behind the lantern's axis, where
                the turned big ring passes, and is read as reaching to a wall on the right (+X). Bracket, eye and big
                ring are the "mount" part.
    small ring  links the big ring to the ball knob: 42 px to the middle of a wire 21 px thick, turned 38 degrees the
                other way (its right side comes forward and passes in front of the big ring, as painted). The two
                rings are then about 63 degrees apart, enough for one to hang in the other: it hangs 1.5 px clear of
                the big ring and passes into the knob. Part of the body (it does not swing on its own).
    knob        a ball, radius 23 px, on the cap.
    cap         a small dome with a rounded brim (radius 80 px at rows 300-304).
    vent        a round collar, radius 64 px, rows 314-350, with 12 upright slots: painted dark and sunk a little
                (not cut through).
    roof        a ring at the dome's top (rows 354-368), the dome (radius 100 to 198 px) with six raised ribs over
                the posts and two round holes per panel (painted dark, sunk a little, not cut through), the dome's
                lower band with six studs, then the wide upper band (radius 250 px, rows 495-541) with six ball studs
                over the posts. Moss on the right shoulder is paint and relief.
    body        six riveted posts (26 x 18 px) at the corners, each with two ball studs; six flat panes. Each pane's
                opening is traced from his front pane (ARCH_L, made even left to right): straight sides, a cusp, a
                side lobe, a second cusp and a round top lobe, with rounded corners at the foot. A cusped frame 13 px
                wide stands round the arch down to the lower cusps, a sill runs along the foot, both on a thin plate;
                the glass sits behind; a little ball stud sits above each arch.
    glow        the six glass panes: everything he painted behind the glass (the wavy green fire, the yellow-white
                glow at the foot of the middle pane) is painted on the pane. The glow map follows his brightness.
                All six panes carry the front pane's glass and fire, turned round the axis: the three hidden ones and
                also the two side panes (he painted those softer and paler, at half width, and turned to face the
                viewer they were muddy). From his angle the side panes show the front fire squeezed to half width.
                The frames, plates and posts of the side panes keep their own paint.
    base        the wide lower band (radius 252 px, rows 909-958) with six studs; a bowl with raised flat leaves and
                pointed hollows between them (cut 6 px deep where his picture shows them: about 56 and 15 degrees
                left of the front pane, 12 and 53 degrees right; round the back they follow the paint's turn, two
                per panel); a flat flange (radius 165 px); three ball feet under its rim (two show, at the sides; the
                third is behind); a turned finial with a ring, a collar and a ball (radius 28.5 px, bottom row 1207).
  Hidden sides: round parts keep his paint up to 72 degrees round from the front on the left and 60 on the right (his
  right side carries a purple rim light); beyond that each point copies the same place one, two or three panels
  round (60, 120, 180 degrees), so posts, ribs, studs and hollows line up; the seams are blended. The back of the
  bracket copies its front straight through (its rivets go through, so the back has rivet heads too); its edges take
  their colour from just inside his outline, not from the purple rim light on it.
Size (proposal): the lantern is 34 cm from the top of its small ring to the bottom of the finial ball; the bracket
and big ring in proportion as painted.
Origin: the point the lantern hangs from (the top of the small ring's hole, where it hangs on the big ring), y = 0
there, the lantern below, up +Y, his painted front toward +Z. Nodes: body, glow, mount.
"""
import os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L

NAME, TITLE, CAT = "u5-p3-foxfire-lantern", "Foxfire Lantern", "U5-p3"
REL = "refs/u5-the-peat-cutters-hut/objects/foxfire-lantern.png"
SCR = "/home/claude/work/props01/u5-p3-foxfire-lantern"
MODE = os.environ.get("FOX_MODE", "full")          # "overlay": only build and draw the parts over his picture
LANTERN_M = 0.34                                   # proposal: top of the small ring to the bottom of the finial

CX = 606.0                                         # the lantern's upright axis (picture column)
YAW = 4.0                                          # degrees the hexagon is turned (front pane faces 4 degrees right)
# how far below (-) or above (+) each height is seen: row on the picture -> slope (picture rows per unit of depth)
S_ROWS = [200, 360, 510, 940, 1060, 1260]
S_VALS = [-0.06, -0.115, -0.135, 0.05, 0.066, 0.066]

# big ring: centre (col, row), radius to the wire's middle, wire radius, and its turn about the upright (degrees, its
# right side going back): he painted it 168 px wide and about 188 px tall, so it is not flat to the viewer
BR_C, BR_R, BR_T, BR_B = (596.0, 110.0), 77.0, 14.5, 25.0
SR_R, SR_T, SR_A = 42.0, 10.5, 38.0                # small ring, turned 38 degrees the other way (its right side forward)
REST_GAP = 1.5                                     # px between the small ring and the big ring where it hangs
HANG_ROW = BR_C[1] + BR_R - BR_T - REST_GAP        # the small ring's inner top: it hangs from the big ring here
SR_C = (600.0, HANG_ROW + SR_R - SR_T)
KNOB = (602.0, 234.0, 23.0)
EYE_X, EYE_TOP, EYE_BOT, EYE_RO, EYE_RI = 661.0, 65.0, 97.0, 46.0, 30.0
MOUNT_Z = -27.0                                    # the bracket lies 27 px behind the lantern's axis, where the turned
                                                   # big ring passes (centred in the eye's hole)
STRAP_HALF, PLATE_STEP = 11.0, 6.0
RIVETS = [(877.0, 306.0, 15.0), (883.0, 378.0, 14.0)]

A_GLASS = 192.0                                    # distance of the glass from the axis at the middle of a pane
# the front pane's opening, traced from his picture (col, row), left half from the glass's foot up to the arch's top;
# the right half is its mirror (his right half measures the same within 2 px): straight sides, a cusp, a side lobe,
# a second cusp, the top lobe
ARCH_L = [(520, 893), (520, 645), (524, 640), (531, 637), (528, 630), (527, 620), (527, 610), (530, 600),
          (535, 592), (543, 585), (552, 582), (561, 583), (568, 586), (570, 573), (575, 562), (585, 554),
          (600, 549.5), (619.4, 547.5)]
NICHES = (-56.0, -14.5, 12.5, 53.0)                # the bowl's hollows his picture shows (degrees round from the
NICHE_HW, NICHE_D = 21.0, 6.0                      # front pane), their half width (px of arc) and depth (px)
COPY_FRONT = {"glass"}                             # pane parts painted from the front pane on all five other panes
CORNER_R = 20.0                                    # the glass's rounded bottom corners
FRAME_W = 13.0                                     # width of the cusped frame round the arch
POST_RO, POST_HW, POST_HD = 236.0, 13.0, 9.0       # posts: outer face radius, half width, half depth
ROW_TOPBAND_BOT, ROW_BOTBAND_TOP = 544.0, 905.0
OWN_DEG = (72.0, 60.0)                             # round parts keep their own paint this far round from the front
                                                   # (left, right: his right side carries a purple rim light that
                                                   # would smear round the side)


def s_of_row(row):
    return np.interp(row, S_ROWS, S_VALS)


class PaintCam(L.Camera):
    """How his picture sees a point: col = x, row = -y + z * s(row). Depth along the (slightly tilted) view."""
    def __init__(self):
        super().__init__(np.eye(3), 1.0, 0.0, 0.0)

    def project(self, V):
        s = s_of_row(-V[:, 1])
        return V[:, 0].copy(), -V[:, 1] + V[:, 2] * s, V[:, 2] + (V[:, 1] + 700.0) * s

    def dirs(self, V):
        s = s_of_row(-V[:, 1])
        d = np.c_[np.zeros_like(s), s, np.ones_like(s)]
        return d / np.linalg.norm(d, axis=1, keepdims=True)


def _visible(V, N, cam, zb, tol):
    """lib17.visible, but facing is tested against the view direction at each point's own height."""
    c, r, z = cam.project(V)
    H, W = zb.shape
    ci = np.clip(np.round(c).astype(int), 0, W - 1); ri = np.clip(np.round(r).astype(int), 0, H - 1)
    nz = np.einsum("ij,ij->i", N, cam.dirs(V)) if hasattr(cam, "dirs") else (N @ cam.R.T)[:, 2]
    inside = (c >= 0) & (c < W) & (r >= 0) & (r < H)
    return inside & (nz > 0.02) & (z >= zb[ri, ci] - tol), c, r


L.visible = _visible                               # used by lib17.paint (work-round inside this script)
CAM = PaintCam()


# ------------------------------------------------------------------ small geometry helpers
def rotY(V, ang):
    """Turn points round the lantern's axis by ang (radians, + turns +Z toward +X)."""
    V = np.asarray(V, float).copy()
    ang = np.broadcast_to(ang, (len(V),))
    x = V[:, 0] - CX; z = V[:, 2]; c, s = np.cos(ang), np.sin(ang)
    V[:, 0] = CX + x * c + z * s; V[:, 2] = z * c - x * s
    return V


def as_painted(V):
    """Points laid out in his picture's rows at depth z -> world: moved up or down by z * s(row), so that his slight
    perspective shows them where he painted them (used for the rings and the bracket, which are not at depth 0)."""
    V = np.array(V, float)
    V[:, 1] += V[:, 2] * s_of_row(-V[:, 1])
    return V


def phi_of(V):
    return np.degrees(np.arctan2(V[:, 0] - CX, V[:, 2]))


def round_rot(V):
    """For a round part: 0 where his picture shows it well, else the turn (radians) onto the same place one, two or
    three panels round."""
    phi = phi_of(V)
    k = np.round((phi - YAW) / 60.0)
    own = np.where(phi < 0, -phi <= OWN_DEG[0], phi <= OWN_DEG[1])
    return np.where(own, 0.0, np.radians(-60.0 * k))


def round_map(V):
    return rotY(V, round_rot(V))


def row_y(row):
    return -np.asarray(row, float)


def prof_resample(rows, rads, step=1.0):
    """A turned profile (rows, radii) resampled along its length every `step` px."""
    rows = np.asarray(rows, float); rads = np.asarray(rads, float)
    seg = np.r_[0, np.cumsum(np.hypot(np.diff(rows), np.diff(rads)))]
    u = np.linspace(0, seg[-1], max(4, int(seg[-1] / step)))
    return np.interp(u, seg, rows), np.interp(u, seg, rads)


def lathe_part(name, rows, rads, n_theta, budget, kind, rmod=None, relief=None, game_n=36, game_pts=None,
               step=1.0):
    rr, ra = prof_resample(rows, rads, step)
    rmodI = (lambda I, T: rmod(rr[I], ra[I], T)) if rmod else None
    V, F = L.lathe(ra, -rr, len(ra), [CX, 0, 0], n_theta=n_theta, rmod=rmodI)
    if game_pts is None:
        game_pts = max(6, int(budget / (2 * game_n)))
    gi = np.unique(np.r_[np.linspace(0, len(ra) - 1, game_pts).round().astype(int)])
    # keep the profile's corners in the game mesh too (where the outline turns sharply)
    d2 = np.abs(np.diff(np.arctan2(np.diff(rr), np.diff(ra))))
    corners = np.nonzero(d2 > 0.35)[0] + 1
    gi = np.unique(np.r_[gi, corners])
    game = lambda: L.lathe(ra[gi], -rr[gi], len(gi), [CX, 0, 0], n_theta=game_n)
    p = L.Part(name, V, F, fill="map", budget=budget, relief=relief or [], game=game)
    p.kind = kind; p.mapfn = round_map; p.squeeze = round_map; p.roundpart = True
    return p


def sheet(mask, origin_rc, step, prof, z0=0.0):
    """Front surface only of lib17.slab (a flat piece lying on something: its back would be buried)."""
    V, F = L.slab(mask, origin_rc, step, prof, z0=z0)
    keep = (V[F][:, :, 2] >= z0 - 1e-9).all(1)
    F = F[keep]
    used = np.unique(F); remap = -np.ones(len(V), np.int64); remap[used] = np.arange(len(used))
    return V[used], remap[F]


def contour(sd, level, origin_rc, tol=0.8):
    """The closed outline where a signed-distance picture equals `level`, as (x, y) points wound anticlockwise
    (x = u across the pane, y = -row), thinned to within `tol` px."""
    from skimage import measure
    cs = measure.find_contours(sd, level)
    c = max(cs, key=len)
    xy = np.c_[c[:, 1] + origin_rc[1], -(c[:, 0] + origin_rc[0])]
    if np.allclose(xy[0], xy[-1]):
        xy = xy[:-1]
    keep = [0]                                         # thin the outline (simple distance test along the run)
    for i in range(1, len(xy)):
        if np.hypot(*(xy[i] - xy[keep[-1]])) >= 3.5 * tol:
            keep.append(i)
    xy = xy[keep]
    area = 0.5 * np.sum(xy[:, 0] * np.roll(xy[:, 1], -1) - np.roll(xy[:, 0], -1) * xy[:, 1])
    return xy if area > 0 else xy[::-1]


def flat_game(outer, holes, z):
    """A flat game piece: polygon (with holes) triangulated, at height z in pane coordinates."""
    import manifold3d
    polys = [outer] + [h[::-1] for h in holes]
    T = np.asarray(manifold3d.triangulate([np.ascontiguousarray(q, dtype=np.float64) for q in polys]))
    P = np.concatenate(polys)
    return np.c_[P, np.full(len(P), z)], T.astype(np.int64)


def resample_loop(xy, n, anchor):
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(np.r_[xy, xy[:1]], axis=0).T))]
    k = np.argmin(np.hypot(xy[:, 0] - anchor[0], xy[:, 1] - anchor[1]))
    xy = np.roll(xy, -k, axis=0)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(np.r_[xy, xy[:1]], axis=0).T))]
    t = np.linspace(0, seg[-1], n, endpoint=False)
    return np.c_[np.interp(t, seg, np.r_[xy[:, 0], xy[0, 0]]), np.interp(t, seg, np.r_[xy[:, 1], xy[0, 1]])]


def loft_game(rings, zs):
    """A raised strip for the game model: closed rings (same point count) joined in order, each at its height."""
    n = len(rings[0])
    V = np.concatenate([np.c_[r, np.full(n, z)] for r, z in zip(rings, zs)])
    F = []
    for a in range(len(rings) - 1):
        i = np.arange(n); j = (i + 1) % n
        A, B = a * n, (a + 1) * n
        F.append(np.c_[A + i, A + j, B + j]); F.append(np.c_[A + i, B + j, B + i])
    F = np.concatenate(F)
    # face the strip outward (+z)
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    if (fn[:, 2] < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return V, F


def prism_game(mask, origin_rc, tol, z0, z1):
    """A raised piece for the game model: each piece of the mask as a flat top at z1 with straight walls to z0."""
    lab, n = nd.label(mask)
    Vs, Fs, off = [], [], 0
    for i in range(1, n + 1):
        loop = contour(L.sdf_of_mask(lab == i), 0.3, origin_rc, tol)
        Vt, Ft = flat_game(loop, [], z1)
        m = len(loop)
        Vw = np.r_[np.c_[loop, np.full(m, z0)], np.c_[loop, np.full(m, z1)]]
        j = np.arange(m); q = (j + 1) % m
        Fw = np.r_[np.c_[j, q, m + q], np.c_[j, m + q, m + j]]
        Vs += [Vt, Vw]; Fs += [Ft + off, Fw + off + len(Vt)]; off += len(Vt) + len(Vw)
    return np.concatenate(Vs), np.concatenate(Fs)


def face_frame(psi_deg):
    ph = np.radians(psi_deg + YAW)
    n = np.array([np.sin(ph), 0.0, np.cos(ph)]); t = np.array([np.cos(ph), 0.0, -np.sin(ph)])
    return n, t


def face_to_world(V, psi_deg, base):
    """Face-local (u = x, v = y, w = z) -> world on the pane facing psi (degrees round from the front pane)."""
    n, t = face_frame(psi_deg)
    return (np.array([CX, 0, 0]) + (base + V[:, 2:3]) * n + V[:, 0:1] * t + np.c_[np.zeros(len(V)), V[:, 1], np.zeros(len(V))])


def ell(center, radii, axes, n):
    return L.ellipsoid(center, radii, n=n, axes=axes)


def radial_axes(phi_deg):
    """Axes for an ellipsoid sitting on a round surface at angle phi: x tangential, y up, z outward."""
    ph = np.radians(phi_deg)
    return np.array([[np.cos(ph), 0, -np.sin(ph)], [0, 1, 0], [np.sin(ph), 0, np.cos(ph)]])


def stud(name, kind, phi_deg, row, rc, radii, rot_deg, n=44, budget=48):
    """A ball stud on a round surface: centre rc px from the axis at angle phi, height row (outline rows)."""
    ph = np.radians(phi_deg)
    c = np.array([CX + rc * np.sin(ph), -row, rc * np.cos(ph)])
    ax = radial_axes(phi_deg)
    V, F = ell(c, radii, ax, n)
    p = L.Part(name, V, F, fill="map", budget=budget, game=lambda: ell(c, radii, ax, 8))
    p.kind = kind; p.rot = np.radians(rot_deg)
    p.mapfn = (lambda Q, a=p.rot: rotY(Q, a)); p.squeeze = (lambda Q, a=p.rot: rotY(Q, a)) if rot_deg else None
    return p


def sector_rot(psi):
    """Degrees to turn a pane, post or stud at angle psi onto the one his picture shows: panes at 0 and +-60 and
    posts at +-30 keep their own paint (0); a hidden pane copies the front pane, a hidden post the post at +-30 on
    the same side."""
    psi = ((psi + 180.0) % 360.0) - 180.0
    if abs(psi) in (0.0, 30.0, 60.0):
        return 0.0
    if abs(psi) % 60.0 == 30.0:
        return -(psi - 30.0 * np.sign(psi))
    return -psi


# ------------------------------------------------------------------ masks read from his picture
def picture():
    P = kit.Pic(REL, angle=0.0, center=(627, 627), pad=0, thr=10, name=NAME)
    return P


def green_mask(R):
    a = R.astype(np.float32)
    return (a[..., 1] - np.maximum(a[..., 0], a[..., 2])) > 18


def pane_uv(col, row):
    """A point painted on the front pane's glass -> (u across the pane, outline row)."""
    n, t = face_frame(0.0)
    col = np.asarray(col, float); row = np.asarray(row, float)
    u = (col - CX - A_GLASS * n[0]) / t[0]
    z = A_GLASS * n[2] + u * t[2]
    rw = row.copy()
    for _ in range(8):
        rw = row - z * s_of_row(rw)
    return u, rw


def opening_polygon():
    """The front pane's glass opening (u, outline row): his traced arch, mirrored, with rounded bottom corners."""
    c = np.array([p[0] for p in ARCH_L]); r = np.array([p[1] for p in ARCH_L])
    u, rw = pane_uv(c, r)
    u[-1] = 0.0
    side_u, bot = u[0], rw[0]
    cu, cr = side_u + CORNER_R, bot - CORNER_R
    th = np.radians(np.linspace(0, 90, 7))
    left = [(0.0, bot)] + list(zip(cu - CORNER_R * np.sin(th), cr + CORNER_R * np.cos(th))) + list(zip(u[1:], rw[1:]))
    right = [(-a, b) for a, b in reversed(left[1:-1])]
    return np.array(left + right), dict(bot=bot, cusp=rw[3], apex=rw[-1], side=side_u)


def face_masks():
    """The front pane's opening as a signed distance (px, + inside) on the pane grid (u across, outline rows)."""
    from skimage.draw import polygon as fillpoly
    u = np.arange(-125, 126, 1.0); rowv = np.arange(530, 920, 1.0)
    poly, marks = opening_polygon()
    k = 4                                               # drawn 4 times finer, then averaged back
    H, W = len(rowv) * k, len(u) * k
    jf = (poly[:, 0] - u[0] + 0.5) * k - 0.5; if_ = (poly[:, 1] - rowv[0] + 0.5) * k - 0.5
    m = np.zeros((H, W), bool)
    rr, cc = fillpoly(if_, jf, (H, W)); m[rr, cc] = True
    sd = np.where(m, nd.distance_transform_edt(m) - 0.5, 0.5 - nd.distance_transform_edt(~m)) / k
    sd = sd.reshape(len(rowv), k, len(u), k)[:, 1:3, :, 1:3].mean((1, 3))
    return sd.astype(np.float32), u, rowv, marks


# ------------------------------------------------------------------ build
def build(P, log=print):
    M = P.M; R = P.R
    G = green_mask(R) & M
    parts = []
    det = P.det
    med = L.detail_map(R, M, 2.0, 9.0)

    # ---- cap, vent, roof (dome + upper band), base (lower band + bowl + flange), finial
    cap_rows = [247, 249, 252, 256, 260, 264, 268, 272, 276, 280, 284, 288, 292, 296, 300, 304, 308, 311, 313, 316]
    cap_rads = [0, 20, 31, 36, 43, 48, 53, 56.5, 59.5, 62, 66, 71.5, 75.5, 79, 80.5, 80.5, 78.5, 74, 68, 62]
    parts.append(lathe_part("cap", cap_rows, cap_rads, 560, 260, "cap", relief=[(det, 1.0)], game_n=28))
    vent_rows = [313, 314, 349, 350]                    # its flat ends are hidden in the cap and the roof: left open
    vent_rads = [60, 64, 64, 60]
    parts.append(lathe_part("vent", vent_rows, vent_rads, 640, 200, "vent", relief=[(det, 0.8), (med, 4.0)], game_n=28,
                            game_pts=4))
    roof_rows = [347, 348, 350, 352, 356, 360, 364, 367, 369, 372, 376, 380, 384, 388, 392, 396, 400, 404, 408, 412,
                 416, 420, 424, 428, 432, 436, 440, 444, 448, 452, 456, 460, 464, 466, 468, 472, 476, 480, 484, 488,
                 491, 493, 495, 498, 502, 520, 536, 539, 541, 543, 546]
    roof_rads = [60, 66, 72, 80, 86, 89, 91, 92, 100, 110, 118, 125, 130.5, 136.5, 141, 147, 151.5, 156, 160, 164,
                 168, 171, 174, 176.5, 179.5, 182.5, 185.5, 187.5, 189.5, 191.5, 193.5, 195.5, 197.5, 199, 203.5, 209,
                 211.5, 213, 215.5, 219, 222, 228, 238, 246, 250, 250, 250, 248, 243, 236, 226]
    rib_psi = YAW + 30.0

    def roof_mod(row, rad, T):
        # six raised ribs over the posts, on the dome only (rows 369-466)
        on = np.clip((row - 369) / 4, 0, 1) * np.clip((466 - row) / 4, 0, 1)
        d = np.degrees(T) - rib_psi
        d = (d + 30.0) % 60.0 - 30.0
        arc = np.radians(np.abs(d)) * rad
        return on * 4.5 * np.clip(1 - (arc / 7.0) ** 2, 0, 1) ** 0.6
    parts.append(lathe_part("roof", roof_rows, roof_rads, 720, 1500, "roof", rmod=roof_mod,
                            relief=[(det, 1.2), (med, 3.0)], game_n=48, step=1.25))
    base_rows = [904, 905, 909, 913, 917, 950, 953, 956, 959, 960, 964, 968, 972, 976, 980, 984, 988, 992, 996, 1000,
                 1004, 1008, 1012, 1016, 1020, 1024, 1028, 1032, 1036, 1040, 1043, 1045, 1047, 1050, 1062, 1066, 1069,
                 1071, 1074, 1077]
    base_rads = [228, 238, 244, 249, 252, 252, 249, 242, 232, 228, 225, 223.5, 221.5, 219.5, 218, 216.5, 214, 212.5,
                 210, 207.5, 205, 201.5, 199.5, 195.5, 191.5, 187, 183.5, 178.5, 174, 169, 162, 158, 163, 165, 165, 162,
                 155, 140, 124, 112]

    def base_mod(row, rad, T):
        # the bowl's pointed hollows (6 px deep) at the angles his picture shows them; on the hidden side they follow
        # the same turn as the paint (round_rot), so the painted hollows and the cut ones stay together
        phi = (np.degrees(T) + 180.0) % 360.0 - 180.0
        psi = phi - YAW
        own = np.where(phi < 0, -phi <= OWN_DEG[0], phi <= OWN_DEG[1])
        psi_s = np.where(own, psi, psi - 60.0 * np.round(psi / 60.0))
        d = np.min(np.abs((psi_s[..., None] - np.array(NICHES) + 180.0) % 360.0 - 180.0), axis=-1)
        arc = np.radians(d) * rad
        hw = NICHE_HW * np.clip((row - 972.0) / 16.0, 0, 1) ** 0.55 * np.clip((1037.0 - row) / 5.0, 0, 1) ** 0.5
        return -NICHE_D * np.clip((hw - arc) / 3.5, 0, 1)
    parts.append(lathe_part("base", base_rows[:-1], base_rads[:-1], 720, 1300, "base", rmod=base_mod,
                            relief=[(det, 1.2), (med, 3.5)], game_n=48, step=1.25))
    fin_rows = [1073, 1074, 1080, 1086, 1092, 1098, 1104, 1108, 1112, 1118, 1122, 1125, 1128, 1131, 1134, 1140, 1144,
                1147, 1150]
    fin_rads = [112, 122, 110, 97, 86, 79, 74.5, 72, 70.5, 66, 62, 58, 50, 40, 36, 35, 30, 22, 17]
    ball_r, ball_c = 28.5, 1178.5
    th = np.linspace(np.arcsin(16.0 / ball_r), np.pi, 40)
    fin_rows += list(ball_c - ball_r * np.cos(th)); fin_rads += list(ball_r * np.sin(th))
    fin_rads[-1] = 0.0
    parts.append(lathe_part("finial", fin_rows, fin_rads, 400, 520, "finial", relief=[(det, 1.0)], game_n=20,
                            step=1.0))

    # ---- studs: dome band, upper band, lower band (at the post angles)
    for j, psi in enumerate([-150, -90, -30, 30, 90, 150]):
        rot = sector_rot(psi)
        ph = psi + YAW
        parts.append(stud(f"stud_dome{j}", "stud", ph, 478.0, 210.0, (12.0, 12.0, 10.0), rot))
        parts.append(stud(f"stud_top{j}", "stud", ph, 521.0, 245.0, (16.0, 16.0, 13.0), rot))
        parts.append(stud(f"stud_bot{j}", "stud", ph, 933.0, 247.0, (16.0, 16.0, 13.0), rot))
        # posts
        phr = np.radians(ph)
        rc = POST_RO - POST_HD
        rows = np.arange(534.0, 915.0, 2.0)
        path0 = np.c_[np.zeros_like(rows), -rows, np.full_like(rows, rc)]

        def rf(t, q, a=POST_HD, b=POST_HW, e=6.0):
            return (np.abs(np.cos(q) / a) ** e + np.abs(np.sin(q) / b) ** e) ** (-1 / e)

        def place(V, phr=phr):
            V = V.copy(); x, z = V[:, 0].copy(), V[:, 2].copy()
            V[:, 0] = CX + x * np.cos(phr) + z * np.sin(phr); V[:, 2] = -x * np.sin(phr) + z * np.cos(phr)
            return V
        Vp, Fp = L.tube(path0, rf, n_around=64, up=[0, 0, 1])
        gp = lambda place=place, path0=path0, rf=rf: (lambda v, f: (place(v), f))(*L.tube(path0[::38], rf, n_around=8, up=[0, 0, 1]))
        pp = L.Part(f"post{j}", place(Vp), Fp, fill="map", budget=80, relief=[(det, 1.2)], game=gp)
        pp.kind = "post"; pp.rot = np.radians(rot)
        pp.mapfn = (lambda Q, a=pp.rot: rotY(Q, a)); pp.squeeze = (lambda Q, a=pp.rot: rotY(Q, a)) if rot else None
        parts.append(pp)
        for k, prow in enumerate((652.0, 878.0)):
            parts.append(stud(f"stud_post{j}_{k}", "stud", ph, prow, POST_RO - 3.0, (14.0, 14.0, 12.0), rot))

    # ---- the six panes: glass behind, a thin plate, the cusped frame round the arch and a sill along the foot
    sd_o, uu, rowv, mk = face_masks()
    origin_rc = (rowv[0], uu[0])
    U_, RW_ = np.meshgrid(uu, rowv)
    glassm = sd_o > -4.0
    platem = (sd_o < 0.5) & (np.abs(U_) < 118)
    arch = (sd_o < 1.0) & (sd_o > -FRAME_W) & (RW_ < mk["cusp"] + 4.0) & (np.abs(U_) < 116)
    foot = (sd_o < 1.0) & (sd_o > -16.0) & (RW_ > mk["bot"] - CORNER_R - 6.0) & (np.abs(U_) < 104)
    sill = (RW_ > mk["bot"] - 1.0) & (RW_ < mk["bot"] + 22.0) & (np.abs(U_) < 104)
    framem = arch | foot | sill
    info_face = dict(sd=sd_o, uu=uu, rowv=rowv, marks=mk, framem=framem)
    flat = lambda h: (lambda sd, x, y, e: np.full_like(sd, h))
    fprof = kit.round_prof(6.0, 7.0 / 6.0)
    # game pieces of a pane (pane coordinates), made from outlines so their edges stay exact; the three panes his
    # picture shows get finer outlines than the three hidden ones
    rect = np.array([[-118, -919], [118, -919], [118, -530], [-118, -530]], float)
    gm = {}
    for fine, tol in ((True, 1.15), (False, 2.1)):
        gm[fine] = {"glass": flat_game(contour(sd_o, -4.0, origin_rc, tol), [], 0.01),
                    "plate": flat_game(rect, [contour(sd_o, 0.5, origin_rc, tol)], 2.51),
                    "frame": prism_game(framem, origin_rc, tol * 1.5, 2.5, 7.5)}
    for k, psi in enumerate([-120, -60, 0, 60, 120, 180]):
        rot = sector_rot(psi)
        hidden = rot != 0
        st = 1.6 if hidden else 1.15
        for nm, msk, prof, z0, step, budget, kind in (("glass", glassm, flat(0.01), 0.0, st, 110, "glass"),
                                                      ("plate", platem, flat(0.01), 2.5, st, 150, "plate"),
                                                      ("frame", framem, lambda sd, x, y, e: fprof(sd, x, y, e) + 0.01,
                                                       2.5, 0.75 if not hidden else 1.1, 260, "frame")):
            Vs, Fs = sheet(msk, origin_rc, step, prof, z0=z0)
            Vw = face_to_world(Vs, psi, A_GLASS)
            gv, gf = gm[not hidden][kind]
            p = L.Part(f"{nm}{k}", Vw, Fs, fill="map", budget=budget, relief=[(det, 0.4 if kind == "glass" else 1.2)],
                       game=lambda gv=gv, gf=gf, psi=psi: (face_to_world(gv, psi, A_GLASS), gf))
            # the glass of every pane (the two side panes too: he painted them soft and pale, at half width) is
            # painted from the front pane, turned round the axis; frames and plates keep their own sector's paint
            r_ = -psi if (kind in COPY_FRONT and psi != 0) else rot
            p.kind = kind; p.rot = np.radians(r_); p.hidden = hidden
            p.mapfn = (lambda Q, a=p.rot: rotY(Q, a)); p.squeeze = (lambda Q, a=p.rot: rotY(Q, a)) if r_ else None
            parts.append(p)
        # the little stud above the arch, on the plate
        n, t = face_frame(psi)
        c = np.array([CX, -549.0, 0]) + (A_GLASS + 4.0) * n
        ax = np.array([t, [0, 1, 0], n])
        V, F = ell(c, (9.5, 9.5, 7.5), ax, 36)
        sp = L.Part(f"stud_face{k}", V, F, fill="map", budget=40, game=lambda c=c, ax=ax: ell(c, (9.5, 9.5, 7.5), ax, 8))
        sp.kind = "stud"; sp.rot = np.radians(rot)
        sp.mapfn = (lambda Q, a=sp.rot: rotY(Q, a)); sp.squeeze = (lambda Q, a=sp.rot: rotY(Q, a)) if hidden else None
        parts.append(sp)

    # ---- three ball feet under the flange's rim
    for k, psi in enumerate([-60, 60, 180]):
        rot = 0.0 if abs(psi) == 60 else 120.0          # the back foot copies the left one (his warm light)
        parts.append(stud(f"foot{k}", "foot", psi + YAW, 1067.0, 164.0, (17.5, 17.5, 17.5), rot, n=40, budget=60))

    # ---- knob and small ring
    kc = np.array([KNOB[0], -KNOB[1], 0.0])
    V, F = L.ellipsoid(kc, [KNOB[2]] * 3, n=96)
    kp = L.Part("knob", V, F, fill="nearest", budget=90, relief=[(det, 0.8)],
                game=lambda: L.ellipsoid(kc, [KNOB[2]] * 3, n=12))
    kp.kind = "knob"; parts.append(kp)
    a = np.radians(SR_A)
    uvec = np.array([np.cos(a), 0, np.sin(a)]); vvec = np.array([0, 1.0, 0])
    tt = np.linspace(0, 2 * np.pi, 900, endpoint=False)
    sc = np.array([SR_C[0], -SR_C[1], 0.0])
    spath = as_painted(sc + SR_R * (np.cos(tt)[:, None] * uvec + np.sin(tt)[:, None] * vvec))
    V, F = L.tube(spath, SR_T, n_around=48, closed=True, up=np.cross(uvec, vvec))
    srp = L.Part("small_ring", V, F, fill="nearest", budget=220, relief=[(det, 0.6)],
                 game=lambda: L.tube(spath[::30], SR_T, n_around=8, closed=True, up=np.cross(uvec, vvec)))
    srp.kind = "sring"; parts.append(srp)

    # ---- mount: big ring, eye, strap with its plate and rivets
    tt = np.linspace(0, 2 * np.pi, 1300, endpoint=False)
    bc = np.array([BR_C[0], -BR_C[1], 0.0])
    b = np.radians(BR_B)
    bu = np.array([np.cos(b), 0, -np.sin(b)]); bn = np.array([np.sin(b), 0, np.cos(b)])
    bpath = as_painted(bc + BR_R * (np.cos(tt)[:, None] * bu + np.sin(tt)[:, None] * np.array([0, 1.0, 0])))
    V, F = L.tube(bpath, BR_T, n_around=64, closed=True, up=bn)
    brp = L.Part("big_ring", V, F, fill="nearest", budget=360, relief=[(det, 0.7)],
                 game=lambda: L.tube(bpath[::40], BR_T, n_around=10, closed=True, up=bn))
    brp.kind = "bring"; parts.append(brp)
    # eye: a level ring, rounded edges
    rr_ = 7.0
    prof_r = [EYE_RI + 3, EYE_RO - rr_, EYE_RO - 2, EYE_RO, EYE_RO, EYE_RO - 2, EYE_RO - rr_, EYE_RI + 3, EYE_RI,
              EYE_RI, EYE_RI + 3]
    prof_y = [EYE_TOP, EYE_TOP, EYE_TOP + 1.2, EYE_TOP + rr_, EYE_BOT - rr_, EYE_BOT - 1.2, EYE_BOT, EYE_BOT,
              EYE_BOT - 3, EYE_TOP + 3, EYE_TOP]
    pr_, pyr = prof_resample(prof_y, prof_r, 0.8)
    V, F = L.lathe(pyr, -pr_, len(pyr), [EYE_X, 0, MOUNT_Z], n_theta=256)
    gi = np.unique(np.r_[np.linspace(0, len(pyr) - 1, 12).round().astype(int)])
    eyp = L.Part("eye", as_painted(V), F, fill="nearest", budget=200, relief=[(det, 0.8)],
                 game=lambda: (lambda v, f: (as_painted(v), f))(*L.lathe(pyr[gi], -pr_[gi], len(gi),
                                                                          [EYE_X, 0, MOUNT_Z], n_theta=20)))
    eyp.kind = "eye"; parts.append(eyp)
    # strap
    rows, cols = P.rows, P.cols
    # its left end runs into the eye (cols 702-707 are hidden in it)
    sm = M & (cols > 702) & (rows < 500) & ((rows < 240) | (cols > 835)) & ((rows < 478) | (cols > 868))
    sm = kit.largest(nd.binary_opening(sm, iterations=2))
    sm = nd.gaussian_filter(sm.astype(np.float32), 1.5) > 0.5
    plate_zone = sm & (cols < 906) & (rows > 252) & (rows < 414)
    pz = nd.gaussian_filter(plate_zone.astype(np.float32), 1.2)
    sprof = kit.round_prof(8.0, STRAP_HALF / 8.0)
    r_, c_ = np.nonzero(sm)
    r0, r1, c0, c1 = r_.min() - 4, r_.max() + 5, c_.min() - 4, c_.max() + 5
    V, F = L.slab(sm[r0:r1, c0:c1], (r0, c0), 0.7, sprof)
    front = V[:, 2] > 1e-6
    V[front, 2] += PLATE_STEP * L.bilinear(pz, V[front, 0], -V[front, 1]) * np.clip(V[front, 2] / STRAP_HALF * 1.6, 0, 1)
    V[:, 2] += MOUNT_Z
    stp = L.Part("strap", as_painted(V), F, fill="through", region=sm, budget=1100, relief=[(det, 1.4)])
    stp.kind = "strap"; parts.append(stp)
    for i, (rx, ry, rr) in enumerate(RIVETS):
        for side, zc, rad in (("f", STRAP_HALF + PLATE_STEP - 3.0, (rr, rr, 8.0)), ("b", -STRAP_HALF + 2.5, (rr * 0.8, rr * 0.8, 5.0))):
            c = as_painted(np.array([[rx, -ry, zc + MOUNT_Z]]))[0]
            V, F = L.ellipsoid(c, rad, n=40)
            rp = L.Part(f"rivet{i}{side}", V, F, fill="through", region=M & (np.hypot(cols - rx, rows - ry) < rr + 1),
                        budget=40, relief=[(det, 0.5)], game=lambda c=c, rad=rad: L.ellipsoid(c, rad, n=8))
            rp.kind = "rivet"; parts.append(rp)
    return parts, dict(G=G, sm=sm, **info_face)


# ------------------------------------------------------------------ regions from the model's own projection
def ownership(parts, shape):
    H, W = shape
    kinds = sorted(set(p.kind for p in parts))
    kid = {k: i + 1 for i, k in enumerate(kinds)}
    allpix, alld, alll = [], [], []
    for p in parts:
        pts = np.r_[p.V, p.V[p.F].mean(1)]
        c, r, z = CAM.project(pts)
        for dc in (0, 1):
            for dr in (0, 1):
                ci = np.clip(np.floor(c).astype(int) + dc, 0, W - 1); ri = np.clip(np.floor(r).astype(int) + dr, 0, H - 1)
                allpix.append(ri * W + ci); alld.append(z); alll.append(np.full(len(z), kid[p.kind]))
    pix = np.concatenate(allpix); d = np.concatenate(alld); lab = np.concatenate(alll)
    o = np.lexsort((d, pix)); pix, lab = pix[o], lab[o]
    last = np.r_[pix[1:] != pix[:-1], True]
    img = np.zeros(H * W, np.int32); img[pix[last]] = lab[last]
    return img.reshape(H, W), kid


def set_regions(parts, P, info):
    M = P.M; G = info["G"]
    own, kid = ownership(parts, M.shape)
    info["own"], info["kid"] = own, kid
    for p in parts:
        if p.kind in ("strap", "rivet"):
            continue
        if p.kind in ("stud", "foot"):
            p.region = None
            continue
        reg = (own == kid[p.kind]) & M
        if p.kind == "glass":
            # the glass takes everything in its outline that is not orange metal (the dark glass at the top of the
            # side arches and the yellow-white glow at the foot are not "green" but are glass)
            metal = (P.R[..., 0].astype(np.float32) - P.R[..., 1]) > 12
            reg &= ~nd.binary_dilation(metal, iterations=1)
        elif p.kind in ("plate", "frame"):
            reg &= ~nd.binary_dilation(G, iterations=1)
        er = nd.binary_erosion(reg, iterations=1)
        p.region = er if er.sum() > 0.5 * reg.sum() else reg


def overlay(parts, P, info, path):
    own = info["own"]; kid = info["kid"]
    rng = np.random.default_rng(3)
    pal = {v: rng.integers(60, 255, 3) for v in kid.values()}
    col = np.zeros(own.shape + (3,), np.uint8)
    for v, c in pal.items():
        col[own == v] = c
    edge = own != nd.grey_erosion(own, size=3)
    base = P.R.copy()
    base[edge] = (0, 255, 255)
    mix = (0.55 * base + 0.45 * col).astype(np.uint8)
    mix[own == 0] = base[own == 0]
    Image.fromarray(mix).save(path)
    Image.fromarray(base).save(path.replace(".png", "_edges.png"))


# ------------------------------------------------------------------ finish (kit.finish_nodes with three changes:
# round parts' copied stretches count as unseen for seam blending; glow from the glass's own brightness; texture
# shared by interest)
def glow(parts):
    for p in parts:
        if p.kind != "glass":
            p.emissive = False
            continue
        C = p.C / 255.0
        lum = C.max(1); grn = C[:, 1] - np.maximum(C[:, 0], C[:, 2])
        e = np.clip((lum - 0.28) / 0.62, 0, 1) ** 1.25 * np.clip(0.55 + grn * 3.0, 0, 1)
        p.emissive = np.clip(e, 0, 1)


TEXEL = {"glass": 1.5, "plate": 1.2, "frame": 1.25, "post": 1.1, "roof": 1.0, "base": 1.0, "cap": 1.1, "vent": 1.1,
         "finial": 1.05, "stud": 1.0, "foot": 1.0, "knob": 1.0, "sring": 0.95, "bring": 0.9, "eye": 0.95,
         "knuckle": 0.95, "strap": 0.9, "rivet": 1.0}


def edge_inset(parts, sm, inset=6.0):
    """The bracket strap's edges and the eye's flat top and bottom (seen only from above, below or the side) take their
    colour from a few px inside his outline, not from the outline itself, where he painted a purple rim light."""
    for p in parts:
        if p.kind == "strap":
            side = np.abs(p.N[:, 2]) < 0.75; mask = sm
        elif p.kind == "eye" and p.region is not None:
            side = np.abs(p.N[:, 1]) > 0.6; mask = p.region
        else:
            continue
        sd = L.sdf_of_mask(mask); gy, gx = np.gradient(sd)
        c, r = p.src[side, 0].copy(), p.src[side, 1].copy()
        for _ in range(4):
            s_ = L.bilinear(sd, c, r); a, b = L.bilinear(gx, c, r), L.bilinear(gy, c, r)
            g2 = np.maximum(a * a + b * b, 1e-6); push = np.clip(inset - s_, 0, None)
            c += push * a / g2; r += push * b / g2
        p.src[side, 0], p.src[side, 1] = c, r


def finish(parts, P, scale, origin, extra, t0, sm):
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    L.paint(parts, CAM, P.M.shape, tol=3.0, log=lambda *a: None)
    edge_inset(parts, sm)
    for p in parts:
        if getattr(p, "roundpart", False):
            p.vis = p.vis & (round_rot(p.V) == 0)
        elif getattr(p, "rot", 0.0):
            p.vis = np.zeros(len(p.V), bool)
    L.apply_relief(parts)
    L.colours(parts, P.pic)
    glow(parts)
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    GW = GV.copy()
    for li, p in enumerate(parts):
        sel = np.unique(GF[GL == li])
        f = TEXEL.get(p.kind, 1.0) * (0.72 if getattr(p, "hidden", bool(getattr(p, "rot", 0.0))) else 1.0)
        c = GV[sel].mean(0); GW[sel] = c + (GV[sel] - c) * f
    layout = L.uv_layout(GW, GF, 1024)
    g = L.bake(parts, GV, GF, GL, 1024, layout=layout)
    Mx = np.eye(3) * scale
    g2 = L.transform_game(g, Mx, -(Mx @ np.asarray(origin, float)))
    names = [p.name for p in parts]
    groups = {"body": [p.name for p in parts if p.kind not in ("glass", "strap", "rivet", "eye", "knuckle", "bring")],
              "glow": [p.name for p in parts if p.kind == "glass"],
              "mount": [p.name for p in parts if p.kind in ("strap", "rivet", "eye", "knuckle", "bring")]}
    gidx = {k: [names.index(n) for n in v] for k, v in groups.items()}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="props", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info.update(extra)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    print({k: info[k] for k in ("sculpt_triangles", "triangles", "node_triangles", "kb", "size_m", "seconds")})
    Image.fromarray(g["color"]).save(f"{SCR}/dbg_color.png")
    if g.get("emissive") is not None:
        Image.fromarray(g["emissive"]).save(f"{SCR}/dbg_glow.png")
    Image.fromarray(g["normal"]).save(f"{SCR}/dbg_normal.png")
    return info


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = picture()
    Image.fromarray(np.asarray(Image.open(os.path.join(kit.REPO, "collections", "altar-pieces-and-places", "art", REL))
                               .convert("RGB"))).save(f"{SCR}/sheet-picture.png")
    parts, info = build(P)
    set_regions(parts, P, info)
    print(f"  built {len(parts)} parts, {sum(p.ntri for p in parts):,} triangles ({time.time() - t0:.0f}s)")
    if MODE == "overlay":
        overlay(parts, P, info, f"{SCR}/overlay.png")
        fo = np.zeros(info["sd"].shape + (3,), np.uint8)
        fo[info["sd"] > 0] = (40, 160, 60); fo[info["framem"]] = (220, 170, 60)
        Image.fromarray(fo).resize((fo.shape[1] * 2, fo.shape[0] * 2), Image.NEAREST).save(f"{SCR}/face_opening.png")
        return
    scale = LANTERN_M / (1207.0 - (SR_C[1] - SR_R - SR_T))
    origin = np.array([SR_C[0], -HANG_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale)]
    gl_col = P.R[info["G"] & (P.v > 0.85)].mean(0)
    extra = dict(
        catalog_id=CAT, kind="lantern", group_label="Props",
        origin="the point the lantern hangs from: where its small ring rests on the big ring; the lantern hangs below",
        size_note="proposal: the lantern is 34 cm from the top of its small ring to the bottom of the finial ball, "
                  "16 cm across its wide bands; the bracket and big ring are in proportion as painted",
        hang_point=[0.0, 0.0, 0.0],
        base_point=w([608.0, -1207.0, 0.0]),
        top_point=w([SR_C[0], -(SR_C[1] - SR_R - SR_T), 0.0]),
        mount_top_point=w([BR_C[0], -(BR_C[1] - BR_R - BR_T), 0.0]),
        glow_center=w([CX, -760.0, 0.0]),
        glow_radius_m=round(200 * scale, 4),
        glow_color="#%02x%02x%02x" % tuple(int(x) for x in gl_col),
        glow_note="the six green glass panes glow, strongest where his picture is brightest (the wavy fire and the "
                  "yellow-white glow at the foot of the front pane); the metal does not",
        sides=6,
        view_elevation_deg="about -7.5 at the upper band to +3 at the lower band (a slight perspective); 4 degrees turned",
        mount_note="the bracket, its eye and the big ring (node 'mount') reach to a wall on the right (+X); the strap "
                   "is 7 mm deep (a choice) and lies 9 mm behind the lantern's axis, where the big ring (turned 25 "
                   "degrees, as painted) passes through its eye",
        pic_view=dict(tilt=-2.0),
    )
    finish(parts, P, scale, origin, extra, t0, info["sm"])


if __name__ == "__main__":
    main()
