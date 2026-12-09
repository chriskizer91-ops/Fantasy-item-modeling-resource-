"""P5 Plain Jester Rondel: sculpt, paint, bake.

How his picture was read (the picture is turned 120.7 degrees clockwise so the grip stands upright with the point at
the top; all numbers below are pixels of that upright picture, where the dagger is about 1,620 px long):
  viewpoint  a close three-quarter view from the point's side and a little above. The guard disc shows its blade-side
             face as a wide ellipse (seen about 18 degrees off edge-on), the rings on the grip sag a little in the
             middle (about 10 degrees), and the pommel disc's face is squashed to 0.9 (about 25 degrees): the camera
             is close, so the angle grows along the dagger. The dagger is built straight and true; each part is
             painted from where that tilted view really shows it. Seen that way, the blade and its collar are painted
             37 px higher than where they sit on the guard (the collar seems to float above the disc's face); they
             are built sitting on the guard, with the blade as long as painted.
  cut-out    the background is solid black (not see-through); the usual threshold finds the dagger, except along the
             blade's shadowed side, where it took a dark fringe in steps: there the edge is taken where the steel is
             brighter, and smoothed.
  blade      a stiff thrusting spike of grey steel, no cutting edge. It reads as an eight-sided bar, a flattened
             diamond with narrow bevels on its two side corners: a ridge runs down the middle (at 0.55 of the width,
             as painted), the left facet is darker and the right one lighter, and a thin bright strip runs along each
             side corner. Its depth can't be seen; it is made 0.62 as deep as it is wide. It tapers evenly from
             88 px wide to a needle point, and flares at its base into a short thicker neck 105 px wide. The painted
             blade leans 1.5 degrees off the grip's line (the close camera); it is built straight on the grip's line.
  collar     a short steel collar where the neck meets the guard, 123 px across.
  guard      the rondel: a round copper disc 345 px across and 26 px thick (5 mm at the proposed size, thinner than
             the brief's 1 cm: its painted ends are about 26 px tall), flat faces, a fully rounded rim, square to the
             blade. The fine, even hammering is raised from the picture's own light and dark. Its grip-side face is
             hidden and copies the blade-side face.
  ring       a plain steel ring between the disc and the grip, 120 px across. Its top is hidden behind the disc.
  grip       a dark-brown leather strap wound in a spiral, with a scaly embossed surface; each turn's upper edge sits
             on top of the turn above as a raised lip. The edges are where he painted them on the front (seven
             turns, unevenly spaced, steepest near the guard; a last flat band above the collar); the strap carries
             on round the back as a real spiral. The grip swells from 112 px by the ring to 142 px in the middle and
             narrows to 100 px at the collar. Its depth can't be seen: it is oval, 0.75 as deep as wide.
  bcollar    a plain steel collar at the pommel end, 101 px across.
  pommel     a wheel pommel: a thick round steel disc 209 px across and 42 px thick on a short flat neck. It is turned
             so its flat face looks the same way as his picture (the face points +Z), not along the blade: its face
             is painted nearly round while the guard, square to the blade, is a thin ellipse. The face has a raised
             rim and a finely stippled ground, with two theatre masks side by side, laughing and weeping, raised
             0.3 mm with engraved outlines and features (traced by hand from his picture, then raised from his light
             and dark). The back face can't be seen: it carries the same masks, mirrored so they read the right way
             round from behind (a guess).
Nothing hangs and nothing glows.
Size (proposal): 32 cm from the point to the far edge of the pommel disc.
Origin (proposal): the grip point is 0,0,0: on the grip's centre line halfway between the ring and the bottom collar,
the middle of the hand. The point is up (+Y). There is no single cutting edge, so the model is not turned: his
painted side (the pommel's masks, the light facet) faces +Z.
Nodes: "blade" (the steel spike with its neck), "hilt" (collar, guard, ring, grip, bottom collar, pommel).
"""
import os, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.interpolate import PchipInterpolator
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "p5-plain-jester-rondel", "Plain Jester Rondel"
LENGTH_M = 0.32                      # proposal: point to the far edge of the pommel disc
ANG, CEN, PAD = -120.717, (768, 512), 500
SCR = "/home/claude/work/fw04/p5-plain-jester-rondel"
E0 = 18.0                            # tilt of the camera used to decide what the picture sees (degrees)
CE = np.cos(np.radians(E0))

