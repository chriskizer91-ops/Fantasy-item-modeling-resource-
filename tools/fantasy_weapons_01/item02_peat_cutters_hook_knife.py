"""02 Peat-Cutter's Hook Knife: sculpt, paint, bake.

How his picture was read (picture turned 108.2 degrees clockwise so the grip points straight down and
the blade up; the chain and lantern are read in the original picture, where the lantern hangs straight):
  blade      a fern frond curling over into a hook. Sharp only along the inside of the curve (the edge
             facing the hook's mouth, found as the empty pocket inside the blade's outline), with a
             rounded spine everywhere else. 2.3 mm thick near the tip, 4.6 mm at the base. The spiral
             fiddlehead at the blade's base stands 3.6 mm proud of each face; the fern leaves, moss and
             the fiddlehead's coil are raised from the picture's own light and dark.
  bolster    the plum, leaf-tooled socket with gold scroll edges between the blade and the collar: a thick
             rounded piece (about 1.5 cm deep), its outline read off the picture. Its top edge follows the
             gold scroll, a slanted line.
  collar     the gold ring with the plaited band, turned round the grip's centre line.
  grip       dark bark-textured wood, turned; the plum leather band with leaf tooling and the braided
             green cord wound over it are raised from the picture (cord 1.5 mm proud).
  pommel cap the curled gold cap with its plum leaf panel: outline read off the picture; a rounded piece
             for the outline and curls, and a turned cup as round as the grip where it wraps the grip's end; its lower curl is where the chain hangs.
  chain      six oval links, alternately face-on and edge-on, as painted.
  lantern    a small caged lantern turned round its own (slightly tilted) axis, as wide as the picture
             shows it row by row; the gold cage bars are raised; the green foxfire flame and the glass
             glow (their glow is read from how green and bright the picture is there).
Size (proposal): 26 cm from the blade's top to the end of the pommel cap, without the charm.
Origin: the middle of the grip is 0,0,0; the blade points up (+Y); the flat of the blade faces +Z/-Z;
the hook curls over toward +X, so its cutting edge (inside of the curve) faces +X. To get that, the
model is turned half round: his painted side faces -Z (seen from behind it is his picture).
Nodes: "blade" (blade with the fiddlehead), "hilt" (bolster, collar, grip, cap) and "charm" (chain
and lantern), whose own origin is the top of the chain where it hangs from the cap, so it can swing.
"""
import time
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "02-peat-cutters-hook-knife", "Peat-Cutter's Hook Knife"
LENGTH_M = 0.26           # proposal, without the charm
ANG, CEN, PAD = -108.2, (760, 420), 500


