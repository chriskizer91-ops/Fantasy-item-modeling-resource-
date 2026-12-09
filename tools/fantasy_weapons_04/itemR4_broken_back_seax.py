"""R4 The Broken-Back Seax: sculpt, paint, bake.

How his picture was read (the picture is turned 109.2 degrees clockwise so the point is straight up and
the iron cap at the bottom; all numbers below are pixels of that turned picture, where 1 px = 0.22 mm):
  blade      one piece of steel, single-edged, 21.8 cm from the brass collar to the point and 3.8 cm wide.
             The cutting edge (on the left as painted) runs nearly straight, then curves in to the point.
             The back runs straight down from the collar for most of the blade, then breaks and runs in a
             straight line down to the point (the "broken back").
             How thick it is, read from the painted facets:
               - the pattern panel and the strip of steel above it along the back are the thick part:
                 4.5 mm at the collar, 3.7 mm where the panel ends near the point;
               - the plain grey steel below the panel is a long flat bevel down to a sharp edge;
               - the broken back has its own narrow bevel (the lighter strip between the upper brass line
                 and the back). A crease runs from the point up to where the brass lines meet: there the
                 bevel and the clip's bevel meet. The back along the clip is about 1.1 mm thick, thinning
                 to the point; the straight back is square with softened corners;
               - near the collar the edge stops at a small notch; between the notch and the collar the
                 blade is left full thickness (a short unsharpened stretch), and the bevel ends in a
                 small step there, as painted (the slanted line from the notch up to the lower brass line).
             The pattern panel: nested chevrons of light and dark twisted steel, framed by two thin brass
             lines that meet in a point near the tip. The chevrons are raised 0.25 mm (light) and sunk (dark)
             from the picture's own light and dark; the brass lines stay flush. The pitting and fine
             scratches of the plain steel are raised from the picture too, fading out at the very edge.
             The cutout's edge wobbled by up to 3 px (JPEG noise where his thin dark edge bevel meets the black);
             his edge is straight, so the edge and the back are smoothed (the point, the corner of the broken back
             and the notch are kept) and built as a smooth line between pixels.
             Only one flat is painted; the other flat is its mirror image (the same panel and brass
             lines), since such a blade is patterned right through.
  hilt       oval, not round (the coordinator's choice, as Christopher left the grips to him): each part is
             as wide as painted, which is all his picture shows, and 0.73 as deep front to back. The wide
             sides face the flats of the blade, as a hand holds it.
  collar     a plain brass ring, 3.8 cm wide, 2.8 cm deep and 2.2 cm long, a little bigger than the grip;
             small dents raised from the picture.
  grip       polished antler, read row by row: 3.6 cm wide (2.7 deep) at the collar, swelling to 4.5 cm
             (3.3 deep) in the palm, narrowing to 4.1 cm, then flaring to 4.4 cm at the cap. Its dark brown
             furrows are sunk and its pale ridges raised, from the picture.
  cap        dark iron, a short flat-ended oval ring 1.1 cm long, 4.6 to 4.8 cm wide and 3.4 to 3.5 cm deep,
             slightly bigger than the antler. Its lower half is in deep shadow in his picture, so the cutout
             takes it from the cap's own rounded outline (the plain cutout lost it in the black).
The viewpoint: the picture looks at the knife a little from the point's end, more so toward the cap (the
round parts show their rims as curves). The knife is built straight-on, as every item so far; the oval
parts are painted as if seen from that angle (steeper on the flatter section, so each rim still lands where
he painted it), so the collar's top face, the antler's front and the cap's band each take their colours
from where his picture shows them.
Nothing hangs. Nothing glows.
Size (proposal): 36 cm from the point to the end of the iron cap, chosen by the coordinator (first proposed at
45 cm, where the round grip came out 4.6 to 5.6 cm thick). Every proportion of his picture is kept; the whole
knife is smaller. The blade is 3.8 cm wide and 4.5 mm thick at the back.
Origin: the grip point is 0,0,0: on the grip's centre line halfway between the collar and the cap, the middle
of the hand (the antler is 11 cm long). The knife is upright: point up (+Y), the line from the cap's end to the
point exactly vertical.
As painted the cutting edge faces -X, so, like the hook knife and the axe, the model is turned half round: the
cutting edge faces +X and his painted side faces -Z (the proof sheet looks at it from behind).
Nodes: "blade" (the steel only), "hilt" (collar, grip, cap).
"""
import os, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from skimage.morphology import convex_hull_image
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "r4-the-broken-back-seax", "The Broken-Back Seax"
LENGTH_M = 0.36                # proposal: point to the end of the iron cap (the coordinator's choice; was 0.45)
SQ = 0.73                      # the collar, grip and cap are oval: 0.73 as deep (front to back) as they are wide
THK = 1.03                     # blade thickness scale: 4.5 mm at the back by the collar at 36 cm
ANG, CEN, PAD = -109.2, (896, 504), 500
SCR = "/home/claude/work/fw04/r4-the-broken-back-seax"

