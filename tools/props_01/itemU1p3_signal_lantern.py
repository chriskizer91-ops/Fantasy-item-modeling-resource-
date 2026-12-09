"""U1-p3 Signal Lantern: sculpt, paint, bake.

HOW HIS PICTURE WAS READ (proposals until he confirms them)
- One standing lantern of rusty, mossy bronze with purple glass lit from inside, on a black background, 1254 px square.
- SIDES: six. One face square-on in the middle, an angled face each side, three more behind. Not a regular hexagon:
  every corner is 120 degrees but the front and back faces are wider (8.9 cm between the corner posts' outer edges)
  than the four angled faces (6.9 cm). A regular hexagon misses his corners by 9.6 px; this shape by 1.6 px.
- VIEW: a perspective picture, not a flat one. His eye is level with the compass roses (so the base is seen from a
  little above and the cornice and dome from a little below), 2153 px from the lantern, which is turned 3 degrees so
  its right side comes slightly toward him. He painted the top (dome, collar, cap, strap, ring) with less perspective
  than the rest and 6 px right of the cage's middle line; the painting camera allows for that, the model stays straight.
- SIZE: 36 cm from the bottom of the feet to the top of the carrying ring (a proposal). Everything else keeps his
  proportions: 1 build unit = 1 picture pixel at the lantern's middle = 0.317 mm.
- FROM THE BOTTOM UP (heights in cm above the floor; widths across the corners):
  six blocky feet, 1.3 cm tall, 2.8 x 2.1 cm, narrowing upward (two at the front, one under each side corner, two at
  the back that the picture cannot show) | bottom slab 1.3-1.9 cm, 18.4 cm across | band of little pointed arches
  1.9-4.3 cm, 17.3 cm across (the arches are painted and pressed in from his light and dark, not cut) | top slab
  4.3-5.1 cm, 17.9 cm across, its top ledge mossy | the cage's bottom rail 5.1-6.3 cm | the cage to 22.3 cm: six
  corner posts (an L-shaped angle iron at each corner, 15.8 cm across, 11.9 cm front to back) with bolt heads; on
  each face a door-shaped frame whose arch is round at the sides and comes to a point under the cornice (springing at
  18.2 cm, point at 22.3 cm; the front arch is painted 1.6 mm left of the middle), two clover holes above it (painted
  dark and sunk, not cut through), behind it the glass; in front of the glass four bars run from the arch's feet and
  the frame's lower corners to the top and bottom of the compass ring, a level bar crosses through the ring, and the
  rose is a four-pointed star (each point a ridge) inside the ring with four spikes outside it carrying the points on;
  the back face has the same panel turned half round, and the four angled faces have it turned round and narrowed to
  their width (to 70%: the frame, arch, clover holes, bars, ring and star all narrower, the ring an upright oval)
  | two hinges on the front face's right post only | riveted cornice 22.3-23.4 cm, wider than the cage | a short ring
  under the dome (the plain band he painted between the cornice and the dome's holes) | the dome 24.3-28.6 cm: oval
  (front to back 0.84 of its width), nine ribs, a clover hole in each segment (painted dark and sunk) | collar and
  small cap to 30.2 cm | a riveted strap loop on the cap and the big carrying ring standing upright through it,
  5.0 cm round; both open (you can see through the ring and through the loop where the ring passes).
- WHERE IT DIFFERS FROM THE FIRST READING: six feet, not four; the bars do not cross in an X through the middle: they
  meet the compass ring at its top and bottom; the star has four separate spikes outside the ring; the dome has nine
  ribs; the arches are round-shouldered with a point, not a simple two-arc gothic arch.
- PAINT: every point the picture shows takes his colour from there (the glass never from bright bronze pixels, the
  metal never from strongly purple ones, so a pixel of misfit does not smear one into the other; under the bars the
  glass colour is carried in from round about). The bake reads his picture again at every texture pixel, so the
  texture is as sharp as his picture (about 1.3 texture pixels to each of his pixels on everything he shows).
  Panels: everything between the posts (the glass with his chimney and fire, the arch, the clover holes, the bars,
  the compass star, and the glow) is the front face's on all six faces: the back face copies it turned half round,
  the four angled faces copy it turned round and narrowed, sharing its place in the texture (so they are as sharp as
  the front). His two side panes (paler, the left one warm) are not used: from his angle they show the front's
  chimney and fire squeezed. Hidden sides: the back-angled faces' posts copy the posts on their own side (the purple
  light he painted down the right side stays on the right); hidden corners copy the front face's corners; the dome's
  hidden segments copy the front segment; the round collar and cap repeat their front sixth all round; hidden feet
  copy the front foot on their side; tops he could not see (he looked up at them) borrow from parts he painted well:
  the cornice's top from the base's top ledge, the collar's and cap's tops from the plain band of the dome below the
  collar. The short ring under the dome is the plain band he painted right above the cornice. Relief: raised where he
  painted light, pressed in where dark (gently: 0.25 to 2.2 build units; the painted clover holes 5 to 7 units deep).
- GLOW: only the glass glows, by how bright he painted it (strongest at the pink-white light low in the front pane,
  which every pane repeats); no metal glows.
"""
import io, os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cutout import load, make_mask, bleed, save_cutout
import lib17 as L
import kit

NAME, TITLE, CATALOG_ID = "u1-p3-signal-lantern", "Signal Lantern", "U1-p3"
ART_REL = "refs/u1-the-broken-watchtower/objects/signal-lantern.png"
SCR = "/home/claude/work/props01/u1-p3-signal-lantern"
HEIGHT_M = 0.36                     # proposal: bottom of the feet to the top of the carrying ring

# ------------------------------------------------------------------ the camera his picture was painted from
# A perspective view, eye level at the compass rings (row 715), looking straight ahead (the posts stay upright in
# the picture), the lantern turned 3 degrees so its right side comes a little toward the viewer. Fitted to 22
# measured corners of the cornice, posts, base slab and feet (1.6 px average error).
D, C0, R0 = 2153.0, 619.6, 715.2
YAW = np.radians(-3.01)
CY, SY = np.cos(YAW), np.sin(YAW)
# He painted the dome's top, the collar, cap, strap and ring with less perspective than the rest (their front edges
# hardly bulge): above WARP_Y0 the painting camera's eye rises with the part, keeping only PERSP_TOP of the bulge.
WARP_Y0, WARP_Y1, PERSP_TOP = 340.0, 480.0, 0.35
# ... and he painted the dome, collar, cap, strap and ring 6 px right of the cage's middle line: the painting camera
# moves them there (the model itself stays straight).
DX_TOP = 6.0


def dx_top(Y):
    return DX_TOP * np.clip((Y - 300.0) / 100.0, 0, 1)


def persp_frac(Y):
    return np.interp(Y, [WARP_Y0, WARP_Y1], [1.0, PERSP_TOP])


def to_cam(V):
    V = np.asarray(V, float)
    return np.c_[V[:, 0] * CY + V[:, 2] * SY, V[:, 1], -V[:, 0] * SY + V[:, 2] * CY]


def proj(V):
    """Lantern point (build units, Y = 0 at his eye level) -> picture column, row, and nearness (bigger = nearer)."""
    C = to_cam(V)
    k = D / (D - C[:, 2])
    f = persp_frac(C[:, 1])
    col = C0 + C[:, 0] * k + dx_top(C[:, 1])
    row = R0 - C[:, 1] * (1 - f) - C[:, 1] * f * k
    return col, row, C[:, 2]


def view_dirs(V):
    """Unit vectors from each point toward the eye (lantern frame), for the facing test."""
    C = to_cam(V)
    f = persp_frac(C[:, 1])
    eye = np.c_[np.zeros(len(C)), C[:, 1] * (1 - f), np.full(len(C), D)]
    d = L.normalize(eye - C)
    return np.c_[d[:, 0] * CY - d[:, 2] * SY, d[:, 1], d[:, 0] * SY + d[:, 2] * CY]


# ------------------------------------------------------------------ the six-sided plan
class Hexa:
    """A six-sided plan, symmetric left-right and front-back: front corners (+-a, df), side corners (+-xs, 0).
    Faces: 0 front, 1 front-right, 2 back-right, 3 back, 4 back-left, 5 front-left. Corner k joins face k and k+1."""
    def __init__(self, a, df, xs):
        self.a, self.df, self.xs = a, df, xs
        P = np.array([[a, df], [xs, 0], [a, -df], [-a, -df], [-xs, 0], [-a, df]])   # corner k
        self.P0 = P
        n = []
        for k in range(6):
            p0, p1 = P[(k - 1) % 6], P[k]
            e = L.normalize(p1 - p0)
            n.append([-e[1], e[0]])            # outward
        self.n = np.array(n)
        self.d = np.array([self.n[k] @ P[k] for k in range(6)])
        self.t = np.c_[self.n[:, 1], -self.n[:, 0]]     # along each face, from corner k-1 to corner k

    def corners(self, off=0.0):
        d = self.d + off; out = []
        for k in range(6):
            A = np.array([self.n[k], self.n[(k + 1) % 6]])
            out.append(np.linalg.solve(A, [d[k], d[(k + 1) % 6]]))
        return np.array(out)

    def offset(self, off):
        c = self.corners(off)
        return Hexa(c[0, 0], c[0, 1], c[1, 0])

    def face_len(self, off=0.0):
        c = self.corners(off)
        return np.array([np.linalg.norm(c[k] - c[k - 1]) for k in range(6)])

    def face_mid(self, k, off=0.0):
        c = self.corners(off)
        return (c[k] + c[k - 1]) / 2

    def ring(self, off, rho, nf, na):
        """Points round the plan pushed out by `off`, corners rounded with radius rho: nf[k] points along each
        straight face, na points round each corner. The same counts at every offset, so rings line up."""
        cs = self.corners(off - rho); pts = []; nrm = []
        for k in range(6):
            a0 = cs[k - 1] + rho * self.n[k]; a1 = cs[k] + rho * self.n[k]
            for s in (np.arange(nf[k]) + 0.5) / nf[k]:
                pts.append(a0 + (a1 - a0) * s); nrm.append(self.n[k])
            th0 = np.arctan2(self.n[k][0], self.n[k][1]); th1 = np.arctan2(self.n[(k + 1) % 6][0], self.n[(k + 1) % 6][1])
            dth = (th1 - th0 + np.pi) % (2 * np.pi) - np.pi
            for s in np.linspace(0, 1, na):
                th = th0 + dth * s; v = np.array([np.sin(th), np.cos(th)])
                pts.append(cs[k] + rho * v); nrm.append(v)
        return np.array(pts), np.array(nrm)


H0 = Hexa(141.0, 188.0, 249.5)        # the cage: outer faces of the corner posts (equal 120-degree corners)


def grid_faces(nr, nc, closed=True):
    ids = np.arange(nr * nc).reshape(nr, nc)
    if closed:
        a = ids[:-1]; b = np.roll(ids[:-1], -1, 1); c = ids[1:]; d = np.roll(ids[1:], -1, 1)
    else:
        a = ids[:-1, :-1]; b = ids[:-1, 1:]; c = ids[1:, :-1]; d = ids[1:, 1:]
    return np.r_[np.c_[a.ravel(), c.ravel(), b.ravel()], np.c_[b.ravel(), c.ravel(), d.ravel()]]