def main():
    t0 = time.time()
    P = kit.Pic("02-peat-cutters-hook-knife.png", angle=ANG, center=CEN, pad=PAD, thr=14, name=NAME,
                mask_fn=lambda im: make_mask(im, thr=14, hole_max=40))
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    a = np.radians(ANG); ca, sa = np.cos(a), np.sin(a); cx, cy = CEN[0] + PAD, CEN[1] + PAD

    def o2u(x, y):           # original picture (col, row) -> upright picture (col, row)
        dx, dy = np.asarray(x, float) + PAD - cx, np.asarray(y, float) + PAD - cy
        return cx + dx * ca + dy * sa, cy - dx * sa + dy * ca

    def u2o(x, y):           # upright -> original
        X, Y = np.asarray(x, float) - cx, np.asarray(y, float) - cy
        return X * ca - Y * sa - PAD + cx, X * sa + Y * ca - PAD + cy

    def o2u_V(V):            # build units in the original picture (x = col, y = -row) -> upright build units
        c2, r2 = o2u(V[:, 0], -V[:, 1])
        return np.c_[c2, -r2, V[:, 2]]
    oc, orow = u2o(cols, rows)          # every upright pixel's place in the original picture

    # ---------------- blade
    bnd = lambda c: np.interp(c, [1180, 1400], [805, 712])
    blade = kit.largest(M & (rows < bnd(cols)) & (rows < 830))
    blade_geo = kit.largest(M & (rows < 850) & (cols > 800))
    CURL_C, CURL_R = np.array([1190.0, 585.0]), 62.0
    from skimage.morphology import convex_hull_image
    pocket = convex_hull_image(blade) & ~blade
    lab, n = nd.label(pocket); sz = nd.sum(pocket, lab, range(1, n + 1))
    mouth = lab == (1 + np.argmax(sz))
    sharp = kit.outline(blade) & nd.binary_dilation(mouth, iterations=3)
    sharp &= np.hypot(cols - CURL_C[0], rows - CURL_C[1]) > CURL_R + 12
    print(f"  sharp inner edge: {sharp.sum()} px of {kit.outline(blade).sum()} px of outline")
    TIP = np.array([875.0, 345.0])
    dsh = nd.distance_transform_edt(~sharp).astype(np.float32)

    def blade_prof(sd, x, y, e):
        row = -y
        d = np.hypot(x - TIP[0], row - TIP[1])
        cap = 7.0 + 7.0 * np.clip(d / 650, 0, 1)                  # half thickness in px: 1.1 mm at the tip to 2.3 mm
        ds = L.bilinear(dsh, x, row)
        wedge = 0.4 + (cap - 0.4) * np.clip(ds / 70.0, 0, 1)
        rnd = cap * np.sqrt(np.clip(1 - (1 - np.minimum(sd, cap) / cap) ** 2, 0, 1))
        hh = np.minimum(wedge, rnd)
        rc = np.hypot(x - CURL_C[0], row - CURL_C[1])
        dome = 22.0 * np.sqrt(np.clip(1 - (rc / CURL_R) ** 2, 0, 1))  # the fiddlehead stands proud
        return (hh + dome) * (sd > 0)
    green = M & (h > 55) & (h < 110) & (s > 0.3)
    fern = nd.gaussian_filter((green & blade).astype(np.float32), 1.2)
    parts = [kit.plate("blade", blade_geo, blade_prof, 0.9, blade, 2200, [(P.det, 1.4), (fern, 1.6)])]

    # ---------------- bolster (thick rounded socket) and collar
    bol = M & (rows >= bnd(cols) - 2) & (rows <= 948) & (cols > 1120)
    bol = kit.largest(nd.binary_opening(bol, iterations=2))
    parts.append(kit.plate("bolster", bol, kit.round_prof(46.0), 0.8, bol, 500, [(P.det, 1.6)]))
    ccen, crad = kit.row_table(P, 920, 1004, colmask=(cols > 1120) & (cols < 1420), smooth_c=9, smooth_r=3)
    parts.append(kit.turned("collar", 922, 1003, ccen, crad, M & (rows >= 920) & (rows <= 1004), 320, [(P.det, 1.0)],
                            ends=(5.0, 4.0), game_theta=22))

    # ---------------- grip: base radius under the cords, cords and leather band raised
    gcen, grad = kit.row_table(P, 1000, 1560, colmask=(cols > 1150) & (cols < 1460), smooth_c=61, smooth_r=5)
    rr = np.arange(1000, 1561); base = nd.uniform_filter1d(nd.minimum_filter1d(grad(rr), 121), 61) - 2.0
    base = np.maximum(base, 82.0)
    grad2 = lambda row: np.interp(row, rr, base)
    # ---------------- pommel cap (read in the original picture: right of its gold rim)
    xb = lambda y: np.interp(y, [40, 70, 95, 110, 125, 150, 190, 240, 275, 300],
                             [1280, 1283, 1300, 1335, 1355, 1362, 1338, 1313, 1292, 1280])
    chain_o = np.array([[1358.0, 425.0], [1402.0, 232.0]])     # chain line, bottom to top (original picture)
    def near_chain(x, y, r):
        p0, p1 = chain_o; d = p1 - p0; t = np.clip(((x - p0[0]) * d[0] + (y - p0[1]) * d[1]) / (d @ d), 0, 1)
        return np.hypot(x - p0[0] - t * d[0], y - p0[1] - t * d[1]) < r
    capm = M & (oc > xb(orow)) & (orow < 300) & (oc > 1270) & ~(near_chain(oc, orow, 24) & (orow > 236))
    capm = kit.largest(nd.binary_opening(capm, iterations=2))
    parts.append(kit.plate("pommel_cap", capm, kit.round_prof(92.0), 0.8, capm, 600, [(P.det, 1.6)]))
    # the cap is a cup round the grip's end: a turned core as round as the grip, closing at the bottom
    RG = float(grad2(1560)) + 5.0; GC = float(gcen(1560))
    parts.append(kit.turned("cap_cup", 1540, 1690, lambda row: np.full_like(np.asarray(row, float), GC),
                            lambda row: np.full_like(np.asarray(row, float), RG), capm, 400, [(P.det, 1.2)],
                            ends=(3.0, 75.0), step=0.6, n_theta=256, game_theta=18))

    gripreg = M & (rows >= 1000) & (rows <= 1560) & ~capm & (cols > 1150)
    cord = nd.gaussian_filter((gripreg & green).astype(np.float32), 1.5)
    plum = nd.gaussian_filter((gripreg & ((h > 300) | (h < 15)) & (s > 0.3) & ~green).astype(np.float32), 1.5)
    parts.append(kit.turned("grip", 1000, 1560, gcen, grad2, gripreg, 1400, [(P.det, 2.0), (cord, 9.0), (plum, 3.0)],
                            ends=(0.0, 8.0), step=0.7, n_theta=320, game_theta=18))

    # ---------------- chain (original picture frame, then turned upright)
    charm_names = []
    ys = np.linspace(418, 245, 6); xs = np.interp(ys, [245, 418], [1400, 1360])
    dirv = np.array([1400 - 1360, -(245 - 418)], float); dirv /= np.linalg.norm(dirv)   # up the chain (x, y-up)
    for k, (lx, ly) in enumerate(zip(xs, ys)):
        th = np.linspace(0, 2 * np.pi, 240, endpoint=False)
        Lh, Wh, RT = 17.0, 10.5, 4.2                       # half length, half width (to the wire's middle), wire radius
        st = np.clip(np.cos(th) * 1.25, -1, 1)
        loc = np.c_[np.sin(th) * Wh, st * Lh]                # oval in (across, along)
        along = np.r_[dirv, 0.0]; across = np.r_[-dirv[1], dirv[0], 0.0] if k % 2 == 0 else np.array([0, 0, 1.0])
        cen3 = np.array([lx, -ly, 0.0])
        path = cen3 + loc[:, :1] * across + loc[:, 1:2] * along
        V, F = L.tube(path, RT, n_around=32, closed=True)
        V = o2u_V(V)
        c2, r2 = o2u(lx, ly)
        reg = M & (np.hypot(cols - c2, rows - r2) < 24)
        p = L.Part(f"chain{k}", V, F, fill="nearest", region=reg, budget=120, relief=[(P.det, 0.6)],
                   game=lambda path=path: (o2u_V(L.tube(path[::20], RT, n_around=5, closed=True)[0]),
                                           L.tube(path[::20], RT, n_around=5, closed=True)[1]))
        parts.append(p); charm_names.append(p.name)

    # ---------------- lantern (original frame: it hangs straight down there)
    img0, m0 = P.img0, P.m0
    lr = np.arange(436, 718)
    ext = []
    for r in lr:
        xs_ = np.nonzero(m0[r, 1255:1440])[0] + 1255
        ext.append((xs_.min(), xs_.max()) if len(xs_) else (1340, 1340))
    ext = nd.uniform_filter1d(np.array(ext, float), 3, axis=0)
    lc_fit = np.polyfit(lr[30:260], (ext[30:260, 0] + ext[30:260, 1]) / 2, 1)
    lcen = lambda row: np.polyval(lc_fit, row)
    lrad = lambda row: np.interp(row, lr, (ext[:, 1] - ext[:, 0]) / 2)
    print(f"  lantern axis leans {np.degrees(np.arctan(lc_fit[0])):.1f} degrees in the picture")
    def lradius(S, T):
        row = -S
        r = lrad(row)
        r = r - 3.0 * (1 - np.sqrt(np.clip(1 - (np.clip(row - 712, 0, 3) / 3) ** 2, 0, 1)))
        return np.maximum(r, 0.4)
    def lmake(rw, nt):
        V, F = L.revolve(-rw, lradius, np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=nt)
        V[:, 0] += lcen(-V[:, 1])
        return o2u_V(V), F
    Vl, Fl = lmake(np.arange(437, 716, 0.45), 360)
    lreg_o = np.zeros_like(m0); lreg_o[437:718, 1255:1440] = m0[437:718, 1255:1440]
    lreg = M & (orow >= 437) & (orow <= 718) & (oc > 1255) & (oc < 1440)
    ax0 = np.array([lcen(576.0), -576.0, 0.0]); ax1 = np.array([lcen(676.0), -676.0, 0.0])
    a0, a1 = o2u_V(ax0[None])[0], o2u_V(ax1[None])[0]
    gold = M & (h > 22) & (h < 55) & (s > 0.4) & (v > 0.35)
    goldm = nd.gaussian_filter((gold & lreg).astype(np.float32), 1.0)
    lan = L.Part("lantern", Vl, Fl, fill="rot", axis=(a0, L.normalize(a1 - a0)), region=lreg, budget=900,
                 relief=[(P.det, 1.2), (goldm, 3.0)], game=lambda: lmake(np.linspace(437, 715, 26), 18))
    parts.append(lan); charm_names.append("lantern")

    def glow(parts):        # the flame and the glass glow: how green (and bright) the painted colour is
        for p in parts:
            if p.name == "lantern":
                C = p.C.astype(np.float32)
                g = C[:, 1] - np.maximum(C[:, 0], C[:, 2])
                p.emissive = np.clip((g - 6) / 55, 0, 1) * np.clip((C[:, 1] - 45) / 110, 0, 1)
                print(f"  lantern glow: {np.mean(p.emissive > 0.3) * 100:.0f}% of its surface glows")

    # ---------------- blade centre curve (for effects): middle of the blade from its base to the tip
    from skimage.morphology import skeletonize
    core = blade & ~(np.hypot(cols - CURL_C[0], rows - CURL_C[1]) < CURL_R + 25)
    sk = skeletonize(kit.largest(core))
    sr, sc = np.nonzero(sk); idx = -np.ones(sk.shape, np.int64); idx[sr, sc] = np.arange(len(sr))
    E = []
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr or dc:
                r2, c2 = sr + dr, sc + dc; ok = idx[r2, c2] >= 0
                E.append(np.c_[idx[sr[ok], sc[ok]], idx[r2[ok], c2[ok]], np.full(ok.sum(), np.hypot(dr, dc))])
    E = np.concatenate(E); G = coo_matrix((E[:, 2], (E[:, 0].astype(int), E[:, 1].astype(int))), shape=(len(sr),) * 2)
    BASE_ROW = float(bnd(gcen(1000)))
    i0 = np.argmin(np.hypot(sc - gcen(1000), sr - BASE_ROW)); i1 = np.argmin(np.hypot(sc - TIP[0], sr - TIP[1]))
    _, pred = dijkstra(G, indices=i0, return_predecessors=True)
    chainp = [i1]
    while chainp[-1] != i0 and pred[chainp[-1]] >= 0:
        chainp.append(pred[chainp[-1]])
    curve = np.c_[sc[chainp[::-1]], sr[chainp[::-1]]].astype(float)
    curve = np.r_[[[gcen(1000), BASE_ROW]], curve, [TIP]]
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(curve, axis=0).T))]
    pick = np.interp(np.linspace(0, seg[-1], 16), seg, np.arange(len(curve)))
    curve16 = np.c_[np.interp(pick, np.arange(len(curve)), curve[:, 0]), np.interp(pick, np.arange(len(curve)), curve[:, 1])]

    # ---------------- save
    scale = LENGTH_M / (P.bottom - P.top)
    grip_row = (1000 + 1520) / 2
    gr = np.arange(1010, 1480); gslope = np.polyfit(gr, gcen(gr), 1)[0]
    lean = -np.arctan(gslope)                    # the painted grip leans this much; the model is turned upright
    FLIP = np.diag([-1.0, 1.0, -1.0])            # half turn round Y: the hook curls toward +X
    ROT = FLIP @ np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    origin = np.array([float(gcen(grip_row)), -grip_row, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    pc, prw = o2u(1402.0, 232.0)
    pivot = np.array([pc, -prw, 0.0])
    base_b = np.array([gcen(1000), -BASE_ROW, 0.0]); tip_b = np.array([TIP[0], -TIP[1], 0.0])
    top_row = float(P.top)
    extra = dict(pic_view=dict(roll=round(float(-ANG - np.degrees(lean)) * -1, 3), back=1),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_curve_m=[w(np.array([c, -r, 0.0])) for c, r in curve16],
                 blade_curve_length_m=round(float(seg[-1] * scale), 4),
                 blade_half_width_base_m=round(float(crad(1000) * 0 + (np.ptp(np.nonzero(blade[int(BASE_ROW) - 6])[0]) / 2) * scale), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=round(float((1520 - 1000) * scale), 4),
                 charm_pivot=w(pivot),
                 charm_rest_direction=[round(float(x), 3) for x in L.normalize(np.asarray(w(a0)) - np.asarray(w(pivot)))],
                 blade_top=w(np.array([float(cols[int(top_row)][M[int(top_row)]].mean()), -top_row, 0.0])))
    kit.finish_nodes(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin, rot=ROT,
                     groups={"blade": ["blade"], "charm": charm_names, "hilt": None}, pivots={"charm": pivot},
                     t0=t0, extra=extra, post=glow)


if __name__ == "__main__":
    main()