AX = 1263.5                          # the grip's centre line (column)
SHIFT = 37.0                         # the blade and its collar are painted 37 px higher than they sit (see below)
TIP_PIC = 130.0                      # the point, in the picture
TIP = TIP_PIC + SHIFT                # ... and where it is built
NECK_PIC = 944.0                     # the blade's neck meets the collar (picture)
BL_BOT = 1000.0                      # the blade goes on, hidden, into the collar
QB, SB, DB = 0.62, 0.11, 0.42        # blade: depth / width, side-bevel width / half width, side-bevel rise / depth
COLLAR = (NECK_PIC + SHIFT - 2.0, 1012.0)     # the blade collar (built rows)
COLLAR_A, COLLAR_PIC_COL = 61.5, 1273.5
GF, GB = 1012.0, 1038.0              # the guard's blade-side face and grip-side face (built rows)
GMID = (GF + GB) / 2
R_G = 172.5                          # the guard's radius
G_PIC_COL = 1265.5
G_SIN, G_COS = 0.32, 0.947           # the guard is seen 18.7 degrees off edge-on
RING = (GB, 1100.0); RING_A = 60.0   # the steel ring under the guard
GRIP = (1095.0, 1528.0)              # the leather (its ends tuck into the ring and the bottom collar)
BCOL = (1522.0, 1562.0); BCOL_A = 50.5
Q = 0.75                             # depth / width of the grip, the rings and collars (an oval grip)
R_P, T_P = 104.5, 42.0               # the pommel disc: radius and thickness
NECK = 6.0                           # the short neck between the bottom collar and the disc
CYP = BCOL[1] + NECK + R_P           # the disc's centre (built row)
BUTT = CYP + R_P
P_PIC = (1266.0, 1656.0)             # the centre of the pommel's painted face (picture)
P_SQ, P_SIN = 0.904, 0.42            # the pommel's face is squashed to 0.904; the camera sees it 25 degrees off square
# the spiral's painted edges on the grip's front: (row at the centre line, rows per px to the right); virtual edges
# beyond the ends keep the spiral going where it is hidden
WRAP = [(1660, 0.0), (1600, 0.0), (1535, 0.0), (1472, -0.02), (1441, -0.05), (1401, -0.37), (1303, -0.40),
        (1244, -0.42), (1190, -0.50), (1128, -0.30), (1075, 0.0), (1020, 0.0), (960, 0.0)]
WRAP_H = 3.5                         # the strap's lip stands 3.5 px (0.7 mm) proud
# the two masks, traced on his picture (original picture pixels)
HAPPY = [(1285, 131.7), (1298.3, 134.2), (1308.3, 137.5), (1323.3, 135.8), (1331.7, 138.3), (1334.2, 150),
         (1333.3, 161.7), (1330, 175), (1325.8, 186.7), (1321.7, 195), (1310, 203.3), (1300, 205.8), (1293.3, 202.5),
         (1285, 193.3), (1278.3, 175), (1275.8, 161.7), (1278.3, 153.3), (1281.7, 143.3)]
SAD = [(1335, 158.3), (1343.3, 152.5), (1353.3, 151.7), (1363.3, 155.8), (1373.3, 161.7), (1380, 162.5), (1390, 170),
       (1386.7, 178.3), (1380, 190), (1373.3, 203.3), (1365, 213.3), (1353.3, 222.5), (1343.3, 222.5), (1333.3, 216.7),
       (1328.3, 203.3), (1325.8, 190), (1326.7, 175), (1330, 165)]

a_ = np.radians(ANG); CA, SA = np.cos(a_), np.sin(a_); CX, CY = CEN[0] + PAD, CEN[1] + PAD


def o2u(x, y):           # original picture (col, row) -> upright picture (col, row)
    dx, dy = np.asarray(x, float) + PAD - CX, np.asarray(y, float) + PAD - CY
    return CX + dx * CA + dy * SA, CY - dx * SA + dy * CA


def mask_fn(img):
    """The cut-out. The background is solid black, so the usual threshold (10) finds the dagger; but along the
    blade's shadowed side it also takes a dark fringe in steps, so there the blade's edge is taken where the steel
    is brighter (40) and smoothed (the needle point is kept)."""
    m = make_mask(img, thr=10)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    _, ur = o2u(xx, yy)
    zone = ur < NECK_PIC - 4
    bright = m & (img.max(-1) > 40)
    sm = nd.gaussian_filter(bright.astype(np.float32), 1.2) > 0.5
    return np.where(zone, (sm | bright) & m, m)