TIP = np.array([1390.5, 143.0])
BRASS_POINT = np.array([1417.0, 357.0])     # where the two brass lines meet
NOTCH_ROW = 1063.0                           # the sharp edge ends here
COLLAR = (1140.0, 1240.0)                    # rows of the collar's ends (on its axis)
CAP = (1742.0, 1791.0)                       # rows of the cap's ends (on its axis)
GRIP_ROW = 0.5 * (COLLAR[1] + CAP[0])        # middle of the antler
AX0, AX1 = np.array([1398.0, 1190.0]), np.array([1370.0, 1766.0])   # hilt axis (collar centre, cap centre)


def axc(row):
    return AX0[0] + (np.asarray(row, float) - AX0[1]) * (AX1[0] - AX0[0]) / (AX1[1] - AX0[1])


def tilt(row):
    """How much the picture looks along the knife at each row: sin of the angle (rims as curves)."""
    return np.interp(row, [AX0[1], AX1[1]], [0.17, 0.50])


def mask_fn(im):
    m = make_mask(im, thr=16)
    lo = make_mask(im, thr=7)
    box = np.zeros_like(m); box[140:410, 1590:1730] = True       # the iron cap (original picture)
    m = m | (convex_hull_image(lo & box) & box)
    return nd.binary_fill_holes(m)


def poly(shape, pts):
    return kit.poly(shape, pts)