def orient_out(V, F, centre):
    cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    if (np.einsum("ij,ij->i", fn, cen - centre) < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return F


def resample_profile(prof, step):
    prof = np.asarray(prof, float); out = [prof[0]]; keep = [0]
    for i in range(1, len(prof)):
        l = np.linalg.norm(prof[i] - prof[i - 1]); n = max(1, int(np.ceil(l / step)))
        for s in np.arange(1, n + 1) / n:
            out.append(prof[i - 1] + (prof[i] - prof[i - 1]) * s)
        keep.append(len(out) - 1)
    return np.array(out), keep


def hexband(hx, prof, rho, step, caps=(True, True), game=False, game_nf=2, axis_c=(0.0, 0.0)):
    """A band round the six-sided plan: prof = [(offset, Y), ...] up its outside, bottom to top. Closed at the ends
    by rings of points shrinking to the middle (no long fan triangles)."""
    if game:
        nf = [game_nf] * 6; na = 2 if rho > 0.5 else 1
        pr = np.asarray(prof, float)
    else:
        L_ = hx.face_len()
        nf = [max(2, int(l / step)) for l in L_]; na = max(3, int(rho * np.pi / 3 / step) + 2)
        pr, _ = resample_profile(prof, step)
    rings = []
    for off, Y in pr:
        p, _ = hx.ring(off, min(rho, max(off + 150, 0.5)), nf, na)
        rings.append(np.c_[p[:, 0], np.full(len(p), Y), p[:, 1]])
    nc = len(rings[0])
    V = np.concatenate(rings); F = grid_faces(len(rings), nc)
    for end, on in ((0, caps[0]), (-1, caps[1])):
        if not on:
            continue
        r0 = rings[end]; Y = r0[0, 1]
        rad = np.linalg.norm(r0[:, [0, 2]], axis=1).max()
        if game:                                # a ring near the edge: the edge shows, the middle is hidden
            svals = [1 - 40.0 / rad, 0.5] if rad > 120 else [0.5]
        else:                                   # rings close at the edge (where the cap shows), wider toward the middle
            svals, s, d = [], 1.0, step * 1.5 / rad
            while s - d > 0.04:
                s -= d; svals.append(s); d *= 1.18
        base = len(V); lay = []
        for s in svals:
            q = r0.copy(); q[:, 0] = axis_c[0] + (q[:, 0] - axis_c[0]) * s; q[:, 2] = axis_c[1] + (q[:, 2] - axis_c[1]) * s
            lay.append(q)
        ctr = np.array([[axis_c[0], Y, axis_c[1]]])
        Vc = np.concatenate(lay + [ctr]) if lay else ctr
        ids_prev = np.arange(nc) + (0 if end == 0 else (len(rings) - 1) * nc)
        Fc = []
        for li in range(len(lay)):
            ids = base + li * nc + np.arange(nc)
            a = ids_prev; b = np.roll(ids_prev, -1); c = ids; d = np.roll(ids, -1)
            Fc.append(np.c_[a, c, b]); Fc.append(np.c_[b, c, d]); ids_prev = ids
        cid = base + len(lay) * nc
        Fc.append(np.c_[ids_prev, np.full(nc, cid), np.roll(ids_prev, -1)])
        Fc = np.concatenate(Fc)
        if end == 0:
            Fc = Fc[:, [0, 2, 1]]
        V = np.r_[V, Vc]; F = np.r_[F, Fc]
    # outward: rings run clockwise seen from above; check with the side faces
    return V, orient_hexband(V, F)


def orient_hexband(V, F):
    cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    rad = np.c_[cen[:, 0], np.zeros(len(cen)), cen[:, 2]]
    side = np.abs(L.normalize(fn)[:, 1]) < 0.5
    if (np.einsum("ij,ij->i", fn[side], rad[side]) < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return F


def round_poly(P, rho, step, na=None):
    """Closed 2D polygon with every corner rounded (radius rho), resampled about every `step`. Returns points."""
    P = np.asarray(P, float); n = len(P); segs = []
    for i in range(n):
        p_prev, p, p_next = P[i - 1], P[i], P[(i + 1) % n]
        e1 = L.normalize(p - p_prev); e2 = L.normalize(p_next - p)
        turn = np.arctan2(e1[0] * e2[1] - e1[1] * e2[0], e1 @ e2)
        dd = rho * np.tan(abs(turn) / 2)
        t1 = p - e1 * dd; t2 = p + e2 * dd
        left = np.array([-e1[1], e1[0]]) * np.sign(turn)
        c = t1 + left * rho
        m = na or max(2, int(abs(turn) * rho / step) + 2)
        a0 = np.arctan2(*(t1 - c)[::-1]); arc = []
        for s in np.linspace(0, 1, m):
            a = a0 + turn * s; arc.append(c + rho * np.array([np.cos(a), np.sin(a)]))
        segs.append(np.array(arc))
    out = []
    for i in range(n):
        out.append(segs[i])
        a, b = segs[i][-1], segs[(i + 1) % n][0]
        l = np.linalg.norm(b - a); m = max(0, int(l / step) - 1)
        for s in np.arange(1, m + 1) / (m + 1):
            out.append((a + (b - a) * s)[None])
    return np.concatenate(out)


def extrude(sec_fn, ys, caps=(True, True)):
    """Rings sec_fn(Y) -> (n,2) plan points (same n for every Y) stacked up; ends closed by shrinking rings."""
    rings = [np.c_[sec_fn(y)[:, 0], np.full(len(sec_fn(y)), y), sec_fn(y)[:, 1]] for y in ys]
    nc = len(rings[0]); V = np.concatenate(rings); F = grid_faces(len(rings), nc)
    ctr_all = V.mean(0)
    for end, on in ((0, caps[0]), (-1, caps[1])):
        if not on:
            continue
        r0 = rings[end]; c = r0.mean(0)
        ids_prev = np.arange(nc) + (0 if end == 0 else (len(rings) - 1) * nc)
        base = len(V); lay = []; Fc = []
        for s in (0.66, 0.33):
            lay.append(c + (r0 - c) * s)
        for li in range(len(lay)):
            ids = base + li * nc + np.arange(nc)
            a = ids_prev; b = np.roll(ids_prev, -1); cc = ids; d = np.roll(ids, -1)
            Fc.append(np.c_[a, cc, b]); Fc.append(np.c_[b, cc, d]); ids_prev = ids
        cid = base + len(lay) * nc
        Fc.append(np.c_[ids_prev, np.full(nc, cid), np.roll(ids_prev, -1)])
        Fc = np.concatenate(Fc)
        if end == 0:                    # the two ends face opposite ways
            Fc = Fc[:, [0, 2, 1]]
        V = np.r_[V, np.concatenate(lay), c[None]]; F = np.r_[F, Fc]
    return V, orient_out(V, F, ctr_all)


# ------------------------------------------------------------------ measured levels (build units, Y up from eye level)
Y_FOOT0, Y_FOOT1 = -429.0, -389.0
Y_BS0, Y_BS1 = -389.0, -369.0          # bottom slab
Y_AB0, Y_AB1 = -369.0, -295.0          # band of little arches
Y_TS0, Y_TS1 = -295.0, -269.0          # top slab
Y_SILL0, Y_SILL1 = -269.0, -229.0      # the cage's bottom rail (moss on top)
Y_SPRING = 146.0                        # where the pointed arches start
Y_CORN0, Y_CORN1 = 274.4, 310.2         # riveted cornice
Y_DR0, Y_DR1 = 310.2, 337.0             # the dome's base ring
Y_DOME1 = 472.0                         # the dome meets the collar
Y_COL0, Y_COL1 = 472.0, 490.0
Y_CAP1 = 524.0

HB_TS = Hexa(171.0, 216.0, 282.5)       # top slab (front face as wide as painted, sticking out 28 past the posts)
HB_AB = Hexa(163.0, 205.0, 273.0)       # band of arches
HB_BS = Hexa(178.0, 222.0, 290.0)       # bottom slab
H_CORN = H0.offset(16.0)
H_SILL = H0.offset(-6.0)
POST_LEG, POST_DEPTH = 31.0, 30.0
W_GLASS = -16.0
DOME_A0, DOME_RATIO = 233.0, 0.843      # the dome's plan is an oval inside the six-sided cornice
DOME_PROF = np.array([[337, 220], [345, 218.5], [355, 213.6], [365, 210.7], [375, 207.4], [385, 201.9], [395, 197.5],
                      [405, 190.7], [415, 183.1], [425, 175.3], [435, 166.2], [445, 154.1], [455, 140.8], [465, 122.0],
                      [472, 112]], float)      # fitted so the dome's outline matches his, row by row
DOME_RIBS, DOME_RIB0 = 9, np.radians(10.5)


def face_point(hx, k, U, Y, W, off=0.0):
    """Point on face k: U along the face from its middle, Y up, W out from the face plane."""
    m = hx.face_mid(k, off)
    X = m[0] + U * hx.t[k][0] + W * hx.n[k][0]
    Z = m[1] + U * hx.t[k][1] + W * hx.n[k][1]
    return np.c_[X, Y, Z]


def pane_halfwidth(k):
    return H0.face_len()[k] / 2 - POST_LEG


# His pointed arches (measured on the front face, 1 unit = 1.096 px there): round at the sides (outer edge radius 112,
# inner 97.4, so the moulding is about 15 wide) and straightening into a point 129.6 (outer) and 117.7 (inner) above
# the spring line, the point just under the cornice. He painted the front arch 5 units left of the face's middle.
# (The narrower angled faces carry the front face's whole panel narrowed to their width: front_panel_on.)
ARCH = dict(du=-5.0, Ro=112.0, Ho=129.6, Ri=97.4, Hi=117.7)


def arch_params(k, inner=False):
    """Middle offset, radius of the round part, height of the point, for face k's arch (outer or inner edge)."""
    shrink = pane_halfwidth(0) - pane_halfwidth(k)
    du = ARCH["du"] * pane_halfwidth(k) / pane_halfwidth(0)
    return (du, ARCH["Ri"] - shrink, ARCH["Hi"]) if inner else (du, ARCH["Ro"] - shrink, ARCH["Ho"])


def arch_tangent(R, Hh):
    """Where the straight top meets the round side (half-width, height above the spring)."""
    return R * np.sqrt(max(1 - (R / Hh) ** 2, 0.0)), R * R / Hh


def arch_y(u, k, inner=False):
    du, R, Hh = arch_params(k, inner)
    x = np.abs(np.asarray(u, float) - du); xt, yt = arch_tangent(R, Hh)
    yc = np.sqrt(np.clip(R * R - x * x, 0, None))
    return Y_SPRING + np.where(x < xt, Hh - (Hh - yt) * x / xt, yc)


def arch_half(du, R, Hh, n1, n2, side):
    """One side of an arch edge from the spring to the point: n1 points round, n2 straight (side -1 left, +1 right)."""
    xt, yt = arch_tangent(R, Hh)
    a_t = np.arctan2(yt, xt)
    th = np.linspace(0, a_t, n1)
    arc = np.c_[R * np.cos(th), R * np.sin(th)]
    s_ = np.linspace(0, 1, n2 + 1)[1:]
    line = np.c_[xt * (1 - s_), yt + (Hh - yt) * s_]
    P = np.r_[arc, line]
    return np.c_[du + side * P[:, 0], Y_SPRING + P[:, 1]]


# ------------------------------------------------------------------ builders for shapes on a face (U along, Y up, W out)
def sheet(k, u_fn, y_lo_fn, y_hi_fn, w_fn, nu, nv, hx=H0, u_range=(-1, 1)):
    """A sheet on face k from a grid: U = u_fn(a), Y from y_lo(U) to y_hi(U), W = w_fn(a, b) (a, b in 0..1)."""
    a = np.linspace(0, 1, nu); b = np.linspace(0, 1, nv)
    A, B = np.meshgrid(a, b, indexing="ij")
    U = u_fn(A); Y = y_lo_fn(U) + (y_hi_fn(U) - y_lo_fn(U)) * B; W = w_fn(A, B)
    V = face_point(hx, k, U.ravel(), Y.ravel(), W.ravel())
    F = grid_faces(nu, nv, closed=False)
    m = hx.face_mid(k); n = hx.n[k]
    return V, orient_dir(V, F, np.array([n[0], 0, n[1]]))


def orient_dir(V, F, d):
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    if (fn @ d < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return F


def superell(a, b, sharp=4.0):
    return lambda t, q: (np.abs(np.cos(q) / a) ** sharp + np.abs(np.sin(q) / b) ** sharp) ** (-1 / sharp)


def bar(k, p0, p1, half_w, half_d, w_mid, step, game, hx=H0):
    """A straight bar on face k from (U,Y) p0 to p1, flat side to the viewer."""
    n = 2 if game else max(4, int(np.hypot(*(np.subtract(p1, p0))) / step))
    s = np.linspace(0, 1, n)
    U = p0[0] + (p1[0] - p0[0]) * s; Y = p0[1] + (p1[1] - p0[1]) * s
    path = face_point(hx, k, U, Y, np.full(n, w_mid))
    up = np.array([hx.n[k][0], 0, hx.n[k][1]])
    return L.tube(path, superell(half_d, half_w), n_around=8 if game else max(24, int(4 * (half_w + half_d) / step)),
                  up=up)


def ring_on_face(k, cu, cy, rad, half_w, half_d, w_mid, step, game, hx=H0):
    rx, ry = (rad, rad) if np.isscalar(rad) else rad
    n = 24 if game else max(64, int(2 * np.pi * max(rx, ry) / step))
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    path = face_point(hx, k, cu + rx * np.cos(th), cy + ry * np.sin(th), np.full(n, w_mid))
    up = np.array([hx.n[k][0], 0, hx.n[k][1]])
    return L.tube(path, superell(half_d, half_w), n_around=6 if game else max(24, int(4 * (half_w + half_d) / step)),
                  closed=True, up=up)


def subdiv_tris(V, F, n):
    """Split every triangle into n*n smaller ones (flat; points on shared edges are made once per triangle)."""
    outV, outF = [], []; base = 0
    ii, jj = np.meshgrid(np.arange(n + 1), np.arange(n + 1), indexing="ij"); keep = ii + jj <= n
    I = ii[keep]; J = jj[keep]
    idx = -np.ones((n + 1, n + 1), int); idx[I, J] = np.arange(len(I))
    tris = []
    for i in range(n):
        for j in range(n - i):
            tris.append([idx[i, j], idx[i + 1, j], idx[i, j + 1]])
            if i + j < n - 1:
                tris.append([idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]])
    tris = np.array(tris)
    for a, b, c in F:
        P = V[a] + (V[b] - V[a]) * (I[:, None] / n) + (V[c] - V[a]) * (J[:, None] / n)
        outV.append(P); outF.append(tris + base); base += len(P)
    return np.concatenate(outV), np.concatenate(outF)


def weld(V, F, tol=1e-6):
    q = np.round(V / tol).astype(np.int64)
    _, first, inv = np.unique(q, axis=0, return_index=True, return_inverse=True)
    return V[first], inv.ravel()[F]


# His compass rose (measured on the front pane, 1 unit = 1.096 picture pixels there): a four-pointed star inside the
# ring, its points tucked under the ring (46 up and down, 43 to the sides, notches 16 from the middle, each point a
# little full-bellied: 8.3 wide half way out), and four separate spikes outside the ring carrying the points on (bases
# on the ring, tips 80 up and down, 68 to the sides).
STAR = dict(cy=1.0, up=46.0, side=43.0, notch=16.0, belly=(0.52, 8.3), w0=-7.0, w1=4.5,
            spikes=((0, 1, 50.0, 80.0, 7.3), (1, 0, 46.0, 68.0, 7.6), (0, -1, 50.0, 81.0, 7.3), (-1, 0, 46.0, 68.0, 7.6)),
            sw0=-7.5, sw1=1.0, swt=-4.0)
ROSE_U = -2.5      # he painted the compass rose 2.5 units left of the face's middle


def star(k, step, game, hx=H0):
    """The compass rose's star: four ridged points (a fan from a raised middle, so every point is a real ridge) and
    the four spikes outside the ring (each a ridged arrowhead, closed underneath)."""
    out = []
    fb, hb = STAR["belly"]
    tips = [(0, STAR["up"]), (STAR["side"], 0), (0, -STAR["up"]), (-STAR["side"], 0)]
    for i, (tx, ty) in enumerate(tips):
        ax = np.array([tx, ty]) / np.hypot(tx, ty); pp = np.array([ax[1], -ax[0]])      # pp: clockwise side
        ln = np.hypot(tx, ty)
        out.append((tx, ty))
        out.append(tuple(ax * ln * fb + pp * hb))                     # the point's clockwise flank
        a = np.pi / 4 - i * np.pi / 2                                  # the notch after this point, going clockwise
        out.append((STAR["notch"] * np.cos(a), STAR["notch"] * np.sin(a)))
        nx, ny = tips[(i + 1) % 4]; ax2 = np.array([nx, ny]) / np.hypot(nx, ny); ln2 = np.hypot(nx, ny)
        out.append(tuple(ax2 * ln2 * fb - np.array([ax2[1], -ax2[0]]) * hb))   # the next point's other flank
    out = np.array(out)
    P2 = np.r_[[[0.0, 0.0]], out]
    Wv = np.r_[STAR["w1"], np.full(len(out), STAR["w0"])]
    nrm = np.array([hx.n[k][0], 0, hx.n[k][1]])
    V = face_point(hx, k, rose_u(k) + P2[:, 0], STAR["cy"] + P2[:, 1], Wv)
    nO = len(out)
    F = orient_dir(V, np.array([[0, 1 + i, 1 + (i + 1) % nO] for i in range(nO)]), nrm)
    meshes = [(V, F)]
    for dx, dy, rb, rt, hw in STAR["spikes"]:
        ax = np.array([dx, dy], float); pp = np.array([-dy, dx], float)
        Q = np.array([ax * rb + pp * hw, ax * rb, ax * rb - pp * hw, ax * rt])
        Wq = np.array([STAR["sw0"], STAR["sw1"], STAR["sw0"], STAR["swt"]])
        Vq = face_point(hx, k, rose_u(k) + Q[:, 0], STAR["cy"] + Q[:, 1], Wq)
        top = orient_dir(Vq, np.array([[0, 1, 3], [1, 2, 3]]), nrm)
        under = orient_dir(Vq, np.array([[0, 2, 3]]), -nrm)
        meshes.append((Vq, np.r_[top, under]))
    if game:
        return merge(meshes)
    sub = []
    for Vm, Fm in meshes:
        n = max(6, int(np.linalg.norm(Vm[Fm[:, 1]] - Vm[Fm[:, 0]], axis=1).max() / step / 1.6))
        sub.append(weld(*subdiv_tris(Vm, Fm, n), 1e-4))
    return merge(sub)


def dome_bump(center, normal, rad, height, step, game):
    """A rivet or bolt head: a low dome standing on a surface."""
    nth = 8 if game else max(24, int(2 * np.pi * rad / step))
    nr = 3 if game else max(5, int(rad / step))
    th = np.linspace(0, np.pi / 2, nr + 1)
    rt = np.r_[rad * 1.04, rad * np.cos(th)]; yt = np.r_[-1.0, height * np.sin(th)]
    rt[-1] = 0.0
    V, F = L.lathe(rt, yt, len(rt), [0, 0, 0], n_theta=nth)
    n = L.normalize(np.asarray(normal, float))
    ref = np.array([0, 1.0, 0]) if abs(n[1]) < 0.9 else np.array([1.0, 0, 0])
    e1 = L.normalize(np.cross(ref, n)); e2 = np.cross(n, e1)
    V = np.asarray(center, float) + V[:, 0:1] * e1 + V[:, 1:2] * n + V[:, 2:3] * e2
    return V, orient_out(V, F, np.asarray(center, float))    # (that frame is mirrored: it turned them inside out)


def oval_lathe(prof, ratio_fn, n_theta, rmod=None):
    """Turn a profile [(r, Y), ...] round the Y axis on an oval plan (Z squeezed by ratio_fn(Y))."""
    prof = np.asarray(prof, float)
    V, F = L.lathe(prof[:, 0], prof[:, 1], len(prof), [0, 0, 0], ref=(0, 0, 1), n_theta=n_theta, rmod=rmod)
    V[:, 2] *= ratio_fn(V[:, 1])
    return V, F


def dome_ratio(Y):
    return np.interp(Y, [Y_DR1, Y_DOME1], [DOME_RATIO, 1.0])


def dome_r(Y):
    return np.interp(Y, DOME_PROF[:, 0], DOME_PROF[:, 1])


def dome_point(phi, Y, out=0.0):
    """Point on the dome at its turning angle phi (0 = front) and height Y, pushed `out` along the surface normal."""
    A = dome_r(Y); rt = dome_ratio(Y)
    P = np.c_[A * np.sin(phi), Y, A * rt * np.cos(phi)]
    if np.any(out):
        dY = 0.5
        P1 = np.c_[dome_r(Y + dY) * np.sin(phi), Y + dY, dome_r(Y + dY) * dome_ratio(Y + dY) * np.cos(phi)]
        P2 = np.c_[A * np.sin(phi + 0.01), Y, A * rt * np.cos(phi + 0.01)]
        n = L.normalize(np.cross(P2 - P, P1 - P))
        n = np.where((np.einsum("ij,ij->i", n, np.c_[P[:, 0], np.zeros(len(P)), P[:, 2]]) < 0)[:, None], -n, n)
        P = P + n * np.asarray(out, float).reshape(-1, 1)
    return P


# ------------------------------------------------------------------ the strap loop and the carrying ring
STRAP = dict(x=6.0, z=0.0, az=np.radians(-35.0), gap=45.0, width=60.0, thick=9.0, y0=Y_CAP1 - 2, ybend=552.5)
RING = dict(x=6.0, y=628.0, z=0.0, R=69.0, r=10.0, az=np.radians(0.0), lean=np.radians(0.0))


def strap_frame():
    az = STRAP["az"]
    zl = np.array([np.sin(az), 0, np.cos(az)])          # from the back leg toward the front leg
    xl = np.array([np.cos(az), 0, -np.sin(az)])         # across the strap (the hole's axis)
    return xl, zl


def strap_mesh(step, game):
    g, y0, yb = STRAP["gap"], STRAP["y0"], STRAP["ybend"]
    xl, zl = strap_frame(); o = np.array([STRAP["x"], 0, STRAP["z"]])
    n_leg = 2 if game else max(6, int((yb - y0) / step))
    n_arc = 8 if game else max(24, int(np.pi * g / step))
    pts = []
    for y in np.linspace(y0, yb, n_leg)[:-1]:
        pts.append((g, y))
    for a in np.linspace(0, np.pi, n_arc):
        pts.append((g * np.cos(a), yb + g * np.sin(a)))
    for y in np.linspace(yb, y0, n_leg)[1:]:
        pts.append((-g, y))
    pts = np.array(pts)
    path = o + pts[:, 0:1] * zl + pts[:, 1:2] * np.array([0, 1.0, 0])
    rf = superell(STRAP["width"] / 2, STRAP["thick"] / 2, 5.0)
    V, F = L.tube(path, rf, n_around=10 if game else max(48, int(2 * STRAP["width"] / step)), up=xl)
    return V, F


def ring_frame():
    az, lean = RING["az"], RING["lean"]
    nrm = np.array([np.sin(az), 0, np.cos(az)])              # the ring faces this way
    e1 = np.array([np.cos(az), 0, -np.sin(az)])              # across
    e2 = np.array([0, 1.0, 0])
    R = L.rot_axis(nrm, lean)
    return R @ e1, R @ e2, nrm


def ring_mesh(step, game):
    e1, e2, nrm = ring_frame(); c = np.array([RING["x"], RING["y"], RING["z"]])
    n = 28 if game else max(200, int(2 * np.pi * RING["R"] / step))
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    path = c + RING["R"] * (np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2)
    return L.tube(path, RING["r"], n_around=10 if game else max(48, int(2 * np.pi * RING["r"] / step)),
                  closed=True, up=nrm)


# ------------------------------------------------------------------ all parts
FEET = [(-140.0, 165.0, 0.0), (140.0, 165.0, 0.0), (-255.0, 0.0, 90.0), (255.0, 0.0, 90.0),
        (-143.5, -165.0, 0.0), (143.5, -165.0, 0.0)]


def foot_mesh(X, Z, rot, step, game):
    rot = np.radians(rot)
    c, s = np.cos(rot), np.sin(rot)
    P0 = round_poly([(-44, -33), (44, -33), (44, 33), (-44, 33)], 5.0, 99 if game else step, na=2 if game else None)
    def sec(y):
        f = (y - Y_FOOT0) / (Y_FOOT1 - Y_FOOT0)
        hx, hz = 44 - 9 * f, 33 - 6 * f            # each foot narrows a little upward (same points, scaled)
        P = P0 * [hx / 44, hz / 33]
        return np.c_[X + P[:, 0] * c + P[:, 1] * s, Z - P[:, 0] * s + P[:, 1] * c]
    ys = np.linspace(Y_FOOT0, Y_FOOT1 + 1, 2 if game else max(8, int(40 / step)))
    return extrude(sec, ys)


def post_section(k, off_out=0.0, depth=POST_DEPTH, leg=POST_LEG):
    C = H0.corners(off_out)[k]; Ci = H0.corners(off_out - depth)[k]
    tk, tk1 = H0.t[k], H0.t[(k + 1) % 6]; nk, nk1 = H0.n[k], H0.n[(k + 1) % 6]
    P1 = C - leg * tk; P2 = C + leg * tk1
    return np.array([P1, C, P2, P2 - depth * nk1, Ci, P1 - depth * nk])


def post_mesh(k, step, game):
    P = post_section(k)
    if game:
        R = round_poly(P[::-1], 1.5, 999, na=2)
    else:
        R = round_poly(P[::-1], 2.5, step)
    ys = np.linspace(Y_TS1 - 2, Y_CORN0 + 2, 2 if game else max(10, int((Y_CORN0 - Y_TS1) / step)))
    return extrude(lambda y: R, ys, caps=(False, False))


def arch_curves(k, n_v, n_a):
    """Outer and inner edges of face k's door-shaped frame, matched point for point: up the left side (a thin strip
    along the post, spreading to the arch's foot), round and up the pointed arch, down the right side. Also returns
    how far up the arch each point is (0 on the side strips, 1 on the arch)."""
    sp = pane_halfwidth(k)
    du, Ro, Ho = arch_params(k); _, Ri, Hi = arch_params(k, inner=True)
    ys = np.linspace(Y_SILL1 - 2, Y_SPRING, n_v)
    ramp = np.clip((ys - (Y_SPRING - 24)) / 24, 0, 1)
    n1 = max(3, int(n_a * 0.6)); n2 = max(2, n_a - n1)
    curves = {}
    for side in (-1, 1):
        o_strip = np.c_[side * sp + (du + side * Ro - side * sp) * ramp, ys]
        i_strip = np.c_[side * (sp - 8) + (du + side * Ri - side * (sp - 8)) * ramp, ys]
        o_arc = arch_half(du, Ro, Ho, n1, n2, side)[1:]
        i_arc = arch_half(du, Ri, Hi, n1, n2, side)[1:]
        curves[side] = (o_strip, i_strip, o_arc, i_arc)
    oL, iL, oaL, iaL = curves[-1]; oR, iR, oaR, iaR = curves[1]
    outer = np.r_[oL, oaL, oaR[::-1][1:], oR[::-1]]
    inner = np.r_[iL, iaL, iaR[::-1][1:], iR[::-1]]
    arch = np.r_[ramp, np.ones(len(oaL) + len(oaR) - 1), ramp[::-1]]
    return outer, inner, arch


W_PLATE = -7.0
W_ARCH_F, W_STRIP_F, W_FRAME_B = 1.5, -6.0, -12.0      # the arch moulding stands on the posts; the strips below are lower


def frame_mesh(k, step, game):
    n_v = 3 if game else max(10, int((Y_SPRING - Y_SILL1) / step))
    n_a = 7 if game else max(20, int(150 / step))
    o, i, ar = arch_curves(k, n_v, n_a)
    na = 3 if game else max(8, int(14 / step))
    b = np.linspace(0, 1, na)
    shape = np.sqrt(np.clip(np.sin(np.pi * np.clip(b * 1.08 - 0.04, 0, 1)), 0, 1))
    wf = W_STRIP_F + (W_ARCH_F - W_STRIP_F) * ar
    Wg = W_FRAME_B + (wf[:, None] - W_FRAME_B) * shape[None, :]
    P = o[:, None, :] + (i - o)[:, None, :] * b[None, :, None]
    V = face_point(H0, k, P[..., 0].ravel(), P[..., 1].ravel(), Wg.ravel())
    F = grid_faces(len(o), na, closed=False)
    return V, orient_dir(V, F, np.array([H0.n[k][0], 0, H0.n[k][1]]))


def pane_mesh(k, step, game):
    s = pane_halfwidth(k) + 4
    nu = 9 if game else max(20, int(2 * s / step)); nv = 7 if game else max(20, int(400 / step))
    return sheet(k, lambda a: -s + 2 * s * a, lambda u: np.full_like(u, Y_SILL1 - 2),
                 lambda u: np.minimum(arch_y(u, k) + 3, Y_CORN0), lambda a, b: np.full_like(a, W_GLASS), nu, nv)


def plate_mesh(k, step, game):
    s = pane_halfwidth(k) + 3
    nu = 9 if game else max(20, int(2 * s / step)); nv = 3 if game else max(6, int(60 / step))
    return sheet(k, lambda a: -s + 2 * s * a, lambda u: arch_y(u, k) - 4,
                 lambda u: np.full_like(u, Y_CORN0 + 1), lambda a, b: np.full_like(a, W_PLATE), nu, nv)


SPOKES = dict(top_meet=51.0, low_out=-172.5, low_meet=-36.0)   # the bars meet at the ring's top and bottom
H_BAR_Y = 1.5
ROSE_RING = dict(rx=40.6, ry=45.0, cy=1.0, half_w=6.3)   # the compass ring: painted taller than wide, a broad band


def rose_u(k):
    return ROSE_U * pane_halfwidth(k) / pane_halfwidth(0)


def bars_meshes(k, step, game):
    s = pane_halfwidth(k) + 4; u0 = rose_u(k); w = W_GLASS + 4
    return [bar(k, (-s, Y_SPRING), (u0, SPOKES["top_meet"]), 6.0, 4.0, w, step, game),
            bar(k, (s, Y_SPRING), (u0, SPOKES["top_meet"]), 6.0, 4.0, w, step, game),
            bar(k, (-s, SPOKES["low_out"]), (u0, SPOKES["low_meet"]), 6.0, 4.0, w, step, game),
            bar(k, (s, SPOKES["low_out"]), (u0, SPOKES["low_meet"]), 6.0, 4.0, w, step, game),
            bar(k, (-s, H_BAR_Y), (s, H_BAR_Y), 7.5, 4.0, w, step, game)]


def compass_ring_mesh(k, step, game):
    return ring_on_face(k, rose_u(k), ROSE_RING["cy"], (ROSE_RING["rx"], ROSE_RING["ry"]), ROSE_RING["half_w"], 5.0, W_GLASS + 5.5,
                        step, game)


def hinge_meshes(step, game):
    out = []
    s = pane_halfwidth(0)
    for yc in (146.0, -194.0):
        V, F = sheet(0, lambda a: (s - 6) + (H0.a - (s - 6)) * a, lambda u: np.full_like(u, yc - 22),
                     lambda u: np.full_like(u, yc + 22), lambda a, b: 3.5 - 3.0 * (np.abs(2 * b - 1) > 0.94),
                     3 if game else 30, 3 if game else 50)
        out.append(("hinge_leaf", V, F))
        C = H0.corners(0)[0]; bis = L.normalize(H0.n[0] + H0.n[1])
        cx, cz = C + bis * 2.0
        ys = np.linspace(yc - 23, yc + 23, 3 if game else 60)
        rr = (lambda y: np.full_like(y, 7.0)) if game else (lambda y: 7.0 - 1.4 * (np.abs(((y - yc) / 46 * 3 + 1.5) % 1 - 0.5) > 0.45))
        def sec(y, rr=rr, cx=cx, cz=cz):
            th = np.linspace(0, 2 * np.pi, 8 if game else 48, endpoint=False)
            r = rr(np.array([y]))[0]
            return np.c_[cx + r * np.sin(th), cz + r * np.cos(th)]
        V, F = extrude(sec, ys)
        out.append(("hinge_pin", V, F))
    return out


def post_bolts(step, game):
    out = []
    s_all = [pane_halfwidth(k) for k in range(6)]
    for k in range(6):                      # corner k: legs on face k (before) and face k+1 (after)
        for j, sign in ((k, +1), ((k + 1) % 6, -1)):
            Lf = H0.face_len()[j] / 2
            u = sign * (Lf - 15.0)
            for y in (-250.0, -180.0):
                if y == -180.0 and k not in (5, 2):
                    continue                 # painted only on the front-left post (and its twin half a turn round)
                P = face_point(H0, j, np.array([u]), np.array([y]), np.array([0.0]))[0]
                out.append(L.normalize(np.array([H0.n[j][0], 0, H0.n[j][1]])) * 0 + P)
    bolts = []
    for P in out:
        # which face does it sit on: the nearest face plane
        j = int(np.argmax([H0.n[q] @ P[[0, 2]] - H0.d[q] for q in range(6)]))
        bolts.append(dome_bump(P, [H0.n[j][0], 0, H0.n[j][1]], 7.5, 6.0, step, game))
    for k in range(6):
        if k == 1:
            continue                         # beside the upper hinge
        P = face_point(H0, k, np.array([-(s_all[k] + 15.5)]), np.array([Y_SPRING]), np.array([0.0]))[0]
        bolts.append(dome_bump(P, [H0.n[k][0], 0, H0.n[k][1]], 9.5, 7.0, step, game))
    return bolts


def cornice_rivets(step, game):
    out = []
    Lf = H_CORN.face_len()
    for k in range(6):
        for u in ((-100.0, -7.5, 90.0) if k in (0, 3) else (-0.36 * Lf[k], 0.0, 0.36 * Lf[k])):
            P = face_point(H_CORN, k, np.array([u]), np.array([(Y_CORN0 + Y_CORN1) / 2]), np.array([0.0]))[0]
            out.append(dome_bump(P, [H_CORN.n[k][0], 0, H_CORN.n[k][1]], 8.0, 6.0, step, game))
    return out


def merge(meshes):
    Vs, Fs, off = [], [], 0
    for V, F in meshes:
        Vs.append(V); Fs.append(F + off); off += len(V)
    return np.concatenate(Vs), np.concatenate(Fs)


PANEL_TURNED = {1: 60, 2: 120, 4: 240, 5: 300}   # the four angled faces: the front panel turned round by this much


def panel_squeeze(k):
    """How much narrower face k is than the front face between its corner posts."""
    return pane_halfwidth(k) / pane_halfwidth(0)


def front_panel_on(k, V, F):
    """A shape built on the front face, moved onto face k: turned round the upright axis and narrowed to face k's
    width between the posts (heights and depths kept), so the front face's paint lands on it point for point."""
    xz = V[:, [0, 2]] - H0.face_mid(0)
    U = xz @ H0.t[0]; W = xz @ H0.n[0]
    return face_point(H0, k, U * panel_squeeze(k), V[:, 1], W), F


def front_panel_from(k):
    """The other way: a point on face k's panel -> the matching point on the front face's panel."""
    def T(X):
        xz = X[:, [0, 2]] - H0.face_mid(k)
        U = xz @ H0.t[k]; W = xz @ H0.n[k]
        return face_point(H0, 0, U / panel_squeeze(k), X[:, 1], W)
    return T


def part_specs():
    """Every part: name -> (builder(step, game) -> (V, F), sculpt step, how hidden points are painted, node).
    Hidden points: 'rot' copy the point half a turn round the upright axis (the six-sided body is the same front and
    back); 'dome' turn by whole dome segments onto the front segment; 'strap' and 'ring' mirror to their front side."""
    S = {}
    for i, (X, Z, r) in enumerate(FEET):
        S[f"foot{i}"] = (lambda st, g, X=X, Z=Z, r=r: foot_mesh(X, Z, r, st, g), 0.9, "foot", "body")
    S["slab_bottom"] = (lambda st, g: hexband(HB_BS, [(-40, Y_BS0), (-3, Y_BS0), (0, Y_BS0 + 3), (0, Y_BS1 - 3),
                                                      (-3, Y_BS1), (-30, Y_BS1)], 6.0, st, game=g, game_nf=3), 1.0, "rot", "body")
    S["arcade"] = (lambda st, g: hexband(HB_AB, [(-12, Y_AB0), (0, Y_AB0 + 1), (0, Y_AB1 - 1), (-12, Y_AB1)], 4.0, st,
                                         caps=(False, False), game=g, game_nf=4), 0.9, "rot", "body")
    S["slab_top"] = (lambda st, g: hexband(HB_TS, [(-40, Y_TS0), (-2, Y_TS0), (0, Y_TS0 + 2), (0, Y_TS1 - 4),
                                                   (-4, Y_TS1), (-50, Y_TS1)], 6.0, st, game=g, game_nf=3), 0.9, "rot", "body")
    S["sill"] = (lambda st, g: hexband(H_SILL, [(-24, Y_SILL0), (0, Y_SILL0), (0, Y_SILL1 - 3), (-3, Y_SILL1),
                                                (-24, Y_SILL1)], 3.0, st, caps=(False, False), game=g, game_nf=2), 0.9, "rot", "body")
    for k in range(6):
        S[f"post{k}"] = (lambda st, g, k=k: post_mesh(k, st, g), 1.0, "rot", "body")
    # everything between the posts on the four angled faces is the front face's panel turned round and narrowed to
    # their width (the same shapes, so the front's paint lands on them); the back face's panel is the front's turned
    # half round (the same width)
    face_fns = dict(pane=(pane_mesh, 0.6, "glow"), plate=(plate_mesh, 0.9, "body"), frame=(frame_mesh, 0.8, "body"),
                    bars=(lambda k, st, g: merge(bars_meshes(k, st, g)), 0.7, "body"),
                    cring=(compass_ring_mesh, 0.6, "body"), star=(star, 0.6, "body"))
    for k in range(6):
        for nm, (fn, st0, node) in face_fns.items():
            if k in PANEL_TURNED:
                S[f"{nm}{k}"] = (lambda st, g, fn=fn, k=k: front_panel_on(k, *fn(0, st, g)), st0, "rot", node)
            else:
                S[f"{nm}{k}"] = (lambda st, g, fn=fn, k=k: fn(k, st, g), st0, "rot", node)
    S["hinges"] = (lambda st, g: merge([(V, F) for _, V, F in hinge_meshes(st, g)]), 0.6, "near", "body")
    S["bolts"] = (lambda st, g: merge(post_bolts(st, g)), 0.6, "rot", "body")
    S["cornice"] = (lambda st, g: hexband(H_CORN, [(-24, Y_CORN0), (-2, Y_CORN0), (0, Y_CORN0 + 2), (0, Y_CORN1 - 3),
                                                   (-3, Y_CORN1), (-36, Y_CORN1)], 4.0, st, caps=(False, True), game=g,
                                          game_nf=3), 0.9, "rot", "body")
    S["rivets"] = (lambda st, g: merge(cornice_rivets(st, g)), 0.6, "rot", "body")
    def dome_ring(st, g):
        prof = [(DOME_A0 - 30, Y_DR0), (DOME_A0, Y_DR0), (DOME_A0, Y_DR1 - 3), (DOME_A0 - 3, Y_DR1), (DOME_A0 - 14, Y_DR1)]
        pr = np.asarray(prof, float) if g else resample_profile(prof, st)[0]
        V, F = oval_lathe(pr, lambda Y: np.full_like(Y, DOME_RATIO), 40 if g else int(2 * np.pi * DOME_A0 / st))
        return V, orient_hexband(V, F)          # (the lathe turned it inside out: it showed as a dark gap)
    S["dome_ring"] = (dome_ring, 1.0, "domefoot", "body")
    def dome(st, g):
        ys = DOME_PROF[:, 0] if g else np.arange(DOME_PROF[0, 0], DOME_PROF[-1, 0] + 0.01, st)
        if g:
            ys = np.r_[337, 350, 370, 395, 420, 440, 455, 465, 472.0]
        prof = np.c_[dome_r(ys), ys]
        prof = np.r_[prof, [[prof[-1, 0] - 20, ys[-1]]]]
        return oval_lathe(prof, dome_ratio, 54 if g else int(2 * np.pi * DOME_A0 / st))
    S["dome"] = (dome, 1.0, "dome", "body")
    def ribs(st, g):
        out = []
        for i in range(DOME_RIBS):
            phi = DOME_RIB0 + i * 2 * np.pi / DOME_RIBS
            ys = np.linspace(Y_DR1 - 1, Y_DOME1 + 1, 6 if g else int(160 / st))
            path = dome_point(np.full(len(ys), phi), ys, out=2.5)
            nrm = L.normalize(path[0] - np.array([0, path[0, 1], 0]))
            out.append(L.tube(path, superell(3.5, 6.5), n_around=6 if g else 40, up=nrm))
        return merge(out)
    S["ribs"] = (ribs, 0.6, "dome", "body")
    def collar(st, g):
        prof = [(96, Y_COL0), (108, Y_COL0), (111, Y_COL0 + 4), (111, Y_COL1 - 4), (108, Y_COL1), (96, Y_COL1)]
        pr = np.asarray(prof, float) if g else resample_profile(prof, st)[0]
        return oval_lathe(pr, lambda Y: np.ones_like(Y), 32 if g else int(2 * np.pi * 111 / st))
    S["collar"] = (collar, 0.7, "round", "body")
    def cap(st, g):
        prof = [(100, Y_COL1 - 1), (97, 500), (88, 510), (74, 518), (62, 523), (0, Y_CAP1)]
        pr = np.asarray(prof, float) if g else resample_profile(prof, st)[0]
        return oval_lathe(pr, lambda Y: np.ones_like(Y), 28 if g else int(2 * np.pi * 100 / st))
    S["cap"] = (cap, 0.7, "round", "body")
    S["strap"] = (strap_mesh, 0.6, "strap", "body")
    def strap_rivet(st, g):
        xl, zl = strap_frame()
        P = np.array([STRAP["x"], 549.0, STRAP["z"]]) + zl * (STRAP["gap"] + STRAP["thick"] / 2)
        return dome_bump(P, zl, 9.0, 6.0, st, g)
    S["strap_rivet"] = (strap_rivet, 0.5, "strap", "body")
    S["ring"] = (ring_mesh, 0.6, "ring", "body")
    return S


# ------------------------------------------------------------------ checking the shapes against his picture
def raster_ids(meshes, shape):
    """Depth-buffered drawing of meshes (list of (id, V, F)) with the picture's projection -> id image (-1 = none)."""
    H, W = shape
    ids = np.full(shape, -1, np.int64); zb = np.full(shape, -np.inf)
    for pid, V, F in meshes:
        c, r, z = proj(V)
        for f in F:
            x = c[f]; y = r[f]; zz = z[f]
            x0, x1 = int(max(np.floor(x.min()), 0)), int(min(np.ceil(x.max()), W - 1))
            y0, y1 = int(max(np.floor(y.min()), 0)), int(min(np.ceil(y.max()), H - 1))
            if x1 < x0 or y1 < y0:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.0, np.arange(y0, y1 + 1) + 0.0)
            den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if abs(den) < 1e-9:
                continue
            w0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
            w1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
            w2 = 1 - w0 - w1
            m = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
            if not m.any():
                continue
            zp = w0 * zz[0] + w1 * zz[1] + w2 * zz[2]
            sub = zb[y0:y1 + 1, x0:x1 + 1]; sid = ids[y0:y1 + 1, x0:x1 + 1]
            upd = m & (zp > sub)
            sub[upd] = zp[upd]; sid[upd] = pid
    return ids


def design_overlay():
    os.makedirs(SCR, exist_ok=True)
    img = load(ART_REL)
    S = part_specs(); names = list(S)
    meshes = []
    for i, nm in enumerate(names):
        V, F = S[nm][0](1.0, True)
        meshes.append((i, V, F))
    ids = raster_ids(meshes, img.shape[:2])
    edge = (ids != np.roll(ids, 1, 0)) | (ids != np.roll(ids, 1, 1))
    o = img.copy().astype(np.float32) * 0.85
    o[edge] = [0, 255, 0]
    Image.fromarray(o.astype(np.uint8)).save(f"{SCR}/design_overlay.png")
    for nm, box, z in (("top", (380, 0, 880, 420), 2), ("mid", (330, 380, 930, 760), 2), ("low", (320, 740, 940, 1200), 2),
                       ("face", (470, 400, 750, 760), 3), ("ring", (530, 0, 730, 250), 4)):
        c = Image.fromarray(o.astype(np.uint8)).crop(box)
        c = c.resize((c.width * z, c.height * z), Image.LANCZOS); c.save(f"{SCR}/design_{nm}.png")
    tot = sum(len(m[2]) for m in meshes)
    print("game triangles (rough):", tot, {nm: len(meshes[i][2]) for i, nm in enumerate(names)})


# ------------------------------------------------------------------ painting from his picture
FACE_MIN, TOL, DEEP = 0.12, 3.0, 60.0
# how squarely a point must face the viewer to take its colour straight from the picture: glass down to a grazing
# 0.12 (the angled panes are seen slantwise), metal 0.2, the round parts and the dome more, so the purple and cream
# light he painted along their outlines is not stretched over their sides
FACE_KIND = {"rot": 0.3, "foot": 0.4, "round": 0.45, "dome": 0.35, "domefoot": 0.35, "ring": 0.2, "strap": 0.2, "near": 0.2}
LEDGE_FACING = 0.08               # the base's and the rail's tops: seen at a grazing angle, painted all the same
ROUND_WIN = np.radians(60.0)     # round parts: the front 60 degrees are painted from the picture, then repeated round


def group_of(nm):
    """Parts painted from the same stretch of his picture share a group (and its colour layer)."""
    if nm.startswith("pane"):
        return "glass"
    if nm.startswith(("bars", "cring", "star")):
        return "rose"
    for pre, g in (("frame", "frame"), ("plate", "plate"), ("post", "posts"), ("foot", "base")):
        if nm.startswith(pre):
            return g
    if nm in ("slab_bottom", "arcade", "slab_top"):
        return "base"
    if nm in ("cornice", "rivets"):
        return "cornice"
    if nm in ("dome", "ribs", "dome_ring"):
        return "dome"
    if nm in ("strap", "strap_rivet"):
        return "strap"
    return nm


def splat_buffer(parts, shape):
    """For every picture pixel, the nearest sculpt surface and which group it belongs to."""
    H, W = shape
    pix_l, dep_l, grp_l = [], [], []
    gid = {}
    for p in parts:
        g = gid.setdefault(group_of(p.name), len(gid))
        pts = np.r_[p.V, p.V[p.F].mean(1)]
        c, r, z = proj(pts)
        for dc in (0, 1):
            for dr in (0, 1):
                ci = np.floor(c).astype(np.int64) + dc; ri = np.floor(r).astype(np.int64) + dr
                ok = (ci >= 0) & (ci < W) & (ri >= 0) & (ri < H)
                pix_l.append(ri[ok] * W + ci[ok]); dep_l.append(z[ok].astype(np.float32))
                grp_l.append(np.full(int(ok.sum()), g, np.int16))
    pix = np.concatenate(pix_l); dep = np.concatenate(dep_l); grp = np.concatenate(grp_l)
    del pix_l, dep_l, grp_l
    order = np.lexsort((-dep, pix)); ps = pix[order]
    sel = order[np.r_[True, ps[1:] != ps[:-1]]]
    zb = np.full(H * W, -np.inf, np.float32); ids = np.full(H * W, -1, np.int16)
    zb[pix[sel]] = dep[sel]; ids[pix[sel]] = grp[sel]
    return zb.reshape(H, W), ids.reshape(H, W), gid


def fill_layer(pic, m, box):
    """His colours where m, carried smoothly into the rest of the box (blurs of growing size, normalised): what a
    part looks like where something else stands in front of it in the picture."""
    r0, r1, c0, c1 = box
    P = pic[r0:r1, c0:c1].astype(np.float32); mm = m[r0:r1, c0:c1]
    out = np.zeros_like(P); done = mm.copy(); out[mm] = P[mm]
    mf = mm.astype(np.float32)
    for sg in (1.5, 3, 6, 12, 24, 48):
        den = nd.gaussian_filter(mf, sg)
        take = ~done & (den > 0.03)
        if take.any():
            for ch in range(3):
                num = nd.gaussian_filter(P[..., ch] * mf, sg)
                out[..., ch][take] = num[take] / den[take]
            done |= take
    if (~done).any():
        out[~done] = P[mm].mean(0) if mm.any() else 0
    full = np.zeros(pic.shape, np.float32); full[r0:r1, c0:c1] = out
    return full


def lum(img):
    return img.astype(np.float32) @ np.array([0.3, 0.55, 0.15], np.float32) / 255


def rib_warp_table():
    """The dome's ribs are equally spaced in the model; his three front ribs are not quite. The dome is painted from
    a turning angle nudged so each model rib takes his rib's colour (cols 503, 655, 785 at the dome's foot)."""
    want = {8: 503.0, 0: 655.0, 1: 785.0}
    model, painted = [], []
    for i, col in want.items():
        phi_m = DOME_RIB0 + (i if i < 5 else i - 9) * 2 * np.pi / DOME_RIBS
        ph = np.linspace(phi_m - 0.4, phi_m + 0.4, 801)
        c, r, z = proj(dome_point(ph, np.full(len(ph), 341.0), out=2.5))
        model.append(phi_m); painted.append(ph[np.argmin(np.abs(c - col))])
    model = np.array(model); painted = np.array(painted); o = np.argsort(model)
    model, painted = model[o], painted[o]
    seg = 2 * np.pi / DOME_RIBS
    xm = np.r_[model[0] - seg, model, model[-1] + seg]; xp = np.r_[painted[0] - seg, painted, painted[-1] + seg]
    return xm, xp


def dome_param(V):
    A = dome_r(V[:, 1]); rt = dome_ratio(V[:, 1])
    phi = np.arctan2(V[:, 0] / A, V[:, 2] / (A * rt))
    rho = np.hypot(V[:, 0] / A, V[:, 2] / (A * rt))
    return phi, rho, A, rt


def dome_set_phi(V, phi, rho, A, rt):
    return np.c_[rho * A * np.sin(phi), V[:, 1], rho * A * rt * np.cos(phi)]


def make_mapfn(kind):
    """Where a point the picture does not show takes its paint: the matching point on the side he painted."""
    seg = 2 * np.pi / DOME_RIBS
    ref = DOME_RIB0 - seg / 2                       # middle of the front dome segment (between his ribs at 503 and 655)
    if kind == "rot":
        return lambda V, N: (V * [-1, 1, -1], N * [-1, 1, -1])
    if kind == "round":
        def f(V, N):
            th = np.arctan2(V[:, 0], V[:, 2]) - np.radians(YAW)
            d = ((th + ROUND_WIN / 2) % ROUND_WIN - ROUND_WIN / 2) - th
            c, s_ = np.cos(d), np.sin(d)
            rot = lambda A: np.c_[A[:, 0] * c + A[:, 2] * s_, A[:, 1], A[:, 2] * c - A[:, 0] * s_]
            return rot(V), rot(N)
        return f
    if kind in ("dome", "domefoot"):
        def f(V, N):
            phi, rho, A, rt = dome_param(V)
            k = np.round((phi - ref) / seg)
            q = dome_set_phi(V, phi - k * seg, rho, A, rt)
            ang = -k * seg
            c, s_ = np.cos(ang), np.sin(ang)
            n2 = np.c_[N[:, 0] * c + N[:, 2] * s_, N[:, 1], -N[:, 0] * s_ + N[:, 2] * c]
            return q, n2
        return f
    if kind == "strap":
        xl, zl = strap_frame(); o = np.array([STRAP["x"], 0, STRAP["z"]])
        def f(V, N):
            dz = (V - o) @ zl
            return V - 2 * dz[:, None] * zl, N - 2 * (N @ zl)[:, None] * zl
        return f
    if kind == "ring":
        e1, e2, nrm = ring_frame(); o = np.array([RING["x"], RING["y"], RING["z"]])
        def f(V, N):
            dz = (V - o) @ nrm
            return V - 2 * dz[:, None] * nrm, N - 2 * (N @ nrm)[:, None] * nrm
        return f
    return None


def hex_of(nm):
    """The six-sided plan a part follows (for painting its hidden corners from the front face's corners)."""
    named = {"slab_bottom": HB_BS, "arcade": HB_AB, "slab_top": HB_TS, "sill": H_SILL, "cornice": H_CORN,
             "rivets": H_CORN}
    if nm in named:
        return named[nm]
    if nm.startswith(("post", "bolts", "frame", "plate", "pane", "bars", "cring", "star")):
        return H0
    return None


def side_mirror(hx):
    """Hidden points of the six-sided parts: the back-angled faces copy the side face on their own side (mirrored
    front to back), so the purple light he painted down the right side stays on the right and the warm light on the
    left stays on the left; the back face copies the front face turned half round (so it reads the same way round)."""
    def f(V, N):
        if hx is None:
            return V * [-1, 1, -1], N * [-1, 1, -1]
        j = np.argmax(V[:, [0, 2]] @ hx.n.T - hx.d, 1)
        m = np.where((j == 3)[:, None], [-1.0, 1, -1], [1.0, 1, -1])
        return V * m, N * m
    return f


def foot_to_front(i):
    """A foot's hidden side -> the front face of the front foot on the same side (his best-seen feet), at the same
    height and the same place along the face (a short end stretched to the long front)."""
    X, Z, r = FEET[i]; r = np.radians(r)
    X1, Z1, _ = FEET[0] if X < 0 else FEET[1]
    def f(V, N):
        c, s_ = np.cos(r), np.sin(r)
        lx = (V[:, 0] - X) * c - (V[:, 2] - Z) * s_; lz = (V[:, 0] - X) * s_ + (V[:, 2] - Z) * c
        nx = N[:, 0] * c - N[:, 2] * s_; nz = N[:, 0] * s_ + N[:, 2] * c
        side = np.round(np.arctan2(nx, nz) / (np.pi / 2)).astype(int) % 4      # 0 front, 1 right, 2 back, 3 left
        u = np.select([side == 0, side == 1, side == 2], [lx, -lz * 44 / 33, -lx], lz * 44 / 33)
        w = np.select([side == 0, side == 1, side == 2], [lz, lx * 33 / 44, -lz], -lx * 33 / 44)
        q = np.c_[X1 + u, V[:, 1], Z1 + w]
        nq = np.c_[np.zeros(len(V)), N[:, 1], np.hypot(nx, nz)]
        return q, nq
    return f


def hex_to_front(hx):
    """A point on face j -> the point on the front face at the same height, the same depth and the same distance
    from the nearer corner (a corner post stays a corner post)."""
    c = hx.corners(); ln = hx.face_len()
    def f(V, N):
        xz = V[:, [0, 2]]
        j = np.argmax(xz @ hx.n.T - hx.d, 1)
        mid = (c[j] + c[j - 1]) / 2
        u = ((xz - mid) * hx.t[j]).sum(1); w = ((xz - mid) * hx.n[j]).sum(1)
        u2 = np.sign(u) * (ln[0] / 2 - (ln[j] / 2 - np.abs(u)))
        u2 = np.where(j == 0, u, u2)
        mid0 = (c[0] + c[5]) / 2
        q = mid0 + hx.t[0] * u2[:, None] + hx.n[0] * w[:, None]
        Nx = N[:, [0, 2]]
        nq = hx.t[0] * (Nx * hx.t[j]).sum(1)[:, None] + hx.n[0] * (Nx * hx.n[j]).sum(1)[:, None]
        return np.c_[q[:, 0], V[:, 1], q[:, 1]], np.c_[nq[:, 0], N[:, 1], nq[:, 1]]
    return f


PANEL_PARTS = ("pane", "plate", "frame", "bars", "cring", "star")


def front_twin(nm):
    """The front face's part an angled face's panel part copies (pane1 -> pane0), else None."""
    for pre in PANEL_PARTS:
        if nm.startswith(pre) and nm[len(pre):].isdigit() and int(nm[len(pre):]) in PANEL_TURNED:
            return pre + "0"
    return None


def paint_parts(parts, pic, M, log=print):
    H, W = M.shape
    zb, ids, gid = splat_buffer(parts, M.shape)
    log(f"  depth buffer done ({len(gid)} paint groups)")
    xm, xp = rib_warp_table()
    log(f"  dome ribs nudged by {np.round(np.degrees(xp - xm)[1:-1], 1).tolist()} degrees to meet his painted ribs")

    def dome_loc(V):
        phi, rho, A, rt = dome_param(V)
        ph2 = np.interp(phi, xm, xp, left=np.nan, right=np.nan)
        ph2 = np.where(np.isnan(ph2), phi + np.where(phi < xm[0], xp[0] - xm[0], xp[-1] - xm[-1]), ph2)
        c, r, _ = proj(dome_set_phi(V, ph2, rho, A, rt))
        return c, r

    def paint_loc(p, V):
        if group_of(p.name) == "dome" and p.name != "dome_ring":     # (the ring under the dome has no ribs)
            phi, rho, A, rt = dome_param(V)
            seg = 2 * np.pi / DOME_RIBS
            base = np.floor((phi - xm[1]) / (len(xm) - 2) / seg * 0)       # (no wrap needed: front ribs only)
            ph2 = np.interp(phi, xm, xp, left=np.nan, right=np.nan)
            ph2 = np.where(np.isnan(ph2), phi + np.where(phi < xm[0], xp[0] - xm[0], xp[-1] - xm[-1]), ph2)
            V = dome_set_phi(V, ph2, rho, A, rt)
        c, r, _ = proj(V)
        return c, r

    def seen(V, N, g, fmin=FACE_MIN):
        c, r, z = proj(V)
        ci = np.clip(np.round(c).astype(int), 0, W - 1); ri = np.clip(np.round(r).astype(int), 0, H - 1)
        facing = np.einsum("ij,ij->i", L.normalize(N), view_dirs(V)) > fmin
        inside = (c >= 0) & (c < W) & (r >= 0) & (r < H)
        # hidden: behind its own kind of part, or far behind anything (the back of the cage seen through the glass);
        # a bar a little in front of the glass does not hide the glass: its colour layer was carried in under the bar
        zf = zb[ri, ci]
        selfocc = (z < zf - TOL) & ((ids[ri, ci] == gid[g]) | (z < zf - DEEP))
        return facing & inside & ~selfocc

    layers, details, darks = {}, {}, {}
    others_all = ids >= 0
    # his glass is purple (more blue than green), his metal bronze (less blue than green): where the shapes and the
    # picture disagree by a pixel or two, the glass takes no bronze and the metal no strong purple
    bg = pic[..., 2].astype(np.float32) - pic[..., 1]
    Lp = lum(pic)
    # bright bronze (a bar's lit edge a pixel off): never glass. His glass can be warm (the left pane) or nearly black
    bronze = ((pic[..., 0].astype(np.float32) - pic[..., 2]) > 45) & (Lp > 0.3)
    for g, gi in gid.items():
        own = (ids == gi) & M & (~bronze if g == "glass" else (bg < 45))
        other = others_all & (ids != gi)
        own = own & ~nd.binary_dilation(other, iterations=4 if g == "glass" else 2)
        if g == "glass":                # leave out the bars' dark shadows on the glass (much darker than the glass round
            mf_ = own.astype(np.float32)  # them, close to a bar); the chimney's own dark lines stay
            local = nd.gaussian_filter(Lp * mf_, 8) / np.maximum(nd.gaussian_filter(mf_, 8), 1e-3)
            own &= (Lp > 0.72 * local) | ~nd.binary_dilation(other, iterations=10)
            own &= nd.binary_erosion(own, iterations=1)     # and the bright edges of the bars' sides
        cs, rs = [], []
        for p in parts:
            if group_of(p.name) == g:
                c, r, _ = proj(p.V[::7]); cs.append(c); rs.append(r)
        cs = np.concatenate(cs); rs = np.concatenate(rs)
        box = (max(int(rs.min()) - 60, 0), min(int(rs.max()) + 60, H), max(int(cs.min()) - 60, 0), min(int(cs.max()) + 60, W))
        lay = fill_layer(pic, own, box)
        if g == "glass":                # soften what was carried in under the bars, so it does not gather into blots
            soft = np.stack([nd.gaussian_filter(lay[..., ch], 6) for ch in range(3)], -1)
            near = nd.gaussian_filter(own.astype(np.float32), 2.0)[..., None]
            lay = lay * near + soft * (1 - near)
        layers[g] = lay
        Lm = lum(lay)
        d = nd.gaussian_filter(Lm, 1.0) - nd.gaussian_filter(Lm, 5.0)
        sc = np.percentile(np.abs(d[own]), 98) + 1e-6 if own.any() else 1.0
        details[g] = np.clip(d / sc, -1.5, 1.5)
        darks[g] = np.clip((0.2 - nd.gaussian_filter(Lm, 0.7)) / 0.14, 0, 1)
    log("  colour layers done")

    done = {}
    for p in parts:
        g = group_of(p.name)
        N = L.vertex_normals(p.V, p.F); p.N = N
        fr = done.get(front_twin(p.name))
        if fr is not None:              # an angled face's panel: the front panel's paint, point for point
            assert len(fr.V0) == len(p.V) and len(fr.F) == len(p.F)
            p.src = fr.src.copy(); p.src_t = fr.src_t.copy(); p.lay = fr.lay.copy()
            p.vis = np.zeros(len(p.V), bool)
            p.C = fr.C.copy(); p.Craw = fr.Craw.copy(); p.V0 = p.V.copy(); p.smoother = None
            p.V = p.V + N * fr.disp[:, None]
            p.N = L.vertex_normals(p.V, p.F)
            if p.name.startswith("pane"):
                p.emissive = fr.emissive.copy()
            log(f"    {p.name}: the front panel's paint ({fr.name}), turned {PANEL_TURNED[int(p.name[-1])]} degrees")
            continue
        fmin = FACE_MIN if g == "glass" else FACE_KIND.get(p.kind, 0.2)
        P0, N0 = p.V, N
        fmin_v = fmin
        if g in ("base", "sill"):       # the ledges he shows from just above (the moss on them): painted from the picture
            fmin_v = np.where(N0[:, 1] > 0.6, LEDGE_FACING, fmin)
        direct = seen(P0, N0, g, fmin_v)
        if p.kind == "round":           # only the front window straight from the picture; the rest is turned into it
            th = np.arctan2(p.V[:, 0], p.V[:, 2]) - np.radians(YAW)
            direct &= np.abs(th) <= ROUND_WIN / 2
        c, r = paint_loc(p, P0)
        src = np.c_[c, r]
        hid = ~direct
        mfs = [make_mapfn(p.kind)]
        if p.kind == "foot":
            mfs = [foot_to_front(int(p.name[4:]))]
        if p.kind == "rot":
            mfs = [side_mirror(hex_of(p.name))]
            if hex_of(p.name) is not None:
                mfs += [make_mapfn("rot"), hex_to_front(hex_of(p.name))]
        for mf in mfs:
            if not hid.any() or mf is None:
                continue
            q, qn = mf(P0[hid], N0[hid])
            ok = seen(q, qn, g, fmin)
            c2, r2 = paint_loc(p, q)
            idx = np.nonzero(hid)[0]
            src[idx[ok]] = np.c_[c2, r2][ok]
            hid = np.zeros(len(p.V), bool); hid[idx[~ok]] = True
        # tops he could not see (he looked up at the top of the lantern) take paint from a part he painted seen from
        # above or squarely: the cornice's top from the base's top ledge, the collar's and cap's tops from the plain
        # band of the dome just under the collar
        alt = []
        if p.name == "cornice":
            m_ = (N[:, 1] > 0.6) & (p.V[:, 1] > Y_CORN1 - 2)
            q = p.V[m_] * [HB_TS.xs / H_CORN.xs, 0, HB_TS.df / H_CORN.df]
            q[:, 1] = Y_TS1; q[:, 2] = np.abs(q[:, 2])
            c2, r2, _ = proj(q); alt.append((m_, "base", np.c_[c2, r2]))
        if p.name == "dome_ring":       # its top (under the dome's edge, seen only from above): like its front
            m_ = (N[:, 1] > 0.5) & ~direct
            V_ = p.V[m_]; phi = np.arctan2(V_[:, 0], V_[:, 2] / DOME_RATIO)
            q = np.c_[DOME_A0 * np.sin(phi), np.full(len(phi), 0.5 * (Y_DR0 + Y_DR1)), DOME_A0 * DOME_RATIO * np.cos(phi)]
            q, _ = make_mapfn("domefoot")(q, q * [1, 0, 1])
            c2, r2, _ = proj(q); alt.append((m_, "dome", np.c_[c2, r2]))
            hid &= ~m_
        if p.name in ("collar", "cap"):
            m_ = hid & (N[:, 1] > 0.2)
            V_ = p.V[m_]; th = np.arctan2(V_[:, 0], V_[:, 2]); rho = np.hypot(V_[:, 0], V_[:, 2])
            q = dome_point(th, 449.0 + 19.0 * np.clip(rho / 111.0, 0, 1), out=0.0)
            q, _ = make_mapfn("dome")(q, q * [1, 0, 1])
            c2, r2 = dome_loc(q); alt.append((m_, "dome", np.c_[c2, r2]))
            hid &= ~m_
        if hid.any() and direct.any():
            j = cKDTree(p.V[direct]).query(p.V[hid])[1]
            src[hid] = src[direct][j]
        # kept for the bake, which reads his picture again at every texture pixel: where each point was painted from
        p.src_t = src.copy(); p.lay = np.full(len(src), gid[g], np.int16)
        for m_, g2, s2 in alt:
            p.src_t[m_] = s2; p.lay[m_] = gid[g2]
        for m_, g2, s2 in alt:          # far-off picture spots, so the seam blending finds and softens their edge
            src[m_] = s2 + 5000.0
        p.src = src; p.vis = direct
        p.C = L.bilinear(layers[g], src[:, 0], src[:, 1])
        disp = p.relief_amp * L.bilinear(details[g], src[:, 0], src[:, 1])
        if p.sink:
            disp -= p.sink * L.bilinear(darks[g], src[:, 0], src[:, 1])
        for m_, g2, s2 in alt:
            p.C[m_] = L.bilinear(layers[g2], s2[:, 0], s2[:, 1])
            disp[m_] = p.relief_amp * L.bilinear(details[g2], s2[:, 0], s2[:, 1])
            p.vis = p.vis & ~m_
        p.Craw = p.C.copy(); p.V0 = p.V.copy()
        p.smoother = L.seam_smoother(p) if p.kind != "near" else None
        if p.smoother is not None:
            p.C = p.smoother(p.C, 8); disp = p.smoother(disp, 6)
        p.V = p.V + N * disp[:, None]
        p.N = L.vertex_normals(p.V, p.F)
        if p.name.startswith("pane"):
            e = np.clip((lum(p.C[None])[0] - 0.12) / 0.6, 0, 1) ** 1.1
            p.emissive = e
        p.disp = disp; done[p.name] = p
        log(f"    {p.name}: {direct.mean() * 100:.0f}% painted straight from the picture")
    return layers, ids, gid


def dbg_views(parts, path, angles=(0, 60, 120, 180, 240, 300), elev=8.0, px=0.42):
    """Check picture of the paint alone (no lighting, no bake): the coloured sculpt points seen from several sides."""
    S_ = int(1240 * px) + 20; tiles = []
    for ang in angles:
        a = np.radians(ang); e = np.radians(elev)
        img = np.full((S_, S_, 3), 30, np.uint8); zb = np.full((S_, S_), -np.inf)
        for p in parts:
            V = p.V; C = np.clip(p.C, 0, 255)
            x = V[:, 0] * np.cos(a) - V[:, 2] * np.sin(a); z = V[:, 0] * np.sin(a) + V[:, 2] * np.cos(a)
            y = V[:, 1] * np.cos(e) - z * np.sin(e); z = z * np.cos(e) + V[:, 1] * np.sin(e)
            ci = np.round(S_ / 2 + x * px).astype(int); ri = np.round(S_ / 2 - (y - 140) * px).astype(int)
            ok = (ci >= 0) & (ci < S_) & (ri >= 0) & (ri < S_)
            ci, ri, z, C = ci[ok], ri[ok], z[ok], C[ok]
            o = np.argsort(z)
            ci, ri, z, C = ci[o], ri[o], z[o], C[o]
            upd = z > zb[ri, ci]
            zb[ri[upd], ci[upd]] = z[upd]; img[ri[upd], ci[upd]] = C[upd].astype(np.uint8)
        tiles.append(img)
    Image.fromarray(np.concatenate(tiles, 1)).save(path)


def split_sharp(V, F, deg=35.0):
    """Give each face corner its own point where the surface turns more than `deg`, so flat faces stay flat in
    the game model (from the faceted weapons' scripts)."""
    import scipy.sparse as sp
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


SHARP = ("slab_bottom", "arcade", "slab_top", "sill", "cornice", "post", "foot", "hinges")
RELIEF = {"base": 2.2, "posts": 1.4, "sill": 1.6, "cornice": 1.4, "dome": 2.0, "dome_ring": 1.5, "plate": 1.4,
          "frame": 1.0, "rose": 0.6, "glass": 0.25, "collar": 1.2, "cap": 1.4, "strap": 1.0, "ring": 0.9,
          "hinges": 0.8, "bolts": 0.5}
SINK = {"dome": 7.0, "plate": 5.0}


SCULPT_K = 1.95     # every part's sculpt spacing times this (the glass 1.75): about 2.9 million triangles in all


def build_parts(log=print):
    S = part_specs(); parts = []
    for nm, (fn, st, kind, node) in S.items():
        V, F = fn(st * (1.75 if nm.startswith("pane") else SCULPT_K), False)
        def game(fn=fn, nm=nm):
            v, f = fn(1.0, True)
            return split_sharp(v, f) if nm.startswith(SHARP) else (v, f)
        p = L.Part(nm, V, F, fill="map", budget=0, game=game)
        p.kind, p.node = kind, node
        g = group_of(nm); p.relief_amp = RELIEF.get(g, 1.0); p.sink = SINK.get(g, 0.0)
        if nm == "dome_ring":           # a plain band: no pierced holes to sink
            p.relief_amp, p.sink = 1.2, 0.0
        parts.append(p)
    tot = sum(p.ntri for p in parts)
    log(f"  sculpt {tot:,} triangles in {len(parts)} parts")
    return parts


# ------------------------------------------------------------------ the texture: copies share, own layout, sharp bake
TEX = 2048            # colour and glow maps, px (the normal map is written at 1024)
# share of the texture per part, by area (the glass and the roses a little more: what he painted best)
TEXEL = {"glass": 1.3, "rose": 1.3, "frame": 1.1, "plate": 1.1, "hinges": 1.2, "bolts": 1.2, "strap": 1.1, "ring": 1.1}
HID_SHARE = 0.35      # a face his picture does not show and that is no copy (the back feet, the collar's back ...)
UNSEEN_SHARE = 0.03   # a face nobody can see from outside (inside the cage, under the base, the bars' glass side)
SHOWN = 0.35          # a game face counts as shown in his picture where this much of it was painted straight from it
COPY_PX = 3.0         # a hidden face is a copy of a shown one where both were painted from the same spot (to 3 px)


def view_basis(az, el):
    a, e = np.radians(az), np.radians(el)
    d = np.array([np.sin(a) * np.cos(e), np.sin(e), np.cos(a) * np.cos(e)])
    up = np.array([0.0, 1.0, 0.0]) if abs(el) < 89 else np.array([0.0, 0.0, -1.0])
    e1 = L.normalize(np.cross(up, d)); e2 = np.cross(d, e1)
    return d, e1, e2


def seen_from_outside(V, F, res=420, tol=1.5):
    """Which game faces can be seen at all from outside: drawn with depth from 12 sides at 4 heights (one a little
    from below) and from straight above. Faces turned to the floor at the very bottom count as unseen."""
    fn = L.normalize(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]))
    cen = V[F].mean(1)
    s = res / np.ptp(V, 0).max()
    seen = np.zeros(len(F), bool)
    for az, el in [(az, el) for el in (-10, 8, 30, 55) for az in range(0, 360, 30)] + [(0, 90)]:
        d, e1, e2 = view_basis(az, el)
        x = V @ e1 * s; y = V @ e2 * s; z = V @ d
        xm, ym = x.min() - 2, y.min() - 2; x = x - xm; y = y - ym
        Wd = int(x.max()) + 4; Hd = int(y.max()) + 4
        tx, ty, tz = x[F], y[F], z[F]
        x0 = np.floor(tx.min(1)).astype(np.int64); x1 = np.floor(tx.max(1)).astype(np.int64)
        y0 = np.floor(ty.min(1)).astype(np.int64); y1 = np.floor(ty.max(1)).astype(np.int64)
        nx = x1 - x0 + 1; cnt = nx * (y1 - y0 + 1)
        tri = np.repeat(np.arange(len(F)), cnt)
        k = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        px = x0[tri] + k % nx[tri] + 0.5; py = y0[tri] + k // nx[tri] + 0.5
        ax, ay, bx, by, cx, cy = tx[tri, 0], ty[tri, 0], tx[tri, 1], ty[tri, 1], tx[tri, 2], ty[tri, 2]
        den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        den = np.where(np.abs(den) < 1e-9, 1e-9, den)
        w0 = ((by - cy) * (px - cx) + (cx - bx) * (py - cy)) / den
        w1 = ((cy - ay) * (px - cx) + (ax - cx) * (py - cy)) / den
        ins = (w0 >= 0) & (w1 >= 0) & (w0 + w1 <= 1)
        tri, w0, w1 = tri[ins], w0[ins], w1[ins]
        zz = w0 * tz[tri, 0] + w1 * tz[tri, 1] + (1 - w0 - w1) * tz[tri, 2]
        pix = np.floor(py[ins]).astype(np.int64) * Wd + np.floor(px[ins]).astype(np.int64)
        order = np.lexsort((-zz, pix)); ps = pix[order]
        first = order[np.r_[True, ps[1:] != ps[:-1]]]
        front = fn @ d > 0.02
        top = tri[first]; seen[top[front[top]]] = True
        zb = np.full(Hd * Wd, -np.inf); zb[pix[first]] = zz[first]
        cp = np.floor((cen @ e2) * s - ym).astype(np.int64) * Wd + np.floor((cen @ e1) * s - xm).astype(np.int64)
        seen |= front & (cen @ d >= zb[np.clip(cp, 0, Hd * Wd - 1)] - tol)      # small faces: their middle shows
    seen &= ~((fn[:, 1] < -0.9) & (cen[:, 1] < Y_BS0 + 1.0))
    return seen