def to_q(col, row):
    """A picture point (col, row) -> the point the painting camera projects onto it (for lib17.paint)."""
    return np.c_[col, -np.asarray(row, float) / CE, np.zeros(len(col))]


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def orient_out(V, F, axis_pt, axis_dir):
    cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    a = np.asarray(axis_dir, float); rel = cen - axis_pt
    radial = rel - (rel @ a)[:, None] * a
    if (np.einsum("ij,ij->i", fn, radial) < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return F


# ---------------------------------------------------------------- the blade's cross-section
def corners():
    """The eight corners of the blade's section, for a half width of 1 (x across, z toward the viewer)."""
    d = QB
    return np.array([[-1, 0], [-1 + SB, DB * d], [0, d], [1 - SB, DB * d], [1, 0], [1 - SB, -DB * d], [0, -d],
                     [-1 + SB, -DB * d]], float)


def section(n):
    """n points round the section (half width 1), each corner exactly on a point."""
    C = corners(); C2 = np.r_[C, C[:1]]
    ln = np.hypot(*np.diff(C2, axis=0).T)
    k = np.maximum(2, np.round(n * ln / ln.sum()).astype(int))
    pts = [C2[i] + (C2[i + 1] - C2[i]) * t[:, None] for i, kk in enumerate(k) for t in [np.arange(kk) / kk]]
    return np.concatenate(pts)


def blade_sculpt(Wfn, rows, n_sec):
    S = section(n_sec); ns = len(S)
    W = Wfn(rows)
    V = np.zeros((len(rows) * ns, 3))
    V[:, 0] = (AX + W[:, None] * S[None, :, 0]).ravel()
    V[:, 1] = np.repeat(-rows, ns)
    V[:, 2] = (W[:, None] * S[None, :, 1]).ravel()
    ids = np.arange(len(rows) * ns).reshape(len(rows), ns)
    a = ids[:-1]; b = np.roll(ids[:-1], -1, 1); c = ids[1:]; d = np.roll(ids[1:], -1, 1)
    F = np.r_[np.c_[a.ravel(), b.ravel(), c.ravel()], np.c_[b.ravel(), d.ravel(), c.ravel()]]
    tip = len(V); bot = tip + 1
    V = np.r_[V, [[AX, -TIP, 0.0], [AX, -rows[-1], 0.0]]]
    F = np.r_[F, np.c_[np.full(ns, tip), np.roll(ids[0], -1), ids[0]], np.c_[np.full(ns, bot), ids[-1], np.roll(ids[-1], -1)]]
    return V, orient_out(V, F, np.array([AX, 0, 0.0]), [0, 1, 0])


def blade_game(Wfn, rows):
    """The game blade: eight flat facets, each with its own points, so the facets keep crisp edges."""
    C = corners(); W = Wfn(rows)
    Vs, Fs = [], []; off = 0
    for i in range(8):
        p0, p1 = C[i], C[(i + 1) % 8]
        A = np.c_[AX + W * p0[0], -rows, W * p0[1]]; B = np.c_[AX + W * p1[0], -rows, W * p1[1]]
        A = np.r_[[[AX, -TIP, 0.0]], A]; B = np.r_[[[AX, -TIP, 0.0]], B]
        n = len(A)
        Vs.append(np.r_[A, B])
        ia = off + np.arange(n); ib = off + n + np.arange(n)
        Fs.append(np.r_[np.c_[ia[:-1], ib[:-1], ia[1:]], np.c_[ib[:-1], ib[1:], ia[1:]]])
        off += 2 * n
    V = np.concatenate(Vs); F = np.concatenate(Fs)
    ar = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1)
    F = F[ar > 1e-6]
    return V, orient_out(V, F, np.array([AX, 0, 0.0]), [0, 1, 0])


# ---------------------------------------------------------------- turned parts
def ring_profile(r0, r1, rad, ct, cb, side_step, face_step):
    """(radius, row) of a short turned ring with flat ends; the flat ends are built of many rings (a single fan of
    long triangles bakes as streaks)."""
    pts = [(0.0, r0)]
    Rt, Rb = float(rad(r0)), float(rad(r1))
    pts += [(q, r0) for q in np.arange(face_step, Rt - ct, face_step)]
    for a in np.linspace(0, np.pi / 2, max(2, int(np.pi / 2 * ct / side_step))):
        pts.append((Rt - ct + ct * np.sin(a), r0 + ct - ct * np.cos(a)))
    pts += [(float(rad(row)), row) for row in np.arange(r0 + ct + side_step, r1 - cb - 1e-6, side_step)]
    for a in np.linspace(0, np.pi / 2, max(2, int(np.pi / 2 * cb / side_step))):
        pts.append((Rb - cb + cb * np.cos(a), r1 - cb + cb * np.sin(a)))
    pts += [(q, r1) for q in np.arange(Rb - cb - face_step, face_step * 0.5, -face_step)]
    pts.append((0.0, r1))
    P = np.array(pts, float)
    return P[:, 0], P[:, 1]


