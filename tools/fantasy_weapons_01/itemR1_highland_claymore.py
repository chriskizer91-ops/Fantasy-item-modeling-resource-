"""R1 The Highland Claymore: sculpt, paint, bake.

How his picture was read (picture turned 123.5 degrees so the blade points straight up):
  blade        a long straight double-edged blade, sharp on both sides, a low ridge down the middle,
               7.4 mm thick at the hilt thinning to 2.4 mm near the point. Its outline is made exactly
               symmetric round a straight centre line fitted to the picture, with the width read row by
               row, so it stays straight. A short fuller (a shallow groove, about 20 cm) runs up the
               middle from the hilt and ends in a point. The hammered surface is raised from the
               picture's own light and dark.
  langets      the two iron strips with rounded tops that run 9 cm down onto the blade, either side of
               the fuller, each with two brass rivets. The picture shows one face; the back face gets
               the same two strips and rivets.
  rain guard   the red-brown leather cuff at the blade's base, flaring toward the guard; flattened to
               about 0.42 of its width, as a cuff round a flat blade would be.
  quillons     one iron bar across the hilt, sloping toward the blade on both sides, about 1.1 cm thick,
               the outline read straight off the picture (the left arm is painted higher than the right,
               and is kept that way).
  quatrefoils  each arm ends in four round iron rings (rings 2.2 cm across, 3 mm thick iron) round a
               small centre boss. The ring openings are left open.
  block, ferrules, grip   turned round the grip's centre line, as wide as the picture shows each row.
               The twisted iron wire wound round the dark leather grip is raised from the picture.
  pommel       a wheel pommel facing the viewer: 7.4 cm across, 2.3 cm thick, with a raised ring and a
               round centre boss. The picture shows it seen a little from above, so the ring and boss are
               painted from where the picture shows them (a few px lower-left) and the edge copies the
               rim of the face.
Size (proposal): 140 cm from the point to the pommel.
Origin: the middle of the grip (between the hands) is 0,0,0; the blade points up (+Y), the flat of the
blade faces +Z, the edges face +X and -X.
"""
import time
import numpy as np
from scipy import ndimage as nd
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "r1-the-highland-claymore", "The Highland Claymore"
LENGTH_M = 1.40          # proposal


def ring_mask(img):
    """The usual cut-out, but the eight ring openings of the two quatrefoils stay open. (Only those:
    other small dark gaps, like the seams beside the langets, are filled as usual.)"""
    full = make_mask(img, thr=8)
    holes = full & ~make_mask(img, thr=8, hole_max=20)
    lab, n = nd.label(holes)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    near = (np.hypot(xx - 608, yy - 162) < 45) | (np.hypot(xx - 310, yy - 515) < 45)   # the two quatrefoils
    keep = np.unique(lab[near & holes])
    return full & ~np.isin(lab, keep[keep > 0])


