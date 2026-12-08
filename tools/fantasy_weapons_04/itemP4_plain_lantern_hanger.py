"""P4 Plain Lantern Hanger: sculpt, paint, bake.

How his picture was read (picture turned 116.4 degrees so the grip stands upright and the blade points
up; all numbers below are pixels of that upright picture, where the knife is 1,731 px long from the
point to the far end of the pommel cap):
  blade        one piece of plain brushed grey steel with soft darker and lighter patches, no ornament.
               Single-edged and curved: the cutting edge is the outward-bulging edge with the belly
               (the lower edge in his picture), the spine the hollow edge, and the point sweeps up toward
               the spine side. 3.9 cm wide where it leaves the bolster, narrowing steadily to a fine point.
               A thin wedge, ground flat from the spine all the way to the edge: 4 mm thick at the spine
               by the bolster, 1.5 mm near the point, sharp along the whole cutting edge. The spine is
               rounded. The brushing is raised very lightly from the picture's own light and dark.
  bolster      the brass collar where the blade meets the handle. Its outline is read off the picture
               (slanted top, slightly curved bottom). It is an oval collar 3.4 cm deep, with flat faces
               and rounded sides, as thick as needed to wrap the grip. The hammered surface is raised
               from the picture.
  rim          the raised lip along the top of the bolster where the blade comes out: a 4 mm band that
               stands 1 mm proud of the collar all round.
  lantern mark the small lantern with a ring on top on the bolster's flat: cut 0.7 mm into the brass and
               dark, as painted (its two window panes are brass, level with the face). The picture shows
               one side only; a maker's mark is usually struck on one side, so the back of the bolster is
               plain hammered brass (copied from the plain brass beside the mark).
  knuckle bow  the brass strap that leaves the lower (cutting-edge) side of the bolster, sweeps out and
               round in a D and joins the pommel cap. Cut from the picture's outline as one solid piece,
               so the opening between the bow and the grip is open (you see through it from both sides).
               The strap is as wide as painted (about 0.9 cm, wider where it springs from the bolster
               and where it meets the cap) and 4.5 mm thick, with rounded edges, hammered like
               the bolster. It runs into the side of the bolster and on through the side of the cap, with
               no gap.
  grip         dark red-brown wood with a rough grain, turned. It is 3.9 cm across in the picture
               (spine to edge) and is made a little oval, 3.1 cm deep, as sabre grips are, so a hand can
               close round it. The grain is raised from the picture.
  leather      the picture shows leather bands, not three separate ribs: one band against the bolster,
               and two wide straps lying side by side (each overlapping the next, like two turns of one
               strap) a third of the way up from the pommel cap. Each is built as a real band 1.5 mm proud
               of the wood, with the slanted edges painted in his picture; the stitched-looking edges and
               tooling are raised from the picture.
  pommel cap   a brass cup over the end of the grip, 1.3 mm proud of the wood, with a rounded end; the
               bow joins its side.
The viewpoint: the picture looks at the knife a little from below (the cap's end face and the bands'
curves show). It is treated as straight-on, as for every item so far.
Nothing hangs and nothing glows (no charm, no glow map).
Size (proposal): 45 cm from the point to the far end of the pommel cap, in a straight line.
Origin: the grip point is 0,0,0: on the grip's centre line halfway between the bolster and the pommel cap,
the middle of the hand that holds it inside the bow. The grip is upright (+Y up, blade above); the flat of
the blade faces +Z (his painted side, so the proof sheet looks from the front); the cutting edge and the
bow face +X. The blade curves back toward -X, so the point sits 6 cm to the spine side of the grip's line.
Nodes: "blade" = the bare steel; "hilt" = bolster, rim, bow, grip, leather bands and cap.
"""
import os, time, json
import numpy as np
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "p4-plain-lantern-hanger", "Plain Lantern Hanger"
LENGTH_M = 0.45               # proposal: point to the far end of the pommel cap, straight line
LENGTH_PX = 1731.1            # that distance in his picture (measured on the cut-out)
ANG, CEN, PAD = 116.4, (910, 456), 460
SCR = "/home/claude/work/fw04/p4-plain-lantern-hanger"