def shown_share(parts, GV, GF, GL):
    """How much of each game face his picture shows (painted straight from it): 0..1."""
    sh = np.zeros(len(GF))
    bary = np.array([[1 / 3, 1 / 3, 1 / 3], [0.7, 0.15, 0.15], [0.15, 0.7, 0.15], [0.15, 0.15, 0.7]])
    for li, p in enumerate(parts):
        fi = np.nonzero(GL == li)[0]
        if len(fi):
            Q = np.einsum("kj,fjd->fkd", bary, GV[GF[fi]]).reshape(-1, 3)
            sh[fi] = p.vis[cKDTree(p.V0).query(Q)[1]].reshape(-1, 4).mean(1)
    return sh


def find_copies(parts, GV, GF, GL, shown, log=print):
    """Hidden faces painted as a copy of a face his picture shows (half a turn round: the back; mirrored front to back:
    the back-angled faces' posts; whole dome segments round: the dome's back; the front panel turned round and
    narrowed: the four angled faces' panels) use that face's texture instead of their own. A face counts as a copy
    only where both were painted from the same spot of his picture."""
    q = np.round(GV / 0.01).astype(np.int64)
    _, cid = np.unique(q, axis=0, return_inverse=True); cid = cid.ravel()
    cpos = np.zeros((cid.max() + 1, 3)); cpos[cid] = GV
    ctree = cKDTree(cpos)
    grp = np.array([group_of(parts[l].name) for l in GL])
    gtrees = {}
    for g in set(grp.tolist()):
        ps = [p for p in parts if group_of(p.name) == g]
        gtrees[g] = (cKDTree(np.concatenate([p.V0 for p in ps])), np.concatenate([p.src_t for p in ps]),
                     np.concatenate([p.lay for p in ps]))
    def src_at(g, X):
        tr, S_, Ly = gtrees[g]
        d, j = tr.query(X, k=4)
        w = 1 / np.maximum(d, 1e-6); w /= w.sum(1, keepdims=True)
        return np.einsum("ij,ijk->ik", w, S_[j]), Ly[j[:, 0]]
    is_src = shown >= SHOWN
    cand = np.nonzero(~is_src)[0]
    faces_of = {}
    for f in np.nonzero(is_src)[0]:
        for c_ in cid[GF[f]]:
            faces_of.setdefault(int(c_), []).append(int(f))
    fcid = cid[GF]
    def twin_faces(jrow, ym):
        """The shown faces holding the most of these mapped corners (all three, or two: the other half of a square
        cut the other way), nearest the mapped middle first."""
        opts = []
        for f in set(faces_of.get(int(jrow[0]), []) + faces_of.get(int(jrow[1]), []) + faces_of.get(int(jrow[2]), [])):
            k_ = len(set(fcid[f].tolist()) & set(jrow.tolist()))
            if k_ >= 2:
                opts.append((-k_, float(np.linalg.norm(GV[GF[f]].mean(0) - ym)), f))
        return [f for _, _, f in sorted(opts)]
    samp = np.array([[1 / 3, 1 / 3, 1 / 3], [0.6, 0.2, 0.2], [0.2, 0.6, 0.2], [0.2, 0.2, 0.6]])
    def covered_by(Ytri, faces):
        """The shown faces under the mapped face (its middle and three points toward its corners), or None if some
        of it lies on no shown face (there the texture holds nothing of the twin)."""
        out = set()
        for q_ in samp @ Ytri:
            hit_ = None
            for f in faces:
                A_, B_, C_ = GV[GF[f]]
                n_ = np.cross(B_ - A_, C_ - A_); nn = np.linalg.norm(n_)
                if nn < 1e-12 or abs((q_ - A_) @ n_) / nn > 0.5:
                    continue
                v0, v1, v2 = B_ - A_, C_ - A_, q_ - A_
                d00, d01, d11, d20, d21 = v0 @ v0, v0 @ v1, v1 @ v1, v2 @ v0, v2 @ v1
                dn = d00 * d11 - d01 * d01
                bv = (d11 * d20 - d01 * d21) / dn; bw = (d00 * d21 - d01 * d20) / dn
                if min(1 - bv - bw, bv, bw) > -0.02:
                    hit_ = f; break
            if hit_ is None:
                return None
            out.add(hit_)
        return sorted(out)
    bary = np.array([[1 / 3, 1 / 3, 1 / 3], [0.7, 0.15, 0.15], [0.15, 0.7, 0.15], [0.15, 0.15, 0.7]])
    seg = 2 * np.pi / DOME_RIBS
    def dome_shift(k):
        def T(X):
            phi, rho, A, rt = dome_param(X)
            return dome_set_phi(X, phi - k * seg, rho, A, rt)
        return T
    trans = [("turned", lambda X: X * [-1.0, 1.0, -1.0], None), ("mirrored", lambda X: X * [1.0, 1.0, -1.0], None)]
    trans += [(f"dome{k}", dome_shift(k), "dome") for k in range(1, DOME_RIBS)]
    # the angled faces' panels: the front panel turned round and narrowed (only those parts)
    trans += [(f"angled{k}", front_panel_from(k), [li for li, p in enumerate(parts) if front_twin(p.name)
                                                   and p.name.endswith(str(k))]) for k in PANEL_TURNED]
    src = -np.ones(len(GF), np.int64); scid = -np.ones((len(GF), 3), np.int64); err = np.full(len(GF), np.inf)
    kind = np.full(len(GF), "", object); twins = {}
    for nm, T, only in trans:
        if only is None:
            c = cand
        elif isinstance(only, str):
            c = cand[grp[cand] == only]
        else:
            c = cand[np.isin(GL[cand], only)]
        if not len(c):
            continue
        X = GV[GF[c]]; Y = T(X.reshape(-1, 3)).reshape(-1, 3, 3)
        d, j = ctree.query(Y.reshape(-1, 3)); d = d.reshape(-1, 3); j = j.reshape(-1, 3)
        hit = (d < 0.05).all(1)
        tw = [twin_faces(j[i], Y[i].mean(0)) if hit[i] else [] for i in range(len(c))]
        s_ = np.array([t_[0] if t_ else -1 for t_ in tw], np.int64)
        ok = hit & (s_ >= 0)
        ok[ok] &= grp[s_[ok]] == grp[c[ok]]
        e = np.full(len(c), np.inf)
        for g in set(grp[c[ok]].tolist()):
            m = np.nonzero(ok & (grp[c] == g))[0]
            P = np.einsum("kj,fjd->fkd", bary, X[m]).reshape(-1, 3)
            a, la = src_at(g, P); b, lb = src_at(g, T(P))
            de = np.linalg.norm(a - b, axis=1); de[la != lb] = 1e9
            e[m] = de.reshape(-1, 4).max(1)
        better = (e < COPY_PX) & (e < err[c])
        covers = {}
        for i in np.nonzero(better)[0]:             # the copy's whole place must lie on shown (baked) faces
            cov_ = covered_by(Y[i], tw[i])
            if cov_ is None:
                better[i] = False
            else:
                covers[i] = cov_
        cb = c[better]
        src[cb] = s_[better]; scid[cb] = j[better]; err[cb] = e[better]; kind[cb] = nm
        for i in np.nonzero(better)[0]:
            twins[int(c[i])] = (tw[i], covers[i])
    names, counts = np.unique(kind[src >= 0], return_counts=True)
    log(f"  hidden faces sharing a shown face's texture: {int((src >= 0).sum())} of {len(cand)} "
        f"({', '.join(f'{n} {c}' for n, c in zip(names, counts))})")
    return src, scid, cid, twins