def ring_part(name, r0, r1, rad, ct, cb, region, budget, relief, q=Q, n_theta=320, game_theta=24, side_step=0.6,
              face_step=1.6, bq=None):
    """A short oval turned ring round the grip's line (a collar, the ring, the pommel's neck)."""
    def make(ss, fs, nt):
        rt, yt = ring_profile(r0, r1, rad, ct, cb, ss, fs)
        V, F = L.lathe(rt, -yt, None, np.zeros(3), axis=(0, 1, 0), ref=(0, 0, 1), n_theta=nt)
        V[:, 2] *= q if bq is None else bq / max(float(rad(r0)), float(rad(r1)))
        V[:, 0] += AX
        return V, F
    V, F = make(side_step / L._lin(), face_step / L._lin(), n_theta)
    nprof = max(6, budget // (2 * game_theta))
    gs = (r1 - r0) / max(3, nprof // 2)
    gf = float(rad(r0)) / max(2, nprof // 4)
    return L.Part(name, V, F, fill="map", region=region, budget=budget, relief=relief, game=lambda: make(gs, gf, game_theta))


def ring_map(pcol, row_fn, A_fn, B_fn, sagk, inset):
    """Where a point of a turned part is painted: across from its own column (a little inside the outline, away
    from his rim light), down from its own row by the painted sag of the rings (more at the front), the back the
    same as the front."""
    def f(V):
        X = V[:, 0] - AX; y = -V[:, 1]; Z = V[:, 2]
        A = np.maximum(A_fn(y), 1.0); B = np.maximum(B_fn(y), 1.0)
        zf = np.clip(np.abs(Z) / B, 0, 1)
        col = pcol + X * np.clip((A - inset) / A, 0.5, 1.0)
        row = row_fn(y) + sagk * A * zf
        return to_q(col, row)
    return f


# ---------------------------------------------------------------- the spiral wrap
class Wrap:
    """The strap's edge is one spiral: on the front each edge passes where he painted it; round the back it rises
    smoothly to the next edge up. For any point it gives the fraction of the way from the edge above it down to the
    edge below (0 just under an edge), and where that is painted in his picture."""
    def __init__(self, grip_a):
        c = np.array([w[0] for w in WRAP], float); s = np.array([w[1] for w in WRAP], float)
        self.c, self.s = c, s
        self.geo = c - 6.0                       # the edge's real height at the front (the sag taken off)
        th = 2 * np.pi * np.arange(len(c))
        self.f = PchipInterpolator(th, self.geo)
        tt = np.linspace(0, th[-1], 40000); rr = self.f(tt)
        self.inv = lambda row: np.interp(-np.asarray(row, float), -rr, tt)
        self.thmax = th[-1]

    def where(self, X, y, phi):
        phu = np.mod(phi + np.pi / 2, 2 * np.pi) - np.pi / 2           # -pi/2 .. 3pi/2
        ts = self.inv(y)
        ma = np.floor((ts - phu) / (2 * np.pi)) + 1
        ta = np.clip(phu + 2 * np.pi * ma, 0, self.thmax); tb = np.clip(ta - 2 * np.pi, 0, self.thmax)
        ra, rb = self.f(ta), self.f(tb)
        s = np.clip((y - ra) / np.maximum(rb - ra, 1e-3), 0, 1)
        ja = (ma + (phu > np.pi)).astype(int); jb = ja - 1
        n = len(self.c)
        ja = np.clip(ja, 0, n - 1); jb = np.clip(jb, 0, n - 1)
        pa = self.c[ja] + self.s[ja] * X; pb = self.c[jb] + self.s[jb] * X
        return s, pa + s * (pb - pa), np.maximum(rb - ra, 1.0)


def main():
    t0 = time.time()
    P = kit.Pic("p5-plain-jester-rondel.png", angle=ANG, center=CEN, pad=PAD, name=NAME, mask_fn=mask_fn)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    print(f"  picture turned upright: top row {P.top}, bottom row {P.bottom}")
    # the picture's light and dark, faded out over the last 3 px inside the outline (the outline itself is not relief)
    det = P.det * np.clip(nd.distance_transform_edt(M) / 3.0, 0, 1)
    copper = M & (h > 8) & (h < 32) & (s > 0.45)
    steel = M & (s < 0.32)
    lin = L._lin()
    parts = []

    # ================= BLADE =================
    br = np.arange(int(TIP_PIC), int(NECK_PIC) + 1)
    # the blade's edges: brighter than the cut-out's threshold, so the dark fringe along its right side is left out
    bright = M & (P.R.max(-1) > 40)
    ext = [np.nonzero(bright[r, 1180:1360])[0] + 1180 for r in br]
    has = np.array([len(e) > 0 for e in ext])
    lp = np.interp(br, br[has], [e.min() for e in ext if len(e)]); rp = np.interp(br, br[has], [e.max() for e in ext if len(e)])
    lp = nd.uniform_filter1d(lp, 9); rp = nd.uniform_filter1d(rp, 9)
    hw = (rp - lp) / 2
    hw[0] = 0.0
    # the ridge: where the dark left facet meets the light right facet
    lum = nd.gaussian_filter(P.R.astype(float) @ np.array([0.3, 0.55, 0.15]), [3, 0.8])
    fr = []
    for i, r in enumerate(br):
        a, b = int(lp[i] + 0.3 * (rp[i] - lp[i])), int(lp[i] + 0.8 * (rp[i] - lp[i]))
        if b - a < 3:
            fr.append(np.nan); continue
        g = np.diff(lum[r, a:b + 1]); fr.append((a + 0.5 + np.argmax(g) - lp[i]) / max(rp[i] - lp[i], 1))
    fr = np.array(fr); ok = np.isfinite(fr) & (br > 220)
    fit = np.polyfit(br[ok], fr[ok], 1)
    ridge_f = lambda r: np.clip(np.polyval(fit, r), 0.45, 0.65)
    print(f"  blade: ridge at {ridge_f(300.0):.2f} (near the point) to {ridge_f(900.0):.2f} (by the neck) of the width")
    W_pic = lambda r: np.interp(r, br, hw)
    Wb = lambda row: np.minimum(W_pic(np.asarray(row, float) - SHIFT), 52.5)
    l_pic = lambda r: np.interp(r, br, lp); r_pic = lambda r: np.interp(r, br, rp)

    def blade_map(V):
        y = -V[:, 1]; rpx = np.clip(y - SHIFT, TIP_PIC, NECK_PIC - 3)
        W = np.maximum(Wb(y), 1e-3); u = np.clip((V[:, 0] - AX) / W, -1, 1)
        wd = r_pic(rpx) - l_pic(rpx)
        lc, rc = l_pic(rpx) + np.minimum(2.5, 0.2 * wd), r_pic(rpx) - np.minimum(3.0, 0.2 * wd)
        rg = l_pic(rpx) + ridge_f(rpx) * (r_pic(rpx) - l_pic(rpx))
        col = np.where(u <= 0, lc + (u + 1) * (rg - lc), rg + u * (rc - rg))
        return to_q(col, rpx)
    b_rows = np.r_[np.linspace(TIP, TIP + 4, 6)[1:], np.arange(TIP + 4.6, BL_BOT, 0.62 / lin), BL_BOT]
    Vb, Fb = blade_sculpt(Wb, b_rows, int(180 * lin))
    blade_reg = M & (rows >= TIP_PIC - 2) & (rows <= NECK_PIC) & (cols > 1200) & (cols < 1345)
    g_rows = np.r_[np.linspace(TIP + 2, 860 + SHIFT, 34), np.linspace(870 + SHIFT, BL_BOT, 8)]
    bpart = L.Part("blade", Vb, Fb, fill="through", region=blade_reg, budget=800, relief=[(det, 0.28)],
                   game=lambda: blade_game(Wb, g_rows))
    bpart.squeeze = blade_map
    parts.append(bpart)
    print(f"  blade: {2 * Wb(np.array([500.0 + SHIFT]))[0]:.0f} px wide halfway, {2 * Wb(np.array([NECK_PIC + SHIFT]))[0]:.0f} px at the neck")

    # ================= COLLAR on the guard (blade side) =================
    c_reg = steel & (rows >= NECK_PIC) & (rows <= 990) & (np.abs(cols - COLLAR_PIC_COL) < COLLAR_A + 3)
    c_row = lambda y: np.interp(y, [COLLAR[0], COLLAR[1]], [950.0, 972.0])      # its sides, as painted
    cA = lambda y: np.full_like(np.asarray(y, float), COLLAR_A)
    cpart = ring_part("collar", COLLAR[0], COLLAR[1], cA, 3.0, 1.0, c_reg, 300, [(det, 0.3)], n_theta=int(320 * lin))
    cpart.squeeze = cpart.mapfn = ring_map(COLLAR_PIC_COL, c_row, cA, lambda y: Q * cA(y), 0.10, 2.0)
    parts.append(cpart)

    # ================= GUARD: the rondel disc =================
    RR = (GB - GF) / 2
    def guard_mesh(fs, nth):
        pr = [(0.0, GF)] + [(q, GF) for q in np.arange(fs, R_G - RR, fs)]
        for a in np.linspace(-np.pi / 2, np.pi / 2, max(6, int(np.pi * RR / (fs * 0.6)))):
            pr.append((R_G - RR + RR * np.cos(a), GMID + RR * np.sin(a)))
        pr += [(q, GB) for q in np.arange(R_G - RR - fs, fs * 0.5, -fs)] + [(0.0, GB)]
        pr = np.array(pr)
        V, F = L.lathe(pr[:, 0], -pr[:, 1], None, np.zeros(3), axis=(0, 1, 0), ref=(0, 0, 1), n_theta=nth)
        V[:, 0] += AX
        return V, F
    Vg, Fg = guard_mesh(0.9 / lin, int(680 * lin))
    g_reg = copper & (rows > 950) & (rows < 1090)
    g_reg &= ~((np.abs(cols - COLLAR_PIC_COL) < COLLAR_A + 2) & (rows < 990))
    g_reg &= ~((np.abs(cols - AX) < RING_A + 2) & (rows > 1072))
    g_in = nd.binary_erosion(g_reg, iterations=3)
    def guard_map(V):
        X = V[:, 0] - AX; Z = V[:, 2]; y = -V[:, 1]
        y2 = np.minimum(y, 2 * GMID - y)                  # the hidden grip-side half copies the blade-side half
        k = 0.985
        col = np.zeros(len(V)); row = np.zeros(len(V)); todo = np.ones(len(V), bool)
        for ang in [0, 12, -12, 24, -24, 36, -36, 50, -50, 65, -65, 80, -80, 100, -100, 125, -125, 150, -150, 180]:
            ca, sa = np.cos(np.radians(ang)), np.sin(np.radians(ang))
            Xr, Zr = k * (ca * X - sa * Z), k * (sa * X + ca * Z)
            c_ = G_PIC_COL + Xr; r_ = GMID + (y2 - GMID) * G_COS + Zr * G_SIN
            ci = np.clip(np.round(c_).astype(int), 0, M.shape[1] - 1); ri = np.clip(np.round(r_).astype(int), 0, M.shape[0] - 1)
            okk = todo & g_in[ri, ci]
            col[okk] = c_[okk]; row[okk] = r_[okk]; todo &= ~okk
            if ang == 0:
                col[todo] = c_[todo]; row[todo] = r_[todo]
        return to_q(col, row)
    gpart = L.Part("guard", Vg, Fg, fill="map", region=g_reg, budget=1500, relief=[(det, 0.8)],
                   game=lambda: guard_mesh(R_G / 6.0, 40))
    gpart.squeeze = gpart.mapfn = guard_map
    parts.append(gpart)

    # ================= RING under the guard =================
    r_reg = steel & (rows >= 1068) & (rows <= 1108) & (np.abs(cols - AX) < RING_A + 2)
    r_row = lambda y: np.interp(y, [RING[0], RING[1]], [1066.0, 1088.0])        # its sides; the top is hidden
    rA = lambda y: np.full_like(np.asarray(y, float), RING_A)
    rpart = ring_part("ring", RING[0] - 2.0, RING[1], rA, 1.5, 2.5, r_reg, 300, [(det, 0.3)], n_theta=int(320 * lin))
    rpart.squeeze = rpart.mapfn = ring_map(AX, r_row, rA, lambda y: Q * rA(y), 0.15, 2.0)
    parts.append(rpart)

    # ================= GRIP: the spiral leather wrap =================
    grw = np.arange(1085, 1540)
    ga = []
    for r in grw:
        xs = np.nonzero(M[r, 1150:1380])[0] + 1150
        ga.append((xs.max() - xs.min()) / 2)
    ga = nd.uniform_filter1d(np.array(ga, float), 31)
    base_a = lambda row: np.interp(row, grw, ga) - WRAP_H * 0.5
    def grip_a(row):          # ends tucked into the ring and the bottom collar
        row = np.asarray(row, float)
        a = base_a(row)
        a = np.minimum(a, np.interp(row, [GRIP[0], RING[1] + 2, GRIP[1] - 8, GRIP[1]], [RING_A - 4, 1e3, 1e3, BCOL_A - 4]))
        return a
    wrap = Wrap(grip_a)
    def grip_radius(S, T):
        row = -S; A = grip_a(row); B = Q * A
        phi = np.arctan2(np.sin(T) / A, np.cos(T) / B)
        sfr, _, pitch = wrap.where(A * np.sin(phi), row, phi)
        bump = WRAP_H * (1 - sfr) ** 1.2 * (1 - np.exp(-sfr * pitch / 1.4))
        A2, B2 = A + bump, B + bump
        return 1.0 / np.sqrt((np.sin(T) / A2) ** 2 + (np.cos(T) / B2) ** 2)
    def grip_mesh(rws, nt):
        V, F = L.revolve(-rws, grip_radius, np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=nt)
        V[:, 0] += AX
        return V, F
    Vgr, Fgr = grip_mesh(np.arange(GRIP[0], GRIP[1] + 0.01, 0.6), 520)
    leather = M & ((h < 30) | (h > 320)) & (s > 0.2) & (v < 0.75)
    grip_reg = leather & (rows >= 1098) & (rows <= 1520) & (np.abs(cols - AX) < 80)
    def grip_map(V):
        X = V[:, 0] - AX; y = -V[:, 1]; Z = V[:, 2]
        A = np.maximum(grip_a(y), 1.0); B = Q * A
        phi = np.arctan2(X / A, Z / B)
        _, prow, _ = wrap.where(np.clip(X, -A, A), y, phi)
        col = AX + X * np.clip((A - 2.5) / A, 0.5, 1)
        return to_q(col, np.clip(prow, 1099.0, 1518.0))
    grpart = L.Part("grip", Vgr, Fgr, fill="map", region=grip_reg, budget=3100, relief=[(det, 0.9)],
                    game=lambda: grip_mesh(np.linspace(GRIP[0], GRIP[1], 56), 28))
    grpart.squeeze = grpart.mapfn = grip_map
    parts.append(grpart)
    print(f"  grip: {2 * float(base_a(np.array([1110.0]))[0] + WRAP_H):.0f} px wide by the ring, "
          f"{2 * float(base_a(np.array([1290.0]))[0] + WRAP_H):.0f} px in the middle, {2 * float(base_a(np.array([1515.0]))[0] + WRAP_H):.0f} px by the collar")

    # ================= BOTTOM COLLAR and the pommel's neck =================
    bc_reg = steel & (rows >= 1518) & (rows <= 1566) & (np.abs(cols - AX) < BCOL_A + 3)
    bA = lambda y: np.full_like(np.asarray(y, float), BCOL_A)
    bcpart = ring_part("bcollar", BCOL[0], BCOL[1], bA, 2.0, 2.5, bc_reg, 300, [(det, 0.3)], n_theta=int(320 * lin))
    bcpart.squeeze = bcpart.mapfn = ring_map(AX - 2.0, lambda y: np.interp(y, [BCOL[0], BCOL[1]], [1528.0, 1557.0]), bA,
                                             lambda y: Q * bA(y), 0.13, 2.0)
    parts.append(bcpart)
    nk0, nk1 = BCOL[1] - 4.0, CYP - R_P + 10.0
    nA = lambda y: np.interp(y, [nk0, nk1], [BCOL_A - 8.0, 36.0])
    nk_reg = steel & (rows >= 1555) & (rows <= 1585) & (np.abs(cols - AX) < 60)
    npart = ring_part("neck", nk0, nk1, nA, 0.0, 0.0, nk_reg, 200, [(det, 0.3)], n_theta=int(256 * lin),
                      bq=T_P / 2 - 2.0)
    npart.squeeze = npart.mapfn = ring_map(AX, lambda y: np.interp(y, [nk0, nk1], [1560.0, 1572.0]), nA,
                                           lambda y: np.full_like(np.asarray(y, float), T_P / 2 - 2), 0.0, 2.0)
    parts.append(npart)

    # ================= POMMEL: the wheel with the masks =================
    RIM0, RIM1, RIM2, RIMH = 92.5, 95.5, 99.0, 1.8
    def pommel_mesh(fs, nth, rs=None):
        pr = []
        rs = rs or fs * 0.5
        rr_ = np.r_[np.arange(0, RIM0, fs), np.linspace(RIM0, RIM2, max(4, int((RIM2 - RIM0) / rs)))]
        for q in rr_:
            zz = T_P / 2 + RIMH * smoothstep((q - RIM0) / (RIM1 - RIM0)) if q >= RIM0 else T_P / 2
            pr.append((q, zz))
        rnd = R_P - RIM2       # the outer edge's rounding
        for a in np.linspace(0, np.pi / 2, max(4, int(np.pi / 2 * rnd / rs)))[1:]:
            pr.append((RIM2 + rnd * np.sin(a), T_P / 2 + RIMH - (RIMH + rnd) * (1 - np.cos(a))))
        zt = pr[-1][1]
        for zz in np.r_[np.arange(zt - min(fs, zt / 2), 0.0, -min(fs, zt / 2)), 0.0]:
            pr.append((R_P, zz))
        front = np.array(pr)
        back = front[::-1].copy(); back[:, 1] = -back[:, 1]
        allp = np.r_[front, back[1:]]
        V, F = L.lathe(allp[:, 0], allp[:, 1], None, np.zeros(3), axis=(0, 0, 1), ref=(1, 0, 0), n_theta=nth)
        V[:, 0] += AX; V[:, 1] -= CYP
        return V, F
    Vp, Fp = pommel_mesh(0.55 / lin, int(780 * lin))
    p_reg = steel & (rows >= 1548) & (np.hypot(cols - P_PIC[0], (rows - P_PIC[1]) / P_SQ) < R_P + 12)
    p_reg &= ~((rows < 1566) & (np.abs(cols - AX) < BCOL_A + 3))
    def pommel_map(V):
        X = V[:, 0] - AX; dy = -V[:, 1] - CYP; Z = V[:, 2]
        back = Z < 0
        X = np.where(back, -X, X); Z = np.abs(Z)       # the back face: the front's masks, mirrored
        band = np.hypot(X, dy) > RIM2 - 0.5
        dy = np.where(band, -np.abs(dy), dy)            # the rim's lower half is hidden: it copies the upper half
        k = 0.975
        col = P_PIC[0] + k * X
        row = P_PIC[1] + k * dy * P_SQ + (np.minimum(Z, T_P / 2) - T_P / 2) * P_SIN
        return to_q(col, row)
    # the masks, raised as a low plateau with rounded edges, in the upright picture
    mk = Image.new("L", (M.shape[1], M.shape[0]), 0); dr = ImageDraw.Draw(mk)
    for poly in (HAPPY, SAD):
        u, w = o2u(*np.array(poly).T)
        dr.polygon(list(zip(u, w)), fill=255)
    masks = nd.gaussian_filter((np.asarray(mk) > 0).astype(np.float32), 1.3)
    ppart = L.Part("pommel", Vp, Fp, fill="map", region=p_reg, budget=1900, relief=[(det, 1.0), (masks, 1.6)],
                   game=lambda: pommel_mesh(23.0, 36, 3.0))
    ppart.squeeze = ppart.mapfn = pommel_map
    parts.append(ppart)

    for p in parts:
        print(f"  {p.name}: {p.ntri:,} sculpt triangles")

    # ================= save =================
    scale = LENGTH_M / (BUTT - TIP)
    GRIP_ROW = (RING[1] + BCOL[0]) / 2
    origin = np.array([AX, -GRIP_ROW, 0.0])
    w = lambda p_: [round(float(x), 4) for x in kit.to_world(p_, origin, scale)]
    base_b = np.array([AX, -COLLAR[0], 0.0]); tip_b = np.array([AX, -TIP, 0.0])
    cm = lambda px: round(px * scale * 100, 1)
    gw = 2 * float(base_a(np.array([1290.0]))[0] + WRAP_H)
    extra = dict(pic_view=dict(roll=round(ANG, 3), tilt=E0),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float((COLLAR[0] - TIP) * scale), 4),
                 blade_half_width_base_m=round(float(Wb(np.array([COLLAR[0]]))[0] * scale), 4),
                 blade_thickness_base_m=round(float(2 * QB * Wb(np.array([COLLAR[0]]))[0] * scale), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=round(float((BCOL[0] - RING[1]) * scale), 4),
                 grip_width_m=round(gw * scale, 4), grip_depth_m=round(Q * gw * scale, 4),
                 length_for_grip_3_2cm_m=round(LENGTH_M * 0.032 / (gw * scale), 3),
                 catalog_id="P5", owner="anyone", kind="rondel dagger", group_label="Knives",
                 origin=("The grip point: on the grip's centre line halfway between the steel ring under the guard and "
                         "the bottom collar, the middle of the hand. The point is up (+Y). There is no single cutting "
                         "edge; his painted side (the pommel's masks) faces +Z."),
                 size_note=(f"32 cm from the point to the far edge of the pommel (proposal). Blade {cm(COLLAR[0] - TIP)} cm "
                            f"long, {cm(2 * float(Wb(np.array([880.0 + SHIFT]))[0]))} cm wide below the neck, {cm(2 * QB * float(Wb(np.array([880.0 + SHIFT]))[0]))} cm thick; guard disc {cm(2 * R_G)} cm across, "
                            f"{cm(GB - GF)} cm thick; grip {cm(BCOL[0] - RING[1])} cm long, {cm(gw)} x {cm(Q * gw)} cm (oval); "
                            f"pommel {cm(2 * R_P)} cm across, {cm(T_P)} cm thick."))
    weights = {"blade": 1.0, "collar": 1.5, "guard": 0.9, "ring": 1.5, "grip": 1.5, "bcollar": 1.5, "neck": 1.2,
               "pommel": 6.0}
    finish(parts, M.shape, P.pic, scale, origin, {"blade": ["blade"], "hilt": None}, weights, extra, t0)


def finish(parts, shape, pic, scale, origin, groups, weights, extra, t0):
    """kit.finish_nodes with the batch 2 changes: colours are taken before the relief is raised and the bake looks
    the sculpt up at its un-raised place (so the lips of the wrap and the raised masks keep their colour); the
    texture is shared out by weight (the pommel's masks get the most)."""
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    cam = kit.tilted_cam(0.0, 0.0, E0)
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)
    L.colours(parts, pic)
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
    g = L.bake(parts, GV, GF, GL, 1024, layout=layout)
    print(f"  texture coverage {g['coverage'] * 100:.0f}%")
    Mx = np.eye(3) * scale
    g2 = L.transform_game(g, Mx, -(Mx @ np.asarray(origin, float)))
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
    os.makedirs(SCR, exist_ok=True)
    json.dump({p.name: [int(p.ntri), int(p.game_tris)] for p in parts}, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    print(str(info))
    return info


if __name__ == "__main__":
    main()