SQ = 0.80                     # grip depth / width (oval grip)
BOL_T = 65.0                  # half depth of the bolster (px): 3.4 cm
RIM_T = 69.0                  # the rim stands 4 px (1 mm) proud of it
BOW_T = 8.6                   # half thickness of the bow (px): 4.5 mm
LEATHER = 5.8                 # leather bands stand this far proud of the wood (px): 1.5 mm
CAP_UP = 5.0                  # the pommel cap stands this far proud of the wood (px)
CAP0, CAP_END = 1712.0, 1764.0  # the cap: from where it starts on the grip to its end
GRIP0 = 1222.0                # the grip runs from inside the bolster ...
BOL_BOT = 1233.0              # ... (the bolster's bottom edge is about here at the middle)
GRIP_ROW = (BOL_BOT + CAP0) / 2   # the grip point: halfway between the bolster and the cap
BLADE_CAP0, BLADE_CAP1 = 7.7, 2.9   # half thickness of the spine (px): 4 mm by the bolster, 1.5 mm near the point
RIM_LINE = lambda x: 1078.0 + (x - 1405.0) * 0.31   # where the blade comes out of the rim (blade's lowest row)
# the leather: (top edge, bottom edge) as straight slanted lines row = a + b * (x - 1452)
BANDS = [("band_bolster", (1222.0, 0.0), (1277.0, 0.12)),
         ("strap_upper", (1477.0, 0.27), (1542.0, 0.14)),
         ("strap_lower", (1542.0, 0.14), (1608.0, 0.09))]


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def main():
    t0 = time.time()
    P = kit.Pic("p4-plain-lantern-hanger.png", angle=ANG, center=CEN, pad=PAD, thr=14, name=NAME,
                mask_fn=lambda im: make_mask(im, thr=14, hole_max=5000))   # the dark lantern mark is not a hole
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    brass = M & (h > 25) & (h < 65) & (s > 0.3)
    steel = M & (s < 0.3) & (h > 0)

    # ---------------- grip centre line and radius (from the spine-side edge, which the bow never touches)
    rr = np.arange(1240, 1716)
    left = np.array([np.nonzero(M[r, 1300:1470])[0][0] + 1300 for r in rr], float)
    rgt = np.array([1452 + np.argmin(M[r, 1452:1700]) - 1 for r in rr], float)   # first background pixel right of the middle
    clean = np.ones(len(rr), bool)
    for _, (a0, b0), (a1, b1) in BANDS:
        clean &= ~((rr > a0 - 30) & (rr < a1 + 30))
    clean &= (rr > 1290) & (rr < 1690) & np.isfinite(rgt)
    cfit = np.polyfit(rr[clean], (left[clean] + rgt[clean]) / 2, 1)
    gcen = lambda row: np.polyval(cfit, row)
    half = gcen(rr) - left
    half[~clean] = np.nan
    ok = np.isfinite(half)
    half = np.interp(rr, rr[ok], half[ok])
    half = nd.uniform_filter1d(nd.median_filter(half, 31), 41)
    grad = lambda row: np.interp(row, rr, half)
    print(f"  grip: leans {np.degrees(np.arctan(cfit[0])):.2f} deg in the turned picture; "
          f"{2 * grad(1350):.0f} px across at the top, {2 * grad(1650):.0f} px near the cap")

    # ---------------- blade
    blade_vis = kit.largest(nd.binary_opening(M & ~brass & (rows < RIM_LINE(cols) + 2) & (rows < 1135), iterations=1))
    blade_vis = nd.binary_fill_holes(blade_vis)
    # the blade carries on hidden inside the bolster: its two edges run straight on down to row 1180
    r_, c_ = np.nonzero(blade_vis)
    ext = {}
    for r in range(1000, 1060):
        xs = np.nonzero(blade_vis[r])[0]
        ext[r] = (xs.min(), xs.max())
    rr_e = np.array(sorted(ext)); lf = np.polyfit(rr_e, [ext[r][0] for r in rr_e], 1); rf = np.polyfit(rr_e, [ext[r][1] for r in rr_e], 1)
    tang = (rows >= 1040) & (rows <= 1180) & (cols >= np.polyval(lf, rows) + 2) & (cols <= np.polyval(rf, rows) - 2)
    blade_geo = blade_vis | tang
    TIP = np.array([float(c_[np.argmin(r_)]), float(r_.min())])
    print(f"  blade: point at col {TIP[0]:.0f}, row {TIP[1]:.0f}; {ext[1050][1] - ext[1050][0]} px wide at row 1050")

    # the cutting edge: the outline on the right of the blade's middle in each row (the belly side)
    ol = kit.outline(blade_geo)
    mid = np.full(blade_geo.shape[0], np.nan)
    for r in range(int(TIP[1]), 1181):
        xs = np.nonzero(blade_geo[r])[0]
        if len(xs):
            mid[r] = (xs.min() + xs.max()) / 2
    midr = np.where(np.isfinite(mid), mid, 0)[rows]
    sharp = ol & (cols >= midr) & (rows < RIM_LINE(cols) + 4) & (rows < 1135)
    spine = ol & (cols < midr) & (rows < RIM_LINE(cols) + 4) & (rows < 1135)
    d_e = nd.distance_transform_edt(~sharp).astype(np.float32)
    d_s = nd.distance_transform_edt(~spine).astype(np.float32)
    base_row = 1085.0

    def cap(x, row):
        d = np.hypot(x - TIP[0], row - TIP[1]) / np.hypot(1480 - TIP[0], base_row - TIP[1])
        return BLADE_CAP1 + (BLADE_CAP0 - BLADE_CAP1) * np.clip(d, 0, 1) ** 0.8

    def blade_prof(sd, x, y, e):
        row = -y
        c = cap(x, row)
        de, ds = L.bilinear(d_e, x, row), L.bilinear(d_s, x, row)
        t = de / np.maximum(de + ds, 1e-3)                     # 0 at the cutting edge, 1 at the spine
        wedge = 0.3 + (c - 0.3) * t ** 0.92
        rnd = c * np.sqrt(np.clip(1 - (1 - np.minimum(sd, c) / c) ** 2, 0, 1))   # rounded spine
        return np.minimum(wedge, rnd) * (sd > 0)

    parts = []
    blade = kit.plate("blade", blade_geo, blade_prof, 0.72, blade_vis, 2000, [(P.det, 0.35)])
    r0_, c0_ = r_.min() - 4, c_.min() - 4
    bg = blade_geo[r0_:1186, c0_:c_.max() + 5]
    def blade_full(sd, x, y, e):
        row = -y
        c = cap(x, row)
        de, ds = L.bilinear(d_e, x, row), L.bilinear(d_s, x, row)
        return np.minimum(0.3 + (c - 0.3) * (de / np.maximum(de + ds, 1e-3)) ** 0.92, c)
    # the game blade: a coarse copy of the same outline (thinning the sculpt that far can swallow a thin blade)
    blade.game = lambda: L.simplify(*slab_walled(bg, (r0_, c0_), 3.0, blade_full), 2000)
    parts.append(blade)

    # ---------------- bolster, rim and lantern mark
    bow_line = lambda row: 1572.0 + (row - 1135.0) * (1548.0 - 1572.0) / (1232.0 - 1135.0)   # the bolster's own right side
    # clean outline: top = the rim's outer edge (12 px above where the blade comes out), bottom = a smooth curve
    # through the painted brass/leather boundary, right side = the bolster's own side line, left = his outline
    bot_fit = np.polyfit([1385.0, 1460.0, 1545.0], [1213.0, 1235.0, 1229.0], 2)
    bol = M & (rows >= RIM_LINE(cols) - 12) & (rows <= np.polyval(bot_fit, cols)) & (cols <= bow_line(rows))
    bol = kit.largest(nd.binary_closing(nd.binary_opening(bol, iterations=3), iterations=3))
    bol = nd.binary_fill_holes(bol)
    bol_reg = bol & brass | (bol & (v < 0.25))
    mark = bol & (v < 0.2) & (rows > 1125) & (rows < 1210) & (cols > 1395) & (cols < 1505)
    mark = kit.largest(nd.binary_closing(mark, iterations=1)) | (bol & (v < 0.2) & (np.hypot(cols - 1412, rows - 1180) < 14))
    print(f"  lantern mark: {mark.sum()} px")
    markr = nd.gaussian_filter(mark.astype(np.float32), 0.8)

    def bol_prof(T, R, pw=3.0):
        def f(sd, x, y, e):
            return T * (1 - (1 - np.minimum(sd, R) / R) ** pw) ** (1 / pw) * (sd > 0)
        return f
    bolster = kit.plate("bolster", bol, bol_prof(BOL_T, 34.0), 0.8, bol_reg, 900, [(P.det, 0.9), (markr, -2.7)])
    # the back of the bolster copies plain brass beside the mark, not the mark
    mk_box = nd.binary_dilation(mark, iterations=7)
    def bol_sq(Q):
        x, row = Q[:, 0].copy(), -Q[:, 1]
        back = Q[:, 2] < 0
        ci = np.clip(np.round(x).astype(int), 0, M.shape[1] - 1); ri = np.clip(np.round(row).astype(int), 0, M.shape[0] - 1)
        hit = back & mk_box[ri, ci]
        x[hit] = 1512.0 + (x[hit] - 1388.0) * 0.45        # the plain brass right of the mark, same rows
        return np.c_[x, Q[:, 1], Q[:, 2]]
    bolster.squeeze = bol_sq          # (this moves the back's relief off the mark)
    # and the back's colour there: the brass round the mark, smoothed in, with the hammered texture of the plain
    # brass beside it laid over, blended softly into the rest of the back
    pic_f = P.pic.astype(np.float32)
    keep = (bol_reg & ~nd.binary_dilation(mark, iterations=12)).astype(np.float32)
    low = np.stack([nd.gaussian_filter(pic_f[..., k] * keep, 10) for k in range(3)], -1) / \
        np.maximum(nd.gaussian_filter(keep, 10), 1e-3)[..., None]
    hp = pic_f - np.stack([nd.gaussian_filter(pic_f[..., k], 4) for k in range(3)], -1)
    soft = np.clip(nd.gaussian_filter(nd.binary_dilation(mark, iterations=12).astype(np.float32), 3) * 1.25, 0, 1)
    def back_colour(parts):
        for q in parts:
            if q.name != "bolster":
                continue
            back = q.V[:, 2] < 0
            x, row = q.V[back, 0], -q.V[back, 1]
            xs = 1512.0 + (x - 1388.0) * 0.45
            col2 = L.bilinear(low, x, row) + L.bilinear(hp, xs, row)
            wgt = L.bilinear(soft, x, row)[:, None]
            q.C[back] = q.C[back] * (1 - wgt) + col2 * wgt
    parts.append(bolster)
    rim = bol & (rows < RIM_LINE(cols) + 18)
    rim = kit.largest(rim)
    parts.append(kit.plate("rim", rim, bol_prof(RIM_T, 30.0), 0.8, rim & brass, 300, [(P.det, 0.7)]))

    # ---------------- knuckle bow: one solid strap cut from the outline, running into the bolster and the cap
    grip_right = lambda row: gcen(row) + grad(row)
    bow = brass & (rows > 1100) & (cols > bow_line(np.minimum(rows, 1232))) & (cols > grip_right(np.clip(rows, 1240, 1715)) + 3)
    bow &= ~((rows >= CAP0 - 4) & (cols < 1556))
    bow = kit.largest(nd.binary_closing(nd.binary_opening(bow, iterations=1), iterations=2))
    bow = nd.binary_fill_holes(bow)
    bow_reg = bow.copy()
    capm_pic = M & (rows >= CAP0 - 4) & (cols < 1600) & (cols > 1380) & ~bow
    # the strap sinks into both ends: into the bolster's side, and right through the cap's side to the grip's middle
    into_cap = capm_pic & (cols > gcen(rows) + 20) & (rows <= CAP_END - 8)
    bow_geo = bow | (nd.binary_dilation(bow, iterations=14) & bol) | (nd.binary_dilation(bow, iterations=60) & into_cap)
    bow_geo = nd.binary_closing(bow_geo, iterations=2)
    from skimage.morphology import skeletonize
    wid = nd.distance_transform_edt(bow) * 2
    skb = skeletonize(bow) & (rows > 1350) & (rows < 1600)
    print(f"  bow: {bow.sum()} px; strap {np.median(wid[skb]):.0f} px wide in the picture's plane, rows 1350 to 1600")
    def bow_prof(sd, x, y, e):
        R = BOW_T
        return BOW_T * np.sqrt(np.clip(1 - (1 - np.minimum(sd, R) / R) ** 2, 0, 1)) * (sd > 0)
    parts.append(kit.plate("bow", bow_geo, bow_prof, 0.6, bow_reg, 1000, [(P.det, 0.6)]))

    # ---------------- grip (wood), leather bands, pommel cap
    def inset(p, cenf, radf, k_in):
        def sq(Q):
            row = -Q[:, 1]; c = cenf(row); r = np.maximum(radf(row), 1.0)
            k = np.clip((r - k_in) / r, 0.4, 1.0)
            return np.c_[c + k * (Q[:, 0] - c), Q[:, 1], Q[:, 2]]
        p.squeeze = sq
        return p
    leather_px = np.zeros(M.shape, bool)
    for _, (a0, b0), (a1, b1) in BANDS:
        leather_px |= (rows >= a0 + b0 * (cols - 1452)) & (rows <= a1 + b1 * (cols - 1452))
    wood_reg = M & (rows >= BOL_BOT) & (rows < CAP0) & (np.abs(cols - gcen(rows)) <= grad(rows) + 3) & ~leather_px
    grip = kit.turned("grip", GRIP0, CAP0 + 10, gcen, grad, wood_reg, 1500, [(P.det, 1.6)], ends=(0.0, 0.0),
                      squash=SQ, n_theta=320, step=0.5, game_theta=20)
    parts.append(inset(grip, gcen, grad, 4.0))

    for name, (a0, b0), (a1, b1) in BANDS:
        grow = LEATHER + (1.2 if name == "strap_lower" else 0.0)
        reg = M & leather_px & (rows >= a0 + b0 * (cols - 1452) - 1) & (rows <= a1 + b1 * (cols - 1452) + 1) & \
            (np.abs(cols - gcen(rows)) <= grad(rows) + 10) & ~brass
        p = sleeve(name, gcen, grad, (a0, b0), (a1, b1), grow, reg, 260, [(P.det, 1.0)])
        parts.append(inset(p, gcen, lambda row, g=grow: grad(row) + g, 4.0))

    RC = float(grad(CAP0)) + CAP_UP
    capf = lambda row: np.full_like(np.asarray(row, float), RC)
    cap_reg = M & (rows >= CAP0 - 2) & (cols < 1556) & brass
    capp = kit.turned("cap", CAP0, CAP_END, gcen, capf, cap_reg, 500, [(P.det, 0.9)], ends=(2.0, 22.0),
                      squash=SQ, n_theta=320, step=0.4, game_theta=22)
    inset(capp, gcen, capf, 4.0)
    sq_in = capp.squeeze
    lip = np.polyfit([1400.0, 1460.0, 1540.0], [1716.0, 1729.0, 1712.0], 2)
    def cap_sq(Q):            # the wood meets the cap's rim along a curve in the picture (row 1716 at the left, 1729 in
        Q2 = sq_in(Q)         # the middle, 1712 at the right): the cap's top is painted from just below it, not the wood
        x, row = Q2[:, 0], -Q2[:, 1]
        line = np.polyval(lip, np.clip(x, 1395, 1545)) + 2.5
        return np.c_[x, -np.where(row < line, 2 * line - row, row), Q2[:, 2]]   # mirrored below it (no streaks)
    capp.squeeze = cap_sq
    parts.append(capp)

    # ---------------- blade centre curve (for effects): middle of the blade from the rim to the point
    # the middle of each row of the blade (rows where its whole width shows), carried on straight down
    # between its two edge lines to where the blade leaves the rim
    rws = np.arange(int(TIP[1]) + 4, 1071)
    mids = np.array([mid[r] for r in rws])
    mids = nd.uniform_filter1d(mids, 21, mode="nearest")
    mline = lambda row: (np.polyval(lf, row) + np.polyval(rf, row)) / 2
    tt = np.arange(1070, 1130, 0.25)
    br = tt[np.argmin(np.abs(tt - RIM_LINE(mline(tt))))]
    BASE = np.array([float(mline(br)), float(br)])
    curve = np.r_[[BASE], np.c_[mids, rws][::-1], [TIP]]
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(curve, axis=0).T))]
    pick = np.interp(np.linspace(0, seg[-1], 16), seg, np.arange(len(curve)))
    curve16 = np.c_[np.interp(pick, np.arange(len(curve)), curve[:, 0]), np.interp(pick, np.arange(len(curve)), curve[:, 1])]

    # ---------------- save
    scale = LENGTH_M / LENGTH_PX
    lean = -np.arctan(cfit[0])
    ROT = np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    origin = np.array([float(gcen(GRIP_ROW)), -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    base_b = np.array([BASE[0], -BASE[1], 0.0]); tip_b = np.array([TIP[0], -TIP[1], 0.0])
    cm = lambda px: round(float(px) * scale * 100, 1)
    bw = ext[1050][1] - ext[1050][0]
    extra = dict(pic_view=dict(roll=round(float(ANG + np.degrees(lean)), 3)),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_curve_m=[w(np.array([c, -r, 0.0])) for c, r in curve16],
                 blade_curve_length_m=round(float(seg[-1] * scale), 4),
                 blade_half_width_base_m=round(float(bw / 2 * scale), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=round(float((CAP0 - BOL_BOT) * scale), 4),
                 catalog_id="P4", owner=None, kind="hanger (curved knife with knuckle bow)", group_label="Knives",
                 origin=("The grip point: on the grip's centre line halfway between the bolster and the pommel cap, the "
                         "middle of the hand inside the bow. Grip upright (+Y), blade above; the flat of the blade faces "
                         "+Z (his painted side); the cutting edge and the bow face +X."),
                 size_note=(f"45 cm from the point to the end of the pommel cap (proposal). Blade "
                            f"{cm(np.linalg.norm(tip_b - base_b))} cm straight ({cm(seg[-1])} cm along the curve), "
                            f"{cm(bw)} cm wide at the bolster, 4 mm thick at the spine. Grip {cm(2 * grad(1400))} x "
                            f"{cm(2 * grad(1400) * SQ)} cm (oval), bow strap 0.9 cm x 4.5 mm."))
    finish(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin,
           groups={"blade": ["blade"], "hilt": None}, rot=ROT, t0=t0, extra=extra, post=back_colour,
           weights={"bolster": 5.0, "rim": 2.5, "bow": 1.6, "cap": 2.5, "grip": 1.2,
                    "band_bolster": 1.6, "strap_upper": 1.6, "strap_lower": 1.6, "blade": 0.85})


def sleeve(name, cen, rad, top, bot, grow, region, budget, relief, n_theta=320, n_u=110, ends=1.8):
    """A leather band round the grip between two slanted edges, row = a + b * (x - 1452) (x = its place
    in the picture). Built as a turned band, then each point slid along the grip to lie between them.
    The band's edges are rounded down onto the wood over `ends` px."""
    (a0, b0), (a1, b1) = top, bot
    def make(nu, nt):
        u = np.linspace(0, 1, nu) if np.isscalar(nu) else np.asarray(nu, float); nu = len(u)
        th = np.linspace(0, 2 * np.pi, nt, endpoint=False)
        U, T = np.meshgrid(u, th, indexing="ij")
        row_mid = (a0 + a1) / 2
        x_off = (rad(row_mid) + grow) * np.sin(T)
        cmid = cen(row_mid)
        rt = a0 + b0 * (cmid + x_off - 1452); rb = a1 + b1 * (cmid + x_off - 1452)
        row = rt + U * (rb - rt)
        L_ = (rb - rt)
        dl = np.minimum(U * L_, (1 - U) * L_)
        r = rad(row) + grow - (grow + 0.6) * (1 - np.sqrt(np.clip(1 - (np.clip(ends - dl, 0, ends) / ends) ** 2, 0, 1)))
        r = r / np.sqrt(np.cos(T) ** 2 / SQ ** 2 + np.sin(T) ** 2)
        X = cen(row) + r * np.sin(T); Z = r * np.cos(T)
        Vv = np.stack([X, -row, Z], -1).reshape(-1, 3)
        ids = np.arange(nu * nt).reshape(nu, nt)
        a = ids[:-1]; b = np.roll(ids[:-1], -1, 1); c = ids[1:]; d = np.roll(ids[1:], -1, 1)
        F = np.r_[np.c_[a.ravel(), b.ravel(), c.ravel()], np.c_[b.ravel(), d.ravel(), c.ravel()]]
        cen3 = Vv[F].mean(1); fn = np.cross(Vv[F[:, 1]] - Vv[F[:, 0]], Vv[F[:, 2]] - Vv[F[:, 0]])
        radial = cen3.copy(); radial[:, 0] -= cen(-cen3[:, 1]); radial[:, 1] = 0
        if (np.einsum("ij,ij->i", fn, radial) < 0).mean() > 0.5:
            F = F[:, [0, 2, 1]]
        return Vv, F
    lin = L._lin()
    V, F = make(max(8, int(n_u * lin)), max(16, int(n_theta * lin)))
    rmid = (a0 + a1) / 2
    return L.Part(name, V, F, fill="rot", axis=(np.array([float(cen(rmid)), 0, 0]), np.array([0, 1.0, 0])),
                  region=region, budget=budget, relief=relief,
                  game=lambda: make([0, 0.04, 0.12, 0.35, 0.65, 0.88, 0.96, 1], 36))   # rows close at the edges


def slab_walled(mask, origin_rc, step, profile):
    """Like lib17.slab, but the outline keeps the full thickness and front and back are joined by a straight
    wall (for a light game mesh whose sides stay clean). Copied from the batch 2 axe."""
    sdf = L.sdf_of_mask(mask)
    gy, gx = np.gradient(sdf)
    H, W = mask.shape
    rr_ = np.arange(0, H - 1, step); cc_ = np.arange(0, W - 1, step)
    R, C = np.meshgrid(rr_, cc_, indexing="ij")
    sv = L.bilinear(sdf, C.ravel(), R.ravel()).reshape(R.shape)
    inside = sv > 0
    cin = inside[:-1, :-1] | inside[1:, :-1] | inside[:-1, 1:] | inside[1:, 1:]
    used = np.zeros_like(inside)
    used[:-1, :-1] |= cin; used[1:, :-1] |= cin; used[:-1, 1:] |= cin; used[1:, 1:] |= cin
    idx = -np.ones(R.shape, np.int64); n = used.sum(); idx[used] = np.arange(n)
    pr, pc, ps = R[used].astype(float), C[used].astype(float), sv[used]
    out = ps <= 0
    g_r = L.bilinear(gy, pc[out], pr[out]); g_c = L.bilinear(gx, pc[out], pr[out])
    gl2 = np.maximum(g_r ** 2 + g_c ** 2, 1e-6)
    r_s, c_s = pr[out].copy(), pc[out].copy()
    for _ in range(3):
        s_ = L.bilinear(sdf, pc[out], pr[out]); pr[out] -= s_ * g_r / gl2; pc[out] -= s_ * g_c / gl2
    dr, dc = pr[out] - r_s, pc[out] - c_s; dl = np.hypot(dr, dc); k = np.where(dl > 1.5 * step, 1.5 * step / np.maximum(dl, 1e-9), 1.0)
    pr[out] = r_s + dr * k; pc[out] = c_s + dc * k
    x = pc + origin_rc[1]; y = -(pr + origin_rc[0])
    hh = np.maximum(profile(np.maximum(ps, 0), x, y, None), 0.2)
    V = np.r_[np.c_[x, y, hh], np.c_[x, y, -hh]]
    a = idx[:-1, :-1][cin]; b = idx[:-1, 1:][cin]; c = idx[1:, :-1][cin]; d = idx[1:, 1:][cin]
    Ff = np.r_[np.c_[a, c, b], np.c_[b, c, d]]
    Ff = Ff[(Ff[:, 0] != Ff[:, 1]) & (Ff[:, 1] != Ff[:, 2]) & (Ff[:, 0] != Ff[:, 2])]
    cen = V[Ff].mean(1); cs = L.bilinear(sdf, cen[:, 0] - origin_rc[1], -cen[:, 1] - origin_rc[0])
    Ff = Ff[~(out[Ff].all(1) & (cs < 0))]
    ar = np.linalg.norm(np.cross(V[Ff[:, 1]] - V[Ff[:, 0]], V[Ff[:, 2]] - V[Ff[:, 0]]), axis=1)
    Ff = Ff[ar > 1e-6]
    Fb = Ff[:, [0, 2, 1]] + n
    E = np.r_[Ff[:, [0, 1]], Ff[:, [1, 2]], Ff[:, [2, 0]]]
    key = np.sort(E, 1); _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    bd = E[cnt[inv.ravel()] == 1]
    Fw = np.r_[np.c_[bd[:, 1], bd[:, 0], bd[:, 0] + n], np.c_[bd[:, 1], bd[:, 0] + n, bd[:, 1] + n]]
    return V, np.r_[Ff, Fb, Fw]


def finish(name, title, group, parts, cam, shape, pic, scale, origin, groups, weights, rot=np.eye(3), extra=None, t0=None,
           post=None):
    """kit.finish_nodes with two changes (as the batch 2 spear did): the colours are taken before the relief
    is raised and baked from the un-raised sculpt (so the leather edges and the dark lantern mark keep their
    colour), and the texture is shared out by weight (the bolster with its mark, the rim and the cap get more
    texture per centimetre than the plain blade)."""
    t0 = t0 or time.time()
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles: " + ", ".join(f"{p.name} {p.ntri:,}" for p in parts))
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)
    L.colours(parts, pic)
    if post:
        post(parts)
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
    M = np.asarray(rot, float) * scale
    g2 = L.transform_game(g, M, -(M @ np.asarray(origin, float)))
    names = [p.name for p in parts]
    taken = set(n for vv in groups.values() if vv for n in vv)
    gidx = {k: [names.index(n) for n in (vv if vv else [n for n in names if n not in taken])] for k, vv in groups.items()}
    path = os.path.join(kit.OUTROOT, name + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, title, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, vv).sum()) for k, vv in gidx.items()}
    info = dict(id=name, name=title, group=group, file=name + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info["part_triangles"] = {p.name: [int(p.ntri), int(p.game_tris)] for p in parts}
    if extra:
        info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, name + ".json"), "w"), indent=1)
    print(str(info))
    return info


if __name__ == "__main__":
    main()