def own_layout(GV, GF, own, w_face, cls, size, pad=4):
    """Texture places for the faces that have their own: xatlas cuts them into pieces (never across a change of
    share), then packs the pieces, each scaled by its share (the shares go in through the positions)."""
    import xatlas, scipy.sparse as sp
    fi = np.nonzero(own)[0]; F = GF[fi]
    key = np.c_[F.ravel(), np.repeat(cls[fi], 3)]
    uk, inv = np.unique(key, axis=0, return_inverse=True)
    # each share class moved to its own spot, so xatlas never joins them (kept within 10^5 units: single precision)
    def spot(i, gap):
        i = np.asarray(i, np.int64)
        return np.c_[i % 32, (i // 32) % 32, i // 1024].astype(np.float64) * gap
    V1 = GV[uk[:, 0]] + spot(uk[:, 1], 3000.0)
    F1 = inv.reshape(-1, 3)
    at = xatlas.Atlas(); at.add_mesh(V1.astype(np.float32), F1.astype(np.uint32))
    po = xatlas.PackOptions(); po.resolution = 1024; po.padding = 2
    at.generate(xatlas.ChartOptions(), po)
    vm1, idx1, uv1 = at[0]; vm1 = vm1.astype(np.int64); idx1 = idx1.astype(np.int64)
    nv = len(vm1)
    A = sp.coo_matrix((np.ones(3 * len(idx1)), (idx1.ravel(), idx1[:, [1, 2, 0]].ravel())), shape=(nv, nv))
    nch, vlab = sp.csgraph.connected_components(A, directed=False)
    flab = vlab[idx1[:, 0]]
    cw = np.zeros(nch); np.maximum.at(cw, flab, w_face[fi])
    P = V1[vm1] - spot(uk[vm1, 1], 3000.0)
    cc = np.zeros((nch, 3)); np.add.at(cc, vlab, P); cc /= np.bincount(vlab, minlength=nch)[:, None]
    P = (P - cc[vlab]) * np.sqrt(cw)[vlab, None] + spot(vlab, 2500.0)
    at2 = xatlas.Atlas(); at2.add_mesh(P.astype(np.float32), idx1.astype(np.uint32), uvs=uv1.astype(np.float32))
    co = xatlas.ChartOptions(); co.use_input_mesh_uvs = True
    po = xatlas.PackOptions(); po.resolution = size; po.padding = pad; po.bilinear = True; po.bruteForce = True
    at2.generate(co, po)
    vm2, idx2, uv2 = at2[0]
    return fi, uk[vm1[vm2.astype(np.int64)], 0], idx2.astype(np.int64), uv2.astype(np.float64)


def share_layout(parts, GV, GF, GL, size, log=print):
    """The whole texture layout: shown faces get a full share, hidden ones a small share, copies their twin's place.
    Returns (vmap, idx, uv) like lib17.uv_layout, and which faces have their own place (the ones to bake)."""
    import scipy.sparse as sp
    shown = shown_share(parts, GV, GF, GL)
    seen = seen_from_outside(GV, GF)
    src, scid, cid, twins = find_copies(parts, GV, GF, GL, shown, log=log)
    tx = np.array([TEXEL.get(group_of(parts[l].name), 1.0) for l in GL])
    w_face = tx * np.where(shown >= SHOWN, 1.0, np.where(seen, HID_SHARE, UNSEEN_SHARE))
    cls = (GL.astype(np.int64) * 4 + np.where(shown >= SHOWN, 0, np.where(seen, 1, 2)))
    log(f"  faces: {int((shown >= SHOWN).sum())} shown in his picture, {int(((shown < SHOWN) & seen).sum())} hidden "
        f"but seen from some side, {int((~seen).sum())} never seen from outside")
    for attempt in range(3):
        own = src < 0
        fi, vmap1, idx1, uv1 = own_layout(GV, GF, own, w_face, cls, size)
        pos = -np.ones(len(GF), np.int64); pos[fi] = np.arange(len(fi))
        nv = len(vmap1)
        A = sp.coo_matrix((np.ones(3 * len(idx1)), (idx1.ravel(), idx1[:, [1, 2, 0]].ravel())), shape=(nv, nv))
        _, vlab = sp.csgraph.connected_components(A, directed=False)
        chart = vlab[idx1[:, 0]]
        table = {}
        for f in range(len(fi)):
            for jj in range(3):
                table.setdefault((int(chart[f]), int(cid[GF[fi[f], jj]])), []).append(int(idx1[f, jj]))
        cps = np.nonzero(src >= 0)[0]
        new_v, new_uv, cidx, fail = [], [], np.zeros((len(cps), 3), np.int64), []
        for n_, c in enumerate(cps):
            row = []
            tws, cover = twins[int(c)]
            for tf in tws:                                  # the twin, else a neighbour in the same texture piece
                f = pos[tf]
                if f < 0:
                    continue
                ch = int(chart[f]); uvc = uv1[idx1[f]].mean(0); row = []
                if any(pos[x] < 0 or int(chart[pos[x]]) != ch for x in cover):
                    continue
                for jj in range(3):
                    opts = table.get((ch, int(scid[c, jj])))
                    if not opts:
                        break
                    o = opts[int(np.argmin(np.linalg.norm(uv1[opts] - uvc, axis=1)))] if len(opts) > 1 else opts[0]
                    row.append(uv1[o])
                if len(row) == 3:
                    break
            if len(row) < 3:
                fail.append(c); continue
            for jj in range(3):
                cidx[n_, jj] = nv + len(new_v); new_v.append(GF[c, jj]); new_uv.append(row[jj])
        if fail:
            log(f"  {len(fail)} copied faces found no single texture piece of their twin: they get their own")
            src[np.array(fail)] = -1
            continue
        break
    idx = np.zeros((len(GF), 3), np.int64); idx[fi] = idx1
    vmap = np.r_[vmap1, np.array(new_v, np.int64)]; uv = np.r_[uv1, np.array(new_uv).reshape(-1, 2)]
    idx[cps] = cidx
    # weld the copies' new points (same point, same place in the texture)
    key = np.c_[vmap, np.round(uv * 1e6)]
    _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
    inv = inv.ravel()
    vmap, uv, idx = vmap[first], uv[first], inv[idx]
    U = uv[idx] * size; a = U[:, 1] - U[:, 0]; b = U[:, 2] - U[:, 0]
    A3 = np.linalg.norm(np.cross(GV[GF[:, 1]] - GV[GF[:, 0]], GV[GF[:, 2]] - GV[GF[:, 0]]), axis=1) / 2
    flat = int(((np.abs(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]) < 0.1) & (A3 > 0.5)).sum())
    log(f"  faces left with no texture area: {flat}")
    return (vmap, idx, uv), src < 0, dict(shown=shown, seen=seen, w_face=w_face)


def pull_push(img, m):
    """Fill where m is False with a soft spread of the colours round about (cheap for the JPEG)."""
    a = img.astype(np.float32) * m[..., None]; w = m.astype(np.float32)
    A, Wt = [a], [w]
    while A[-1].shape[0] > 1:
        x, ww = A[-1], Wt[-1]; h, wd = x.shape[0] // 2, x.shape[1] // 2
        A.append(x.reshape(h, 2, wd, 2, -1).sum((1, 3))); Wt.append(ww.reshape(h, 2, wd, 2).sum((1, 3)))
    cur = A[-1] / np.maximum(Wt[-1], 1e-6)[..., None]
    for lvl in range(len(A) - 2, -1, -1):
        up = np.repeat(np.repeat(cur, 2, 0), 2, 1)
        ww = Wt[lvl][..., None]
        cur = np.where(ww > 0, A[lvl] / np.maximum(ww, 1e-6), up)
    out = img.astype(np.float32).copy()
    soft = np.stack([nd.gaussian_filter(cur[..., c], 3) for c in range(cur.shape[2])], -1)
    out[~m] = soft[~m]
    return out


def bake_sharp(parts, GV, GF, GL, layout, own, layer_list, size, log=print):
    """Like lib17.bake, but each texture pixel finds its sculpt triangle and, where the three corners were painted
    from one stretch of his picture, reads his picture there itself (full sharpness, not the sculpt's spacing); the
    seam blending of the sculpt is carried over. Normals and relief come from the sculpt. Only faces with their own
    texture place are baked (copies use their twin's)."""
    vmap, idx, uv = layout
    GN = L.vertex_normals(GV, GF)
    V2 = GV[vmap]; N2 = GN[vmap]; F2 = idx
    W = H = size
    px = uv[:, 0] * W; py = (1 - uv[:, 1]) * H
    idimg = Image.new("I", (W, H), -1); dr = ImageDraw.Draw(idimg)
    for t in np.nonzero(own)[0]:
        a, b, c = F2[t]
        dr.polygon([(px[a], py[a]), (px[b], py[b]), (px[c], py[c])], fill=int(t))
    tid = np.asarray(idimg, np.int64).copy()
    cov = tid >= 0
    gi = nd.distance_transform_edt(~cov, return_distances=True, return_indices=True)
    grow = (gi[0] <= 1.5) & ~cov
    tid[grow] = tid[gi[1][0][grow], gi[1][1][grow]]
    cov = tid >= 0
    rr, cc = np.nonzero(cov); t = tid[rr, cc]; tri = F2[t]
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
    T = L.normalize(Tf[t] - Nn * np.einsum("ij,ij->i", Tf[t], Nn)[:, None])
    B = L.normalize(Bf[t] - Nn * np.einsum("ij,ij->i", Bf[t], Nn)[:, None])
    col = np.zeros((len(t), 3)); nrm = np.zeros((len(t), 3)); emi = np.zeros(len(t))
    lab = GL[t]; n_pic = 0
    for li, p in enumerate(parts):
        s = np.nonzero(lab == li)[0]
        if not len(s):
            continue
        tree = cKDTree(p.V0[p.F].mean(1))
        for ch in np.array_split(s, int(np.ceil(len(s) / 250000))):
            Q = P[ch]
            _, cand = tree.query(Q, k=6)
            A_ = p.V0[p.F[cand, 0]]; B_ = p.V0[p.F[cand, 1]]; C_ = p.V0[p.F[cand, 2]]
            v0 = B_ - A_; v1 = C_ - A_; v2 = Q[:, None] - A_
            d00 = (v0 * v0).sum(-1); d01 = (v0 * v1).sum(-1); d11 = (v1 * v1).sum(-1)
            d20 = (v2 * v0).sum(-1); d21 = (v2 * v1).sum(-1)
            dn = d00 * d11 - d01 ** 2; dn = np.where(np.abs(dn) < 1e-12, 1e-12, dn)
            bv = (d11 * d20 - d01 * d21) / dn; bw = (d00 * d21 - d01 * d20) / dn
            Bc = np.clip(np.stack([1 - bv - bw, bv, bw], -1), 0, None)
            Bc /= np.maximum(Bc.sum(-1, keepdims=True), 1e-9)
            Qc = Bc[..., 0:1] * A_ + Bc[..., 1:2] * B_ + Bc[..., 2:3] * C_
            best = np.linalg.norm(Qc - Q[:, None], axis=-1).argmin(1); ar = np.arange(len(Q))
            vv = p.F[cand[ar, best]]; wts = Bc[ar, best]
            out = np.einsum("ij,ijk->ik", wts, p.C[vv])
            S3 = p.src_t[vv]; L3 = p.lay[vv]; Vv = p.V0[vv]
            edge = np.linalg.norm(Vv - Vv[:, [1, 2, 0]], axis=2).max(1)
            ds = np.linalg.norm(S3 - S3[:, [1, 2, 0]], axis=2).max(1)
            ok = (L3[:, 0] == L3[:, 1]) & (L3[:, 1] == L3[:, 2]) & (ds <= 1.8 * edge + 2.5)
            sr = np.einsum("ij,ijk->ik", wts, S3)
            corr = np.einsum("ij,ijk->ik", wts, p.C[vv] - p.Craw[vv])
            for l in np.unique(L3[ok, 0]):
                m = ok & (L3[:, 0] == l)
                out[m] = L.bilinear(layer_list[l], sr[m, 0], sr[m, 1]) + corr[m]
            col[ch] = out; n_pic += int(ok.sum())
            nrm[ch] = L.normalize(np.einsum("ij,ijk->ik", wts, p.N[vv]))
            if p.name.startswith("pane"):
                emi[ch] = np.clip((lum(np.clip(out, 0, 255)) - 0.12) / 0.6, 0, 1) ** 1.1
    log(f"  bake: {n_pic / len(t) * 100:.0f}% of the texture read straight from his picture")
    tn = np.c_[np.einsum("ij,ij->i", nrm, T), np.einsum("ij,ij->i", nrm, B), np.einsum("ij,ij->i", nrm, Nn)]
    tn[:, 2] = np.maximum(tn[:, 2], 0.05); tn = L.normalize(tn)
    cimg = np.zeros((H, W, 3), np.float32); nimg = np.zeros((H, W, 3), np.float32); eimg = np.zeros((H, W), np.float32)
    cimg[rr, cc] = col; nimg[rr, cc] = tn * 0.5 + 0.5; eimg[rr, cc] = emi
    # 8 px round every piece copied outward (so mip-maps never mix in the fill), the rest a soft fill
    dist, ind = nd.distance_transform_edt(~cov, return_indices=True)
    near = dist <= 8
    cimg = np.where(near[..., None], cimg[ind[0], ind[1]], 0); nimg = np.where(near[..., None], nimg[ind[0], ind[1]], 0)
    eimg = np.where(near, eimg[ind[0], ind[1]], 0)
    cimg = pull_push(cimg, near); nimg = pull_push(nimg, near)
    cimg = np.clip(cimg, 0, 255).astype(np.uint8)
    nimg = np.clip(nimg * 255, 0, 255).astype(np.uint8)
    emap = np.clip(cimg.astype(np.float32) * eimg[..., None], 0, 255).astype(np.uint8) if eimg.max() > 0 else None
    return dict(V=V2, N=N2, F=F2, uv=uv, color=cimg, normal=nimg, emissive=emap, coverage=cov.mean(), cover=cov)


def texel_report(parts, g, GV, GF, GL, own, info, size, log=print):
    """Texture pixels per picture pixel on the faces his picture shows (his picture: D/(D - depth) px per unit)."""
    uv, idx = g["uv"], g["F"]
    U = uv * size; a = U[idx[:, 1]] - U[idx[:, 0]]; b = U[idx[:, 2]] - U[idx[:, 0]]
    ta = np.abs(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]) / 2
    A3 = np.linalg.norm(np.cross(GV[GF[:, 1]] - GV[GF[:, 0]], GV[GF[:, 2]] - GV[GF[:, 0]]), axis=1) / 2
    zc = to_cam(GV[GF].mean(1))[:, 2]
    ppu = D / (D - zc)
    dens = np.sqrt(ta / np.maximum(A3, 1e-9)) / ppu
    out = {}
    for nm, m in (("front face", np.isin(GL, [i for i, p in enumerate(parts) if p.name.endswith("0") and
                                               group_of(p.name) in ("glass", "rose", "frame", "plate")])),
                  ("base", np.isin(GL, [i for i, p in enumerate(parts) if group_of(p.name) == "base"])),
                  ("posts", np.isin(GL, [i for i, p in enumerate(parts) if group_of(p.name) == "posts"])),
                  ("dome", np.isin(GL, [i for i, p in enumerate(parts) if group_of(p.name) == "dome"])),
                  ("cornice", np.isin(GL, [i for i, p in enumerate(parts) if group_of(p.name) == "cornice"])),
                  ("all shown", np.ones(len(GF), bool))):
        mm = m & own & (info["shown"] >= SHOWN) & (A3 > 1)
        if mm.any():
            w = A3[mm]
            out[nm] = round(float((dens[mm] * w).sum() / w.sum()), 2)
    hid = own & (info["shown"] < SHOWN) & info["seen"]
    out["hidden, seen from a side"] = round(float((dens[hid] * A3[hid]).sum() / max(A3[hid].sum(), 1e-9)), 2)
    log(f"  texture px per picture px: {out}")
    return out