def line_mask(shape, p0, p1, w=2):
    im = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(im).line([tuple(p0), tuple(p1)], fill=255, width=w)
    return np.asarray(im) > 0


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = kit.Pic("r4-the-broken-back-seax.jpg", angle=ANG, center=CEN, pad=PAD, name=NAME, mask_fn=mask_fn)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    sh = M.shape
    lum = P.R.astype(np.float32) @ np.array([0.3, 0.55, 0.15], np.float32) / 255

    # ---------------- blade outline: as painted down to just above the collar, then pushed into the collar
    blade_pic = M & (rows < 1138) & (rows >= 100)
    blade_geo = (M & (rows < 1126)) | ((rows >= 1126) & (rows <= 1172) & (cols >= 1322) & (cols <= 1473))
    blade_geo = kit.largest(blade_geo)
    # the cutout's edge wobbles by up to 3 px (JPEG noise where the dark edge meets the black): the edge and
    # the back are smoothed row by row, keeping the point, the corner of the broken back and the notch
    from scipy.signal import savgol_filter
    rb = np.arange(int(TIP[1]) + 3, 1126)
    Lc = np.array([np.nonzero(blade_geo[r])[0].min() for r in rb], float)
    Rc = np.array([np.nonzero(blade_geo[r])[0].max() for r in rb], float)
    Ls, Rs = Lc.copy(), Rc.copy()
    for r0, r1, arr, src, wdw in ((rb[0], 1058, Ls, Lc, 31), (rb[0], 556, Rs, Rc, 31), (556, 1126, Rs, Rc, 61)):
        i = (rb >= r0) & (rb < r1)
        arr[i] = savgol_filter(src[i], wdw, 2, mode="interp")
    i = (rb >= 380) & (rb < 1058)                    # the long nearly straight stretch of the edge: smoothed more
    blend = np.clip((rb[i] - 380) / 40.0, 0, 1)
    Ls[i] = (1 - blend) * Ls[i] + blend * savgol_filter(Lc[i], 121, 2, mode="interp")
    for k, r in enumerate(rb):
        blade_geo[r] = (cols[r] >= np.round(Ls[k])) & (cols[r] <= np.round(Rs[k]))
    print(f"  outline smoothed: edge moved {np.abs(Ls - Lc).max():.1f} px at most, back {np.abs(Rs - Rc).max():.1f} px")
    out = kit.outline(blade_geo)
    ridge_col = lambda r: np.interp(r, [TIP[1], BRASS_POINT[1], 588.0, 3000.0], [TIP[0], BRASS_POINT[0], 1471.0, 1471.0])
    sharp = out & (rows < NOTCH_ROW) & (cols < ridge_col(rows)) & ~((rows > 357) & (cols > 1400))
    clipo = out & ~sharp & (rows < 600) & (cols >= ridge_col(rows) - 1)
    print(f"  sharp edge {sharp.sum()} px, clip back {clipo.sum()} px of {out.sum()} px of outline")

    # thick parts: the pattern panel with the strip above it along the back, and the unsharpened stretch by the collar
    panel = poly(sh, [(1417, 352), (1406, 430), (1406, 1180), (1520, 1180), (1520, 588), (1471, 588)]) & blade_geo
    ricasso = poly(sh, [(1290, 1066), (1324, 1090), (1360, 1084), (1396, 1062), (1407, 1040), (1407, 1180), (1290, 1180)]) & blade_geo
    ridge = line_mask(sh, TIP, BRASS_POINT, 2) & blade_geo
    K = panel | ricasso
    clipf = blade_geo & ~K & (cols > ridge_col(rows)) & (rows < 600)          # the broken back's own bevel
    bevel = blade_geo & ~K & ~clipf                                           # the long plain bevel to the edge
    TK = lambda r: THK * np.interp(r, [BRASS_POINT[1], 1140.0], [8.2, 10.0])        # half thickness of the thick part
    TR = lambda r: THK * np.interp(r, [TIP[1], BRASS_POINT[1]], [0.4, 8.2])         # half thickness along the crease
    C0 = lambda r: THK * np.interp(r, [TIP[1], 300.0, 450.0, 560.0, 600.0], [0.35, 1.6, 2.5, 6.5, 9.0])  # clip back

    crest = panel | ridge
    Tc = np.where(ridge & ~panel, TR(rows), TK(rows)).astype(np.float32)
    dc, ind = nd.distance_transform_edt(~crest, return_indices=True)
    Tn = nd.gaussian_filter(Tc[ind[0], ind[1]], 3.0)
    ds = nd.distance_transform_edt(~sharp)
    dO = nd.distance_transform_edt(~clipo)
    dr_ = nd.distance_transform_edt(~ricasso)
    E = 0.3
    Hb = E + (Tn - E) * ds / np.maximum(ds + dc, 1e-6)
    Hb = np.maximum(Hb, TK(rows) - 1.0 * dr_)                                 # the small step where the bevel ends
    Hc = C0(rows) + (Tn - C0(rows)) * dO / np.maximum(dO + dc, 1e-6)
    H = np.where(K, TK(rows), np.where(clipf, Hc, Hb)).astype(np.float32)
    H = np.where(blade_geo, H, 0.3).astype(np.float32)
    H = np.maximum(H, 0.3)
    if os.environ.get("R4_DEBUG"):           # the thickness map and the regions, for checking (scratch only)
        dbg = np.dstack([(H / 11 * 255).clip(0, 255)] * 3).astype(np.uint8)
        dbg[sharp] = [255, 0, 0]; dbg[clipo] = [0, 255, 0]; dbg[ridge] = [0, 128, 255]
        Image.fromarray(dbg[100:1200, 1250:1520]).save(os.path.join(SCR, "dbg_thick.png"))

    def blade_full(sd, x, y, e):
        return L.bilinear(H, x, -y)

    def blade_prof(sd, x, y, e):
        hh = L.bilinear(H, x, -y)
        R = np.clip(0.45 * hh, 0.8, 3.0); p = 2.5
        f = (1 - (1 - np.minimum(sd, R) / R) ** p) ** (1 / p)                 # square back with softened corners
        return hh * f * (sd > 0)

    # relief: chevrons in the panel (light raised, dark sunk), pitting and scratches elsewhere; brass flush
    brass = M & (h > 28) & (h < 62) & (s > 0.32) & (v > 0.28)
    brass_b = nd.binary_dilation(brass & blade_pic, iterations=2)
    pan_in = poly(sh, [(1417, 357), (1409, 430), (1409, 1100), (1500, 1100), (1500, 588), (1467, 588)]) & blade_pic
    chev = nd.gaussian_filter(lum, 1.0) - nd.gaussian_filter(lum, 7.0)
    chev = np.clip(chev / (np.percentile(np.abs(chev[pan_in]), 97) + 1e-6), -1.2, 1.2)
    sdb = L.sdf_of_mask(blade_geo)
    taper = (np.clip(ds / 10.0, 0, 1) * np.clip(sdb / 3.0, 0, 1)).astype(np.float32)
    panel_soft = nd.gaussian_filter((pan_in & ~brass_b).astype(np.float32), 1.0)
    plain = blade_pic & ~pan_in & ~brass_b
    det_plain = L.detail_map(P.R, plain, 0.8, 4.0)
    det_pan = L.detail_map(P.R, pan_in, 0.7, 2.5)
    bl_relief = [((chev * panel_soft * taper).astype(np.float32), 1.15),
                 ((det_plain * taper).astype(np.float32), 0.45),
                 ((det_pan * panel_soft * taper).astype(np.float32), 0.2)]
    # the blade's outline as a smooth line between pixels (the cutout's edge is in whole pixels, 0.27 mm steps,
    # which showed as small lumps along the edge): distance to the smoothed edge and back, row by row
    sdf = L.sdf_of_mask(blade_geo)
    k0 = 6
    for k, r in enumerate(rb):
        cc = cols[r]
        gl = np.gradient(Ls)[k]; gr = np.gradient(Rs)[k]
        dl = (cc - Ls[k] + 0.5) / np.sqrt(1 + gl * gl); drt = (Rs[k] + 0.5 - cc) / np.sqrt(1 + gr * gr)
        a = np.minimum(dl, drt) if r < 1058 else np.where(cc > 1400, drt, sdf[r])
        sdf[r] = np.minimum(a, sdf[r]) if k < k0 else a
    r_, c_ = np.nonzero(blade_geo); r0_, c0_ = r_.min() - 4, c_.min() - 4
    sdc = sdf[r0_:r_.max() + 5, c0_:c_.max() + 5]
    Vb, Fb = slab_sdf(sdc, (r0_, c0_), 0.62, blade_prof)
    blade = L.Part("blade", Vb, Fb, fill="through", region=blade_pic, budget=3200, relief=bl_relief)
    def blade_game():
        Vg, Fg = slab_walled(None, (r0_, c0_), 3.0, blade_full, sdf=sdc)
        return L.simplify(Vg, Fg, 3200)
    blade.game = blade_game
    parts = [blade]

    # ---------------- hilt: three turned parts round one straight axis
    dx = lambda rr, r: np.clip((cols - axc(rows)) / r, -1, 1)
    def ell(row0, r):            # picture row of a rim's near side at each column (the rim seen at an angle)
        return row0 + tilt(row0) * r * np.sqrt(1 - dx(None, r) ** 2)
    collar_reg = M & (rows >= 1134) & (rows <= ell(COLLAR[1], 87.0)) & (np.abs(cols - axc(rows)) < 90)
    cap_reg = M & (rows >= ell(CAP[0], 104.0)) & (rows > 1700)
    grip_reg = M & (rows > ell(COLLAR[1], 87.0) + 2) & (rows < ell(CAP[0], 104.0) - 2) & (rows > 1235)

    rr = np.arange(1236, 1750)
    hw = []
    for r in rr:
        xs = np.nonzero(M[r, 1200:1560])[0]
        hw.append((xs.max() - xs.min()) / 2 if len(xs) else 90.0)
    hw = np.array(hw, float)
    hw[rr < 1252] = hw[rr == 1252][0]                    # under the collar's rim
    hw[rr > 1726] = hw[rr == 1726][0]                    # under the cap's rim
    hw = nd.uniform_filter1d(hw, 21)
    grad = lambda row: np.interp(row, rr, hw)
    const = lambda val: (lambda row: np.full_like(np.asarray(row, float), float(val)))
    print(f"  grip: {2 * grad(1262):.0f} px across at the collar, {2 * grad(1460):.0f} in the palm, "
          f"{2 * grad(1640):.0f} below, {2 * grad(1720):.0f} at the cap")

    def picture_view(p, rad, inset):
        """Paint a turned part as his picture sees it: a point z in front of the axis shows tilt(row) * z / SQ lower
        in the picture (tilt is measured on his picture as the rim's curve over the half width; the section is only
        SQ as deep as it is wide, so the angle is that much steeper); take the paint a little inside the outline (past his rim light); the hidden back copies
        the front (mirror image)."""
        def sq(Q):
            row = -Q[:, 1]; c = axc(row); r = np.maximum(rad(row), 1.0)
            k = np.clip((r - inset) / r, 0.4, 1.0)
            z = Q[:, 2]
            return np.c_[c + k * (Q[:, 0] - c), -(row + tilt(row) / SQ * z), z]
        p.squeeze = sq
        p.fill = "map"
        p.mapfn = lambda Q: sq(np.c_[Q[:, 0], Q[:, 1], np.abs(Q[:, 2])])
        return p

    det_brass = L.detail_map(P.R, collar_reg, 0.8, 4.0)
    collar = ring_part("collar", COLLAR[0], COLLAR[1], const(87.0), 2.5, 2.5, collar_reg, 560, [(det_brass, 0.45)],
                       n_theta=384, game_theta=26)
    parts.append(picture_view(collar, const(87.0), 3.0))

    det_g1 = L.detail_map(P.R, grip_reg, 0.8, 3.5)
    det_g2 = L.detail_map(P.R, grip_reg, 1.5, 9.0)
    grip = kit.turned("grip", 1234.0, 1748.0, axc, grad, grip_reg, 2000, [(det_g1, 0.8), (det_g2, 2.0)],
                      ends=(0.0, 0.0), n_theta=384, step=0.6, game_theta=24, squash=SQ)
    parts.append(picture_view(grip, grad, 4.0))

    caprad = lambda row: np.interp(row, [CAP[0], CAP[1]], [105.0, 111.0])
    det_cap = L.detail_map(P.R, cap_reg, 0.8, 4.0)
    cap = ring_part("cap", CAP[0], CAP[1], caprad, 2.0, 6.0, cap_reg, 520, [(det_cap, 0.5)],
                    n_theta=384, game_theta=28, side_step=0.4)
    parts.append(picture_view(cap, caprad, 3.0))

    def cap_end(parts):
        """The cap's flat end is out of sight in his picture (and the cap's lower rim is nearly black there): paint
        it from the middle of the cap's band, column for column, a little inside the outline."""
        for p in parts:
            if p.name == "cap":
                endf = p.N[:, 1] < -0.6
                x = p.V[endf, 0]; c = axc(CAP[1])
                xs = c + 0.8 * (x - c)
                d0 = np.clip((xs - c) / 105.0, -1, 1); d1 = np.clip((xs - c) / 111.0, -1, 1)
                mid = 0.5 * (CAP[0] + tilt(CAP[0]) * 105 * np.sqrt(1 - d0 ** 2) + CAP[1] + tilt(CAP[1]) * 111 * np.sqrt(1 - d1 ** 2))
                p.src[endf] = np.c_[xs, mid]
                print(f"  cap end: {endf.sum()} points painted from the middle of the band")

    # ---------------- save
    scale = LENGTH_M / (CAP[1] - TIP[1])
    end_c = np.array([axc(CAP[1]), CAP[1]])
    slope = (end_c[0] - TIP[0]) / (end_c[1] - TIP[1])        # columns per row from the point to the cap's end
    lean = -np.arctan(slope)
    FLIP = np.diag([-1.0, 1.0, -1.0])                        # half turn round Y: the cutting edge faces +X
    ROT = FLIP @ np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    origin = np.array([float(axc(GRIP_ROW)), -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    base_b = np.array([1397.5, -COLLAR[0], 0.0]); tip_b = np.array([TIP[0], -TIP[1], 0.0])
    cm = lambda px: round(float(px) * scale * 100, 1)
    blade_w = 1473 - 1322
    extra = dict(pic_view=dict(roll=round(float(ANG + np.degrees(lean)), 3), back=1),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_half_width_base_m=round(float(blade_w / 2 * scale), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=round(float((CAP[0] - COLLAR[1]) * scale), 4),
                 catalog_id="R4", owner=None, kind="seax (single-edged knife)", group_label="Knives",
                 origin=("The grip point: on the grip's centre line halfway between the brass collar and the iron cap, "
                         "the middle of the hand (the oval grip's wide sides face the flats of the blade). Point up (+Y); the "
                         "cutting edge faces +X; his painted side faces -Z."),
                 size_note=(f"36 cm from the point to the end of the iron cap (proposal), his proportions kept. Blade "
                            f"{cm(COLLAR[0] - TIP[1])} cm long, {cm(176)} cm wide, 4.5 mm thick at the back. Oval hilt, 0.73 as "
                            f"deep as wide: antler grip {cm(2 * grad(1262))} to {cm(2 * hw.max())} cm wide, "
                            f"{cm(2 * grad(1262) * SQ)} to {cm(2 * hw.max() * SQ)} cm deep; collar {cm(174)} x {cm(174 * SQ)} cm; "
                            f"cap {cm(2 * 111)} x {cm(2 * 111 * SQ)} cm."))
    finish_weighted(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin,
                    groups={"blade": ["blade"], "hilt": None},
                    weights={"blade": 2.3, "collar": 1.6, "grip": 1.0, "cap": 1.3}, rot=ROT, t0=t0, extra=extra,
                    pre_relief=cap_end)


def ring_profile(r0, r1, rad, ct, cb, side_step, face_step):
    """Profile of a short turned ring with flat ends (radius, row): the top face from the axis out, a rounded
    corner, the side, a rounded corner, the bottom face back to the axis. The flat faces are built of many
    rings, so they can be painted and baked (a single fan of long triangles bakes as streaks)."""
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


def ring_part(name, r0, r1, rad, ct, cb, region, budget, relief, n_theta=384, game_theta=24, side_step=0.45,
              face_step=1.2):
    """A short turned ring round the hilt's axis (the collar, the cap), with flat ends built of many rings."""
    def make(ss, fs, nt):
        rt, yt = ring_profile(r0, r1, rad, ct, cb, ss, fs)
        V, F = L.lathe(rt, -yt, None, np.zeros(3), axis=(0, 1, 0), ref=(0, 0, 1), n_theta=nt)
        V[:, 0] += axc(-V[:, 1])
        V[:, 2] *= SQ                                  # oval, like the grip
        return V, F
    V, F = make(side_step / L._lin(), face_step / L._lin(), n_theta)
    nprof = max(6, budget // (2 * game_theta))
    gs = (r1 - r0) / max(3, nprof // 2)
    gf = float(rad(r0)) / max(2, nprof // 4)
    return L.Part(name, V, F, fill="rot", axis=(np.array([float(axc(0.5 * (r0 + r1))), 0, 0]), np.array([0, 1.0, 0])),
                  region=region, budget=budget, relief=relief, game=lambda: make(gs, gf, game_theta))


def slab_sdf(sdf, origin_rc, step, profile):
    """lib17.slab, given the outline as a signed distance (in pixels, positive inside) instead of a mask, so
    the outline can lie between pixels. Front at +h, back at -h, joined at the outline."""
    step = step / L._lin()
    gy, gx = np.gradient(sdf)
    H, W = sdf.shape
    rr = np.arange(0, H - 1, step); cc = np.arange(0, W - 1, step)
    R, C = np.meshgrid(rr, cc, indexing="ij")
    s = L.bilinear(sdf, C.ravel(), R.ravel()).reshape(R.shape)
    inside = s > 0
    cin = inside[:-1, :-1] | inside[1:, :-1] | inside[:-1, 1:] | inside[1:, 1:]
    used = np.zeros_like(inside)
    used[:-1, :-1] |= cin; used[1:, :-1] |= cin; used[:-1, 1:] |= cin; used[1:, 1:] |= cin
    idx = -np.ones(R.shape, np.int64); n = used.sum(); idx[used] = np.arange(n)
    pr, pc, ps = R[used].astype(float), C[used].astype(float), s[used]
    out = ps <= 0
    g_r = L.bilinear(gy, pc[out], pr[out]); g_c = L.bilinear(gx, pc[out], pr[out])
    gl2 = np.maximum(g_r ** 2 + g_c ** 2, 1e-6)
    r_s, c_s = pr[out].copy(), pc[out].copy()
    for _ in range(3):
        sv = L.bilinear(sdf, pc[out], pr[out]); pr[out] -= sv * g_r / gl2; pc[out] -= sv * g_c / gl2
    dr, dc = pr[out] - r_s, pc[out] - c_s; dl = np.hypot(dr, dc)
    k = np.where(dl > 1.5 * step, 1.5 * step / np.maximum(dl, 1e-9), 1.0)
    pr[out] = r_s + dr * k; pc[out] = c_s + dc * k
    x = pc + origin_rc[1]; y = -(pr + origin_rc[0])
    h = np.maximum(np.where(out, 0.0, profile(np.maximum(ps, 0), x, y, None)), 0)
    inner = ~out; ni = inner.sum()
    back_id = -np.ones(n, np.int64); back_id[inner] = n + np.arange(ni); back_id[out] = np.nonzero(out)[0]
    V = np.zeros((n + ni, 3))
    V[:n, 0] = x; V[:n, 1] = y; V[:n, 2] = h
    V[n:, 0] = x[inner]; V[n:, 1] = y[inner]; V[n:, 2] = -h[inner]
    a = idx[:-1, :-1][cin]; b = idx[:-1, 1:][cin]; c = idx[1:, :-1][cin]; d = idx[1:, 1:][cin]
    Ff = np.r_[np.c_[a, c, b], np.c_[b, c, d]]
    Fb = back_id[Ff][:, [0, 2, 1]]
    allout = out[Ff].all(1)
    F = np.r_[Ff[~allout], Fb[~allout]]
    F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    return V, F


def slab_walled(mask, origin_rc, step, profile, sdf=None):
    """(From the bearded axe's script.) Like lib17.slab, but the outline keeps the full thickness and front and
    back are joined by a straight wall: a light game mesh whose sides stay clean. profile(sd, x, y, e) -> half
    thickness. sdf: the outline as a signed distance instead of a mask (optional)."""
    if sdf is None:
        sdf = L.sdf_of_mask(mask)
    gy, gx = np.gradient(sdf)
    H, W = sdf.shape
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
    dr, dc = pr[out] - r_s, pc[out] - c_s; dl = np.hypot(dr, dc)
    k = np.where(dl > 1.5 * step, 1.5 * step / np.maximum(dl, 1e-9), 1.0)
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
    Ed = np.r_[Ff[:, [0, 1]], Ff[:, [1, 2]], Ff[:, [2, 0]]]
    key = np.sort(Ed, 1); _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    bd = Ed[cnt[inv.ravel()] == 1]
    Fw = np.r_[np.c_[bd[:, 1], bd[:, 0], bd[:, 0] + n], np.c_[bd[:, 1], bd[:, 0] + n, bd[:, 1] + n]]
    return V, np.r_[Ff, Fb, Fw]


def finish_weighted(name, title, group, parts, cam, shape, pic, scale, origin, groups, weights, rot=np.eye(3),
                    extra=None, t0=None, pre_relief=None):
    """(From the spear's script.) kit.finish_nodes, but the texture is shared out by weight (each part's charts
    are laid out as if the part were sqrt(weight) times bigger: the patterned blade gets the most texture per
    centimetre), and the colours are baked from the sculpt's un-raised surface (so sunk furrows keep their
    colour). pre_relief(parts) may change where points are painted from (as in the axe's script)."""
    t0 = t0 or time.time()
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles " + ", ".join(f"{p.name} {p.ntri:,}" for p in parts))
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    if pre_relief:
        pre_relief(parts)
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
    if extra:
        info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, name + ".json"), "w"), indent=1)
    print(str(info))
    json.dump({p.name: [int(p.ntri), int(p.game_tris)] for p in parts}, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    return info


if __name__ == "__main__":
    main()