def main():
    t0 = time.time()
    P = kit.Pic("r1-the-highland-claymore.png", angle=123.5, center=(760, 520), pad=520, thr=14, name=NAME,
                mask_fn=ring_mask)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    TOP = P.top
    GUARD_TOP = 1376.0        # top of the rain guard: where the bare blade starts
    BLADE_END = 1456.0        # the blade carries on hidden inside the rain guard to here

    # ---- blade: straight centre line fitted to the picture, width row by row
    cen_b, rad_b = kit.row_table(P, TOP, GUARD_TOP, colmask=(cols > 1228) & (cols < 1342), smooth_c=1, smooth_r=9)
    rr = np.arange(TOP + 60, GUARD_TOP - 10)
    a, b = np.polyfit(rr, cen_b(rr), 1)
    dev = np.abs(cen_b(rr) - (a * rr + b)).max()
    print(f"  blade centre line: {a:.5f} px per row, largest wobble in the picture {dev:.1f} px")
    cline = lambda row: a * row + b
    def hw(row):
        return np.where(row < GUARD_TOP, rad_b(np.minimum(row, GUARD_TOP)), rad_b(GUARD_TOP))
    blade_geo = (np.abs(cols - cline(rows)) <= hw(rows)) & (rows >= TOP) & (rows <= BLADE_END)
    blade_paint = blade_geo & M & (rows < GUARD_TOP)
    CAP0, CAP1, EDGE = 4.6, 1.5, 0.3
    cap = lambda row: CAP1 + (CAP0 - CAP1) * np.clip((row - TOP) / (GUARD_TOP - TOP), 0, 1)
    F_END, F_FULL, F_W, F_D = 1134.0, 1185.0, 9.0, 1.4      # fuller: tip end row, full-width row, half width, depth

    def blade_prof(sd, x, y, e):
        row = -y
        hwr = np.maximum(hw(row), 1.0); c = cap(row)
        t = np.clip(sd / hwr, 0, 1)
        lens = EDGE + (c - EDGE) * (t * (2 - t)) ** 0.85
        flat = EDGE + (c - EDGE) * np.sqrt(np.clip(sd / 3.0, 0, 1))      # flat under the langets
        bw = np.clip((row - 1262) / 14, 0, 1)
        hh = lens * (1 - bw) + flat * bw
        gw = F_W * np.sqrt(np.clip((row - F_END) / (F_FULL - F_END), 0, 1))
        dx = x - cline(row)
        groove = F_D * (gw / F_W) * np.sqrt(np.clip(1 - (dx / np.maximum(gw, 1e-3)) ** 2, 0, 1))
        return np.maximum(hh - groove, 0.2) * (sd > 0)
    parts = [kit.plate("blade", blade_geo, blade_prof, 0.55, blade_paint, 1800, [(P.det, 0.25)])]

    # ---- langets and rivets (both faces)
    def rrect(c0, c1, r0, r1, rad):
        cx = np.clip(cols, c0 + rad, c1 - rad); cy = np.clip(rows, r0 + rad, r1 - rad)
        return np.hypot(cols - cx, rows - cy) <= rad
    lang = [rrect(1249.0, 1271.5, 1274.5, 1402, 6.0), rrect(1293.0, 1317.5, 1277.5, 1402, 6.0)]
    LZ = CAP0 + 1.0
    for i, lm in enumerate(lang):
        for side, sg in (("front", 1), ("back", -1)):
            parts.append(kit.plate(f"langet{i}_{side}", lm, kit.round_prof(1.3), 0.5, lm & M, 120, [(P.det, 0.35)], z0=sg * LZ))
    for k, (rx, ry) in enumerate([(1259.5, 1294.0), (1305.0, 1297.5), (1260.0, 1361.0), (1305.5, 1366.0)]):
        for side, sg in (("front", 1), ("back", -1)):
            c = [rx, -ry, sg * (LZ + 1.0)]
            Vr, Fr = L.ellipsoid(c, [5.6, 5.6, 2.6], n=96)
            parts.append(L.Part(f"rivet{k}_{side}", Vr, Fr, fill="nearest", region=M & (np.hypot(cols - rx, rows - ry) < 5.5),
                                budget=48, game=lambda c=c: L.ellipsoid(c, [5.6, 5.6, 2.6], n=8)))

    # ---- rain guard: leather cuff, widths read off the picture (the quillon passes behind its lower half)
    rg_rows = np.array([1372, 1390, 1400, 1420, 1440, 1458.0])
    rg_l = np.array([1226, 1228, 1232, 1241, 1245, 1248.0]); rg_r = np.array([1351, 1352, 1349, 1336, 1327, 1322.0])
    rg_c = lambda row: np.interp(row, rg_rows, (rg_l + rg_r) / 2)
    rg_h = lambda row: np.interp(row, rg_rows, (rg_r - rg_l) / 2)
    rg_reg = (np.abs(cols - rg_c(rows)) <= rg_h(rows)) & (rows >= 1372) & (rows <= 1458) & M
    parts.append(kit.turned("rain_guard", 1372, 1458, rg_c, rg_h, rg_reg, 380, [(P.det, 1.0)], ends=(5.0, 3.0),
                            squash=0.42, game_theta=18))

    # ---- quatrefoils: four open rings round a centre boss, at the end of each arm
    rings = {"left": [(1074.9, 1349.4), (1049.8, 1350.6), (1078.9, 1375.2), (1055.0, 1377.2)],
             "right": [(1517.7, 1399.5), (1542.6, 1413.1), (1504.1, 1422.2), (1529.9, 1435.9)]}
    RC, RT = 13.4, 3.85
    ringdisc = np.zeros_like(M)
    for side, cs in rings.items():
        for j, (rx, ry) in enumerate(cs):
            ringdisc |= np.hypot(cols - rx, rows - ry) < RC + RT - 0.5
            th = np.linspace(0, 2 * np.pi, 480, endpoint=False)
            path = np.c_[rx + RC * np.cos(th), -ry + RC * np.sin(th), np.zeros_like(th)]
            Vt, Ft = L.tube(path, RT, n_around=48, closed=True)
            reg = M & (np.abs(np.hypot(cols - rx, rows - ry) - RC) < RT + 1.5)
            p = L.Part(f"ring_{side}{j}", Vt, Ft, fill="map", region=reg, budget=240, relief=[(P.det, 0.3)],
                       game=lambda path=path: L.tube(path[::24], RT, n_around=6, closed=True))
            p.mapfn = lambda Q: np.c_[Q[:, 0], Q[:, 1], np.abs(Q[:, 2])]
            parts.append(p)
        bx, by = np.mean(cs, 0)
        c = [bx, -by, 0.0]
        Vb, Fb = L.ellipsoid(c, [6.0, 6.0, 4.6], n=160)
        parts.append(L.Part(f"boss_{side}", Vb, Fb, fill="nearest", region=M & (np.hypot(cols - bx, rows - by) < 6),
                            budget=60, game=lambda c=c: L.ellipsoid(c, [6.0, 6.0, 4.6], n=10)))

    # ---- quillon bar: everything of the cross between the rings, read off the picture
    guard = M & (rows >= 1328) & (rows <= 1484) & ~ringdisc
    guard &= ~((rows < GUARD_TOP + 2) & (cols > 1236) & (cols < 1340))
    guard &= ~((np.abs(cols - rg_c(rows)) <= rg_h(rows) - 4) & (rows < 1446))
    guard = nd.binary_opening(guard, iterations=1)
    lab, n = nd.label(guard); sz = nd.sum(guard, lab, range(1, n + 1))
    keep = 1 + np.nonzero(sz > 400)[0]
    guard = np.isin(lab, keep)
    print(f"  quillon bar: {len(keep)} piece(s), {guard.sum()} px")
    parts.append(kit.plate("quillons", guard, kit.round_prof(7.0), 0.45, guard, 900, [(P.det, 0.5)]))

    # ---- turned parts round the grip's centre line
    cen_g, rad_g = kit.row_table(P, 1446, 1822, colmask=(cols > 1240) & (cols < 1334))
    blk_c = lambda row: np.full_like(np.asarray(row, float), 1286.5); blk_h = lambda row: np.full_like(np.asarray(row, float), 37.5)
    parts.append(kit.turned("block", 1448, 1483, blk_c, blk_h, M & (rows >= 1448) & (rows <= 1483) & (np.abs(cols - 1286.5) < 38),
                            300, [(P.det, 0.8)], ends=(4.0, 4.0), squash=0.5, game_theta=20))
    fer_c = lambda row: np.full_like(np.asarray(row, float), 1290.0); fer_h = lambda row: np.full_like(np.asarray(row, float), 33.0)
    parts.append(kit.turned("ferrule", 1480, 1498, fer_c, fer_h, M & (rows >= 1480) & (rows <= 1498), 200, [(P.det, 0.8)],
                            ends=(2.5, 2.5), game_theta=20))
    grip_reg = M & (rows >= 1494) & (rows <= 1822) & (cols > 1250) & (cols < 1325)
    lv = nd.gaussian_filter(v, 1.0) - nd.gaussian_filter(v, 6.0)
    wire = grip_reg & (lv > 0.05) & (s < 0.45) & (rows < 1788)
    wire = nd.gaussian_filter(nd.binary_opening(wire).astype(np.float32), 1.0)
    print(f"  wire found on {(wire > 0.5).sum()} px of the grip")
    parts.append(kit.turned("grip", 1496, 1790, cen_g, rad_g, grip_reg, 1000, [(P.det, 0.9), (wire, 2.2)],
                            ends=(0.0, 0.0), game_theta=16, n_theta=320))
    pf_c = lambda row: np.full_like(np.asarray(row, float), 1285.0); pf_h = lambda row: np.full_like(np.asarray(row, float), 18.3)
    parts.append(kit.turned("pommel_ferrule", 1788, 1821, pf_c, pf_h, grip_reg & (rows >= 1788) & (rows <= 1821)
                            & (np.abs(cols - 1285) < 19), 200, [(P.det, 0.8)], ends=(1.5, 0.0), game_theta=16))
    # ---- wheel pommel: turned round an axis pointing at the viewer. Read at 6x zoom: the painted face is
    # 46.6 x 42.9 px round (1282.5, 1864.6) (seen a little from above); the raised ring (r 25.5) and the
    # boss (r 16) are painted a little lower-left of that, as raised parts look in a tilted view; the
    # wheel's edge shows as a 10 px band, which makes it about 28 px (2.3 cm) thick.
    O = np.array([1282.5, -1864.6, 0.0]); RW, ZF = 46.0, 14.0
    IN_C = np.array([1279.6, -1868.5])
    def zprof(r):
        dome = ZF + 3.5 + 7.0 * np.sqrt(np.clip(1 - (r / 16.0) ** 2, 0, 1))
        ring = ZF + 3.5 * np.sqrt(np.clip(1 - ((r - 22.0) / 5.0) ** 2, 0, 1))
        face = np.where(r < 41, ZF, ZF - 5 + np.sqrt(np.clip(25 - (r - 41) ** 2, 0, 25)))
        return np.maximum.reduce([np.where(r < 16.0, dome, 0), np.where(np.abs(r - 22.0) < 5, ring, 0), face])
    def wheel(rf, nside, nt):
        zf = zprof(rf)
        side = np.linspace(ZF - 5, -(ZF - 5), nside)[1:-1]
        rt = np.r_[rf, np.full_like(side, RW), rf[::-1]]
        yt = np.r_[zf, side, -zf[::-1]]
        return L.lathe(rt, yt, None, O, axis=(0, 0, 1), ref=(1, 0, 0), n_theta=nt)
    Vp, Fp = wheel(np.linspace(0, RW - 0.001, 210), 32, 480)
    RF_GAME = np.array([0, 8, 13, 16, 17.5, 22, 26.5, 28, 41, 44.5, RW - 0.001])

    def squeeze(Q):      # where on the picture a pommel point is painted
        d = Q[:, :2] - O[:2]; r = np.hypot(d[:, 0], d[:, 1])
        k = np.clip((r - 28) / 6, 0, 1)[:, None]              # 0 on the ring and boss, 1 on the outer face
        inner = IN_C + d * (25.5 / 27.0)
        outer = O[:2] + d * np.array([1.0, 42.9 / 46.6]) * (46.6 / RW)
        return np.c_[inner * (1 - k) + outer * k, Q[:, 2]]
    pom = L.Part("pommel", Vp, Fp, fill="map", region=M & (rows > 1819), budget=700, relief=[(P.det, 0.9)],
                 game=lambda: wheel(RF_GAME, 4, 24))
    pom.squeeze = squeeze
    def pmap(Q):
        Q2 = np.c_[Q[:, 0], Q[:, 1], np.maximum(np.abs(Q[:, 2]), ZF)]
        d = Q2[:, :2] - O[:2]; r = np.hypot(d[:, 0], d[:, 1])
        sc = np.where(r > RW - 5, (RW - 5) / np.maximum(r, 1e-6), 1.0)      # the edge copies the rim of the face
        Q2[:, :2] = O[:2] + d * sc[:, None]
        return squeeze(Q2)
    pom.mapfn = pmap
    parts.append(pom)

    # ---- save, with the blade as its own node
    scale = LENGTH_M / (P.bottom - P.top)
    grip_row = (1496 + 1790) / 2
    origin = np.array([float(cen_g(grip_row)), -grip_row, 0.0])
    base_b = np.array([cline(GUARD_TOP), -GUARD_TOP, 0.0]); tip_b = np.array([cline(TOP), -float(TOP), 0.0])
    # the picture's blade leans 0.42 degrees; the finished model is turned that much so the blade is
    # exactly upright (the hilt coordinates above stay as read from the picture)
    lean = -np.arctan(a)
    ROT = np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    extra = dict(pic_view=dict(roll=round(123.5 + float(np.degrees(lean)), 3)),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_half_width_base_m=round(float(hw(GUARD_TOP - 1) * scale), 4),
                 blade_thickness_base_m=round(float(2 * CAP0 * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 grip_length_m=round(float((1790 - 1496) * scale), 4),
                 langet_end_m=w(np.array([cline(1275.0), -1275.0, 0.0])))
    kit.finish_nodes(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin, rot=ROT,
                     groups={"blade": ["blade"], "hilt": None}, t0=t0, extra=extra)


if __name__ == "__main__":
    main()