def write_glb(path, g, GL, title, groups, normal_px=1024, jpeg_q=(85, 80), extras=None):
    """lib17.write_glb_nodes with 16-bit indices (each node has fewer than 65,536 points), to keep the file small
    with 2048 px colour and glow maps."""
    import pygltflib as G
    V = g["V"].astype(np.float32); N = L.normalize(g["N"]).astype(np.float32)
    UV = np.c_[g["uv"][:, 0], 1 - g["uv"][:, 1]].astype(np.float32)
    F = g["F"]; GL = np.asarray(GL); blobs = []
    def add(b):
        off = sum(len(x) for x in blobs); blobs.append(b + b"\0" * ((-len(b)) % 4)); return off, len(b)
    views, accs, meshes, nodes = [], [], [], []
    def acc_for(arr, tgt, typ, ct, mm=False):
        off, ln = add(arr.tobytes())
        views.append(G.BufferView(buffer=0, byteOffset=off, byteLength=ln, target=tgt))
        a = G.Accessor(bufferView=len(views) - 1, componentType=ct, count=len(arr), type=typ)
        if mm:
            a.min = arr.min(0).tolist(); a.max = arr.max(0).tolist()
        accs.append(a); return len(accs) - 1
    for name, idx in groups.items():
        sel = np.isin(GL, idx)
        f = F[sel]; used = np.unique(f); remap = -np.ones(len(V), np.int64); remap[used] = np.arange(len(used))
        assert len(used) < 65536
        a0 = acc_for(np.ascontiguousarray(V[used]), 34962, "VEC3", 5126, mm=True)
        a1 = acc_for(np.ascontiguousarray(N[used]), 34962, "VEC3", 5126)
        a2 = acc_for(np.ascontiguousarray(UV[used]), 34962, "VEC2", 5126)
        a3 = acc_for(remap[f].astype(np.uint16).ravel(), 34963, "SCALAR", 5123)
        meshes.append(G.Mesh(name=name, primitives=[G.Primitive(attributes=G.Attributes(POSITION=a0, NORMAL=a1, TEXCOORD_0=a2),
                                                               indices=a3, material=0)]))
        nodes.append(G.Node(mesh=len(meshes) - 1, name=name))
    images, textures = [], []
    def add_img(arr, q):
        b = io.BytesIO(); Image.fromarray(arr).save(b, "JPEG", quality=q, subsampling=2)
        off, ln = add(b.getvalue())
        views.append(G.BufferView(buffer=0, byteOffset=off, byteLength=ln))
        images.append(G.Image(bufferView=len(views) - 1, mimeType="image/jpeg"))
        textures.append(G.Texture(source=len(images) - 1, sampler=0)); return len(textures) - 1
    nrm = g["normal"]
    if normal_px and normal_px < nrm.shape[0]:
        nrm = np.asarray(Image.fromarray(nrm).resize((normal_px, normal_px), Image.LANCZOS))
    tc = add_img(g["color"], jpeg_q[0]); tn = add_img(nrm, jpeg_q[1])
    mat = G.Material(name=title, pbrMetallicRoughness=G.PbrMetallicRoughness(
        baseColorTexture=G.TextureInfo(index=tc), metallicFactor=0.0, roughnessFactor=0.72),
        normalTexture=G.NormalMaterialTexture(index=tn, scale=1.0), doubleSided=False)
    if g.get("emissive") is not None:
        te = add_img(g["emissive"], jpeg_q[0])
        mat.emissiveTexture = G.TextureInfo(index=te); mat.emissiveFactor = [1.0, 1.0, 1.0]
    root = G.Node(name=title, children=list(range(1, len(nodes) + 1)), extras=extras or {})
    gl = G.GLTF2(scene=0, scenes=[G.Scene(nodes=[0])], nodes=[root] + nodes, meshes=meshes, materials=[mat],
                 accessors=accs, bufferViews=views, buffers=[G.Buffer(byteLength=sum(len(x) for x in blobs))],
                 images=images, textures=textures,
                 samplers=[G.Sampler(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)],
                 asset=G.Asset(version="2.0", generator="Fantasy Item Modeling Resource props_01"))
    gl.set_binary_blob(b"".join(blobs)); gl.save_binary(path)
    return os.path.getsize(path)


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    img = load(ART_REL); M = make_mask(img, thr=10)
    save_cutout(NAME, img, M)
    Image.fromarray(img).save(os.path.join(SCR, "sheet-picture.png"))      # his picture as it is (black background)
    pic = bleed(img, M, 2)
    parts = build_parts()
    tot = sum(p.ntri for p in parts)
    layers, ids, gid = paint_parts(parts, pic, M)
    if "--debug" in sys.argv:
        o = img.astype(np.float32) * 0.5
        rng = np.random.default_rng(3); cols_ = rng.integers(60, 255, (len(gid), 3))
        for g, gi in gid.items():
            o[ids == gi] += cols_[gi] * 0.5
        Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(f"{SCR}/dbg_groups.png")
        Image.fromarray(np.clip(layers["glass"], 0, 255).astype(np.uint8)).save(f"{SCR}/dbg_glass_layer.png")
        dbg_views(parts, f"{SCR}/dbg_paint_views.png")
        # the painted sculpt drawn back with his picture's camera: where it was painted straight from the picture it
        # must look like the picture
        rp = np.zeros_like(img); zr = np.full(img.shape[:2], -np.inf)
        for p in parts:
            c0, r0, z0 = proj(p.V)
            for dc in (-1, 0, 1):
                for dr in (-1, 0, 1):
                    ci = np.round(c0).astype(int) + dc; ri = np.round(r0).astype(int) + dr
                    ok = (ci >= 0) & (ci < img.shape[1]) & (ri >= 0) & (ri < img.shape[0])
                    ci, ri, z, C = ci[ok], ri[ok], z0[ok] - 0.5 * (abs(dc) + abs(dr)), np.clip(p.C[ok], 0, 255)
                    o = np.argsort(z); ci, ri, z, C = ci[o], ri[o], z[o], C[o]
                    upd = z > zr[ri, ci]; zr[ri[upd], ci[upd]] = z[upd]; rp[ri[upd], ci[upd]] = C[upd]
        Image.fromarray(np.concatenate([img, rp], 1)).save(f"{SCR}/dbg_reproj.png")
        dbg_views(parts, f"{SCR}/dbg_paint_top.png", angles=(0, 90, 180, 270), elev=50.0)
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    layout, own, tinfo = share_layout(parts, GV, GF, GL, TEX)
    layer_list = [None] * len(gid)
    for g_, i_ in gid.items():
        layer_list[i_] = layers[g_]
    g = bake_sharp(parts, GV, GF, GL, layout, own, layer_list, TEX)
    dens = texel_report(parts, g, GV, GF, GL, own, tinfo, TEX)
    print(f"  game {len(GF):,} triangles, texture covered {g['coverage'] * 100:.0f}%")
    Y_top = RING["y"] + RING["R"] + RING["r"]
    scale = HEIGHT_M / (Y_top - Y_FOOT0)
    origin = np.array([0.0, Y_FOOT0, 0.0])
    Mx = np.eye(3) * scale
    g2 = L.transform_game(g, Mx, -(Mx @ origin))
    names = [p.name for p in parts]
    groups = {"body": [i for i, n in enumerate(names) if parts[i].node == "body"],
              "glow": [i for i, n in enumerate(names) if parts[i].node == "glow"]}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    os.makedirs(kit.OUTROOT, exist_ok=True)
    w = lambda P: [round(float(x), 4) for x in kit.to_world(np.asarray(P, float), origin, scale)]
    # the light: middle of the panes' glow, weighted by how bright he painted them
    Pg = np.concatenate([p.V for p in parts if p.node == "glow"]); Eg = np.concatenate([p.emissive for p in parts if p.node == "glow"])
    Cg = np.concatenate([p.C for p in parts if p.node == "glow"])
    yc = float((Pg[:, 1] * Eg ** 2).sum() / (Eg ** 2).sum())
    bright = Eg > np.percentile(Eg, 90)
    gc = np.clip(Cg[bright].mean(0), 0, 255).astype(int)
    e1, e2, nrm = ring_frame()
    hang = np.array([RING["x"], RING["y"], RING["z"]]) + (RING["R"] - RING["r"]) * e2
    top = np.array([RING["x"], RING["y"], RING["z"]]) + (RING["R"] + RING["r"]) * e2
    size_cm = HEIGHT_M * 100
    extra = dict(
        catalog_id=CATALOG_ID, kind="lantern", group_label="Props",
        origin="The middle of the base at floor level (y = 0 at the bottom of the feet); up is +Y; his painted front face "
               "(the one with the hinges) faces +Z.",
        size_note=(f"{size_cm:.0f} cm from the bottom of the feet to the top of the carrying ring (proposal), keeping his "
                   f"proportions: the six-sided body {2 * H0.xs * scale * 100:.1f} cm across its corners and "
                   f"{2 * H0.df * scale * 100:.1f} cm front to back, the base {2 * HB_BS.xs * scale * 100:.1f} cm across, "
                   f"the carrying ring {2 * (RING['R'] + RING['r']) * scale * 100:.1f} cm round."),
        base_point=[0.0, 0.0, 0.0], top_point=w(top), hang_point=w(hang),
        glow_center=w([0.0, yc, 0.0]), glow_radius_m=round(float(H0.xs * scale), 4),
        glow_color="#%02x%02x%02x" % tuple(gc),
        glow_note="the six purple glass panes glow (brightest where he painted the pink-white light low in the front "
                  "pane, which every pane repeats); none of the metal glows",
        sides=6, view_elevation_deg=0.0,
        view_note="his picture is a perspective view from eye level at the compass roses: the base is seen a little "
                  "from above, the cornice and dome a little from below",
        pic_view=dict(tilt=4.0))
    kb = write_glb(path, g2, GL, TITLE, groups, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in groups.items()}
    info = dict(id=NAME, name=TITLE, group="props", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info.update(extra)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    Image.fromarray(g["color"]).save(os.path.join(SCR, "atlas_color.jpg"), quality=90)
    Image.fromarray(g["normal"]).save(os.path.join(SCR, "atlas_normal.jpg"), quality=90)
    if g.get("emissive") is not None:
        Image.fromarray(g["emissive"]).save(os.path.join(SCR, "atlas_glow.jpg"), quality=90)
    per = {p.name: [int(p.ntri), int(p.game_tris)] for p in parts}
    json.dump(dict(info=info, parts=per, texture_px_per_picture_px=dens, texture_used=round(float(g["coverage"]), 3)),
              open(os.path.join(SCR, "build.json"), "w"), indent=1)
    print({k: info[k] for k in ("sculpt_triangles", "triangles", "node_triangles", "kb", "size_m", "seconds")})
    print({k: extra[k] for k in ("top_point", "hang_point", "glow_center", "glow_radius_m", "glow_color")})


if __name__ == "__main__":
    if "--design" in sys.argv:
        design_overlay()
    else:
        main()
