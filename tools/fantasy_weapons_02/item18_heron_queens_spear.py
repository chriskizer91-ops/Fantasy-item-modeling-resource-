"""18 The Heron Queen's Spear: sculpt, paint, bake.

How his picture was read (picture turned 41.96 degrees clockwise so the point is straight up; in the
turned picture the spear is 1,717 px long from the point to the end of the butt spike):
  head         a long leaf-shaped point of pearly steel, double-edged, with a middle ridge (a flat
               diamond section, 1.5 cm thick at its base, thin at the edges). Its outline is taken
               exactly as painted, including the two back-swept barbs at its base: the left one is a
               short corner with a crescent curve under it, the right one a longer hook with a notch
               (black background) between it and the socket. The pink, blue and gold sheen is paint
               from the picture, not light (nothing glows, so there is no glow map).
  acanthus     the gold leaf fitting that climbs the base of the blade: raised from the picture's gold
               on the blade and on the socket neck.
  socket       the engraved silver neck under the blade, turned, widening down to the gold collar
               (two gold rings with an engraved band between them).
  pearls       twelve round pearls (2 cm across) round the bottom of the collar: the six painted ones
               fit a ring 9 cm across exactly, 30 degrees apart; the six at the back copy them.
  head angle   the painted head leans 2.1 degrees off the shaft's line and sits 1 cm to its right at
               the collar (a quirk of the painting). The head (blade, socket, collar, pearls) is built
               as painted, painted from the picture, then turned and moved onto the shaft's line so
               the spear is straight.
  feathers     the ruff of long white heron feathers tied under the pearls. Built as one thin feather
               skirt (3.6 mm thick, rounded edges) round the shaft, hanging from the binding: wide to
               the sides as painted, a little shallower front to back (three quarters of its width),
               closing in to the binding at the top. Every point of the skirt seen in the picture takes
               the picture's outline, so the see-through gaps between the feather tips, and between the
               feathers and the shaft, stay open (the outline is read with a tighter threshold, so the
               painted glow round the tips is not filled in). The back half copies the front half.
               The barbs and quills are raised from the picture's light and dark. It is the "charm"
               node, with its origin at the binding where the feathers are tied.
  binding      the small gold leaves under the pearls: a short turned gold cone.
  shaft        pale silver-grey wood, 4.2 cm thick (as painted), one turned piece from the binding to
               the ferrule. The thin teal cord that crosses it in open X's (three stretches) is raised
               4 mm from the picture's teal; the wood grain from its light and dark.
  wraps, bands from the top: plum braided leather wrap under the feathers, a gold leaf-tooled band, an
               engraved silver band, (cords), engraved silver band, (cords), engraved silver band,
               (bare shaft, cords), tight teal cord whipping, gold band, the long plum diamond-braided
               grip, the gold leaf-tooled ferrule. Each turned, as wide as the picture shows it row by
               row; the braid, whipping and tooling are raised from the picture.
  butt spike   plain steel, four-sided (one edge toward the viewer, as the light and dark faces show),
               widths read row by row.
Size (proposal): 200 cm from the point to the tip of the butt spike.
Grip point (proposal): the middle of the corded stretch between the second and third silver bands,
54% of the way down from the point: the middle of the shaft, where a spear this long is carried, on a
stretch the painting frames with two bands and gives a cord for grip. (The plum braided grip near the
butt is where the back hand goes for a two-handed thrust.)
Origin: the grip point is 0,0,0; the point is up (+Y); the flat of the blade faces +Z (his painted
side), the edges face +X and -X.
Nodes: "blade" (the pearly head down to the gold socket), "charm" (the feathers, origin at the binding),
"hilt" (everything else).
"""
import os, time, json
import numpy as np
from scipy import ndimage as nd
import kit, lib17 as L

NAME, TITLE = "18-the-heron-queens-spear", "The Heron Queen's Spear"
LENGTH_M = 2.00          # proposal: point to butt-spike tip
ANG, CEN, PAD = -41.96, (591.5, 646.0), 400
SCR = "/home/claude/work/fw02/18-the-heron-queens-spear"


def const(v):
    return lambda row: np.full_like(np.asarray(row, float), float(v))


def inset_paint(p, cen, rad, inset):
    """A turned part takes its paint from a little inside the picture's outline (the outermost few pixels
    are the painting's rim light and dark edge): a point at angle phi round the part copies the picture
    at (radius - inset) * sin(phi) from the centre line instead of radius * sin(phi)."""
    def sq(Q):
        row = -Q[:, 1]; c = cen(row); r = np.maximum(rad(row), 1.0)
        k = np.clip((r - inset) / r, 0.4, 1.0)
        return np.c_[c + k * (Q[:, 0] - c), Q[:, 1], Q[:, 2]]
    p.squeeze = sq
    return p


def turned_ph(name, r0, r1, cen, rad, region, budget, relief, sides=4, phase=np.pi / 4, n_theta=256, step=0.4,
              game_theta=12, ends=(2.0, 0.0)):
    """kit.turned with an n-sided section turned so a corner (not a flat) faces the viewer."""
    rws = np.arange(r0, r1 + step, step)
    k = 2 * np.pi / sides
    def radius(S, T):
        row = -S
        r = rad(row)
        ea, eb = ends
        if ea:
            r = r - ea * (1 - np.sqrt(np.clip(1 - (np.clip((r0 + ea) - row, 0, ea) / ea) ** 2, 0, 1)))
        Tp = T + phase
        r = r * np.cos(k / 2) / np.cos(((Tp + k / 2) % k) - k / 2)
        return np.maximum(r, 0.3)
    def make(rw, nt):
        V, F = L.revolve(-rw, radius, np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=nt)
        V[:, 0] += cen(-V[:, 1])
        return V, F
    V, F = make(rws, n_theta)
    gr = np.linspace(r0, r1, max(3, int(budget / (2 * game_theta))))
    return L.Part(name, V, F, fill="rot", axis=(np.array([float(cen((r0 + r1) / 2)), 0, 0]), np.array([0, 1.0, 0])),
                  region=region, budget=budget, relief=relief, game=lambda: make(gr, game_theta))


def feather_skirt(name, fmask, cs, rows, aL, aR, bfn, half, dphi, step, region, budget, relief):
    """A thin skirt round the shaft line cs(row): at each row an ellipse, aL / aR wide to the left /
    right (blended round the front), bfn deep. A picture point dx to the side of the shaft line maps to
    the angle phi on the front half where a(phi) sin(phi) = dx; the back half (phi past 90 degrees)
    copies the front half. Only the angles whose picture pixel is feather are kept, so every gap in
    the painted outline stays open. half: half thickness (px)."""
    r0, r1 = int(rows[0]), int(rows[1])
    phis = np.arange(-np.pi / 2, 1.5 * np.pi, dphi)
    rr = np.arange(r0, r1 + 1)
    PH, RW = np.meshgrid(phis, rr)
    a = lambda row, ph: aL(row) + (aR(row) - aL(row)) * (1 + np.sin(ph)) / 2
    dx = a(RW, PH) * np.sin(PH)
    H, W = fmask.shape
    cc = np.clip(np.round(cs(RW) + dx).astype(int), 0, W - 1)
    grid = fmask[RW, cc]
    def prof(sd, x, y, e):
        return half * np.sqrt(np.clip(1 - (1 - np.minimum(sd, 2.5) / 2.5) ** 2, 0, 1))
    def bend(V):          # grid col x -> angle, y = -row, z = thickness offset along the skirt's normal
        ph = -np.pi / 2 + V[:, 0] * dphi
        row = -V[:, 1]
        A = a(row, ph); B = bfn(row)
        nx, nz = B * np.sin(ph), A * np.cos(ph)
        nn = np.maximum(np.hypot(nx, nz), 1e-6)
        X = cs(row) + A * np.sin(ph) + V[:, 2] * nx / nn
        Z = B * np.cos(ph) + V[:, 2] * nz / nn
        return np.c_[X, V[:, 1], Z]
    V, F = L.slab(grid, (r0, 0), step, prof)
    V = bend(V)
    print(f"  feather skirt: {grid.sum():,} grid points kept of {grid.size:,}")

    def game():
        # the game feathers: the skirt's middle sheet thinned on its own, then a front and a back copy
        # (each with its own surface direction, so thin edges never shade black)
        Vm, Fm = L.slab(grid, (r0, 0), 1.0, lambda sd, x, y, e: np.zeros_like(sd))
        Fm = Fm[:len(Fm) // 2]
        used = np.unique(Fm); remap = -np.ones(len(Vm), np.int64); remap[used] = np.arange(len(used))
        Vm, Fm = bend(Vm[used]), remap[Fm]
        Vm, Fm = L.simplify(Vm, Fm, budget // 2)
        Nm = L.vertex_normals(Vm, Fm)
        d = half * 0.8
        return np.r_[Vm + Nm * d, Vm - Nm * d], np.r_[Fm, Fm[:, [0, 2, 1]] + len(Vm)]
    return L.Part(name, V, F, fill="through", region=region, budget=budget, relief=relief, game=game)


def finish_weighted(name, title, group, parts, cam, shape, pic, scale, origin, groups, weights, rot=np.eye(3),
                    pivots=None, extra=None, t0=None, post=None):
    """kit.finish_nodes, but the texture is shared out by weight: each part's charts are laid out as if
    the part were sqrt(weight) times bigger, so the head, collar, pearls and feathers get more texture
    pixels per centimetre and the long plain shaft fewer; and colours are baked from the sculpt's un-raised
    surface (see below)."""
    t0 = t0 or time.time()
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)
    L.colours(parts, pic)
    # the relief (cords, braids, grain) is kept as the sculpt's surface direction, but the bake looks the
    # sculpt up at its un-raised place: otherwise a texel on the thin game cylinder finds the wood beside a
    # raised cord before the cord itself, and the cord's colour is lost
    for p, v0 in zip(parts, V0):
        p.V = v0
    if post:
        post(parts)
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
    taken = set(n for v in groups.values() if v for n in v)
    gidx = {k: [names.index(n) for n in (v if v else [n for n in names if n not in taken])] for k, v in groups.items()}
    piv = {k: kit.to_world(v, origin, scale, rot) for k, v in (pivots or {}).items()}
    path = os.path.join(kit.OUTROOT, name + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, title, gidx, pivots=piv, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}
    info = dict(id=name, name=title, group=group, file=name + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    if piv:
        info["pivots_m"] = {k: [round(float(x), 4) for x in v] for k, v in piv.items()}
    if extra:
        info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, name + ".json"), "w"), indent=1)
    print(str(info))
    per = {p.name: (p.ntri, p.game_tris) for p in parts}
    json.dump(per, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    return info


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = kit.Pic("18-the-heron-queens-spear.png", angle=ANG, center=CEN, pad=PAD, thr=14, name=NAME)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    bright = P.R.max(-1).astype(np.float32)
    # a tighter outline: the painting has a soft glow round the head and feather tips
    T = nd.binary_fill_holes(M & (bright > 55))
    gold = M & (h > 25) & (h < 58) & (s > 0.35) & (v > 0.35)
    teal = M & (h > 160) & (h < 215) & (s > 0.22) & (v > 0.18)
    plum = M & ((h > 285) | (h < 12)) & (s > 0.25)

    # ---------------- lines: the shaft (straight, fitted) and the painted head's own axis
    cen_t, rad_t = kit.row_table(P, 860, 1700, colmask=T & (np.abs(cols - 991) < 30), smooth_c=1, smooth_r=3)
    rr = np.arange(870, 1690)
    sa, sb = np.polyfit(rr, cen_t(rr), 1)
    cs = lambda row: sa * np.asarray(row, float) + sb
    TIP = np.array([987.5, 190.0]); COL = np.array([1001.5, 575.0])     # painted point and collar centre
    ch = lambda row: TIP[0] + (COL[0] - TIP[0]) * (np.asarray(row, float) - TIP[1]) / (COL[1] - TIP[1])
    print(f"  shaft line leans {np.degrees(np.arctan(sa)):.2f} deg; head axis leans "
          f"{np.degrees(np.arctan((COL[0] - TIP[0]) / (COL[1] - TIP[1]))):.2f} deg in the turned picture")
    JOINT = 606.0                                  # the head is joined to the shaft here (bottom of the collar)

    parts, head = [], []
    # ---------------- blade (head frame)
    BB = 562                                        # bottom of the blade: top of the gold collar
    blade = kit.largest(T & (rows <= BB) & (rows >= 185))
    sdf = L.sdf_of_mask(blade)
    rws = np.arange(185, BB + 1)
    D = nd.uniform_filter1d(np.array([max(sdf[r][blade[r]].max(), 1.0) if blade[r].any() else 1.0 for r in rws]), 9)
    Dr = lambda row: np.interp(row, rws, D)
    cap = lambda row: 1.2 + (7.0 - 1.2) * np.clip((row - 190) / (470 - 190), 0, 1)
    EDGE = 0.35
    def blade_prof(sd, x, y, e):
        row = -y
        t = np.clip(sd / np.maximum(Dr(row), 1.0), 0, 1)
        return EDGE + (cap(row) - EDGE) * t ** 0.9
    acan = nd.gaussian_filter((gold & blade).astype(np.float32), 1.0)
    parts.append(kit.plate("blade", blade, blade_prof, 0.42, blade, 1500, [(P.det, 0.35), (acan, 1.6)]))
    head.append("blade")

    # ---------------- socket neck, collar, pearls (head frame)
    nrow = np.array([458, 470, 490, 510, 530, 550, 562, 568.0]); nrad = np.array([4, 10, 14.5, 17.5, 20.5, 24, 27, 29.0])
    nr = lambda row: np.interp(row, nrow, nrad)
    neck_reg = M & (rows >= 458) & (rows <= 568) & (np.abs(cols - ch(rows)) <= nr(rows) - 1.5)
    goldm = nd.gaussian_filter((gold & neck_reg).astype(np.float32), 1.0)
    parts.append(inset_paint(kit.turned("socket_neck", 458, 568, ch, nr, neck_reg, 300, [(P.det, 0.9), (goldm, 1.2)],
                            ends=(3.0, 0.0), step=0.5, n_theta=256, game_theta=16), ch, nr, 2.0))
    crow = np.array([564, 567, 571, 576, 580, 583, 587, 591, 597, 602, 606.0])
    crad = np.array([28.5, 31.5, 32.5, 32.5, 31.0, 30.5, 31.5, 33.5, 34.0, 33.0, 30.0])
    cr = lambda row: np.interp(row, crow, crad)
    col_reg = M & (rows >= 563) & (rows <= 606) & (np.abs(cols - ch(rows)) <= cr(rows) - 1) & ~(rows > 595)
    parts.append(kit.turned("collar", 564, 606, ch, cr, col_reg, 360, [(P.det, 1.0)], ends=(1.5, 2.0), step=0.35,
                            n_theta=360, game_theta=18))
    inset_paint(parts[-1], ch, cr, 3.0)
    head += ["socket_neck", "collar"]
    RP, PR, PROW = 39.0, 9.2, 607.0
    for i in range(12):
        ph = np.radians(15 + 30 * i)
        dx = RP * np.sin(ph)
        cpos = np.array([ch(PROW) + dx, -PROW, RP * np.cos(ph)])
        # where the matching front pearl is painted (back pearls copy the front pearl at the same side)
        pc = abs(np.cos(ph))
        painted = np.array([ch(PROW) + dx, 602.8 + 0.15 * dx + 8.45 * pc])
        V, F = L.ellipsoid(cpos, [PR] * 3, n=96)
        reg = M & (np.hypot(cols - painted[0], rows - painted[1]) < PR - 0.5)
        p = L.Part(f"pearl{i:02d}", V, F, fill="through", region=reg, budget=40, relief=[],
                   game=lambda c=cpos: L.ellipsoid(c, [PR] * 3, n=10))
        def sq(Q, cpos=cpos, ph=ph, painted=painted):
            # every pearl is painted as the painted pearl looks face-on: a point on the pearl takes the
            # picture point at the same place on the painted pearl, measured from the pearl's own front
            d = (Q - cpos) / PR
            c_, s_ = np.cos(ph), np.sin(ph)
            ddx = d[:, 0] * c_ - d[:, 2] * s_
            return np.c_[painted[0] + 0.9 * PR * ddx, -painted[1] + 0.9 * PR * d[:, 1], Q[:, 2]]
        p.squeeze = sq
        parts.append(p); head.append(p.name)

    # ---------------- shaft pieces (shaft frame), read row by row round the shaft line
    sh_c, sh_r = kit.row_table(P, 760, 1907, colmask=T & (np.abs(cols - cs(rows)) < 33), smooth_c=1, smooth_r=3)
    R_WOOD = float(np.median(sh_r(np.arange(1262, 1356))))
    print(f"  shaft: wood radius {R_WOOD:.1f} px")
    cent = (np.abs(cols - cs(rows)) <= 36)
    # feathers: tight outline, beside the shaft
    WR = 24.0                                       # plum wrap radius under the feathers
    FTOP, FBOT = 614, 895
    fm = M & (bright > 48) & (rows >= FTOP) & (rows <= FBOT)
    fm &= ~(((cols - ch(rows)) / 52.0) ** 2 + ((rows - 603.0) / 19.0) ** 2 < 1)   # pearls / collar
    wrap_band = (rows >= 683) & (np.abs(cols - cs(rows)) <= np.where(rows < 776, WR + 0.5, sh_r(rows) + 1))
    fm &= ~(wrap_band & ~((rows < 705) & ~plum))                                 # the wrap shows below the V
    fm &= ~((rows > 842) & (np.abs(cols - cs(rows)) <= 22))                      # shaft and cords below the bands
    fm = nd.binary_opening(fm, iterations=1)
    lab, n = nd.label(fm); sz = nd.sum(fm, lab, range(1, n + 1))
    fm = np.isin(lab, 1 + np.nonzero(sz > 60)[0])
    # skirt size per row: how far the feathers reach to each side
    fr = np.arange(FTOP, FBOT + 1)
    ext = np.array([[(cs(r) - cols[r][fm[r]].min()) if fm[r].any() else 0, (cols[r][fm[r]].max() - cs(r)) if fm[r].any() else 0]
                    for r in fr])
    ext = nd.maximum_filter1d(ext, 31, axis=0)
    ext = np.maximum(nd.uniform_filter1d(ext, 41, axis=0, mode='nearest') + 2.0, 32.0)
    aL = lambda row: np.interp(row, fr, ext[:, 0]); aR = lambda row: np.interp(row, fr, ext[:, 1])
    def bfn(row):
        am = (aL(row) + aR(row)) / 2
        k = np.clip((np.asarray(row, float) - FTOP) / 80.0, 0, 1); k = k * k * (3 - 2 * k)
        return 22.0 + (0.75 * am - 22.0) * k
    fdet = P.det
    skirt = feather_skirt("feathers", fm, cs, (FTOP, FBOT), aL, aR, bfn, 1.55, 1 / 115.0, 0.62, fm, 2400,
                          [(fdet, 0.55)])
    parts.append(skirt)

    bind_reg = M & (rows >= 619) & (rows <= 645) & (np.abs(cols - cs(rows)) < 31)
    parts.append(kit.turned("binding", 603, 642, cs, lambda row: np.interp(row, [603, 615, 630, 642], [31, 29.5, 26, 23.5]),
                            bind_reg, 160, [(P.det, 1.0)], ends=(0.0, 3.0), step=0.4, n_theta=320, game_theta=14))
    inset_paint(parts[-1], cs, lambda row: np.interp(row, [603, 615, 630, 642], [31, 29.5, 26, 23.5]), 3.0)
    # the wood shaft: one piece under everything
    wood_reg = M & (np.abs(cols - cs(rows)) <= R_WOOD - 1) & (rows >= 640) & (rows <= 1792) & ~fm & ~plum
    tealm = nd.gaussian_filter((teal & cent & (rows > 838) & (rows < 1470)).astype(np.float32), 1.0)
    parts.append(kit.turned("shaft", 640, 1792, cs, const(R_WOOD), wood_reg, 900, [(P.det, 0.7), (tealm, 3.4)],
                            ends=(0.0, 0.0), step=0.9, n_theta=200, game_theta=12))
    inset_paint(parts[-1], cs, const(R_WOOD), 4.0)
    def band(name, r0, r1, rad, budget, relief, ends=(1.5, 1.5), nt=320, gt=14, step=0.4, reg_r0=None):
        reg = M & cent & (rows >= (reg_r0 or r0)) & (rows <= r1) & ~fm & (np.abs(cols - cs(rows)) <= rad(rows) - 1)
        parts.append(inset_paint(kit.turned(name, r0, r1, cs, rad, reg, budget, relief, ends=ends, step=step,
                                            n_theta=nt, game_theta=gt), cs, rad, 4.0))
    braid = lambda m: nd.gaussian_filter(m.astype(np.float32), 0.8)
    band("plum_wrap", 636, 777, const(WR), 300, [(P.det, 1.6)], ends=(0.0, 0.0), step=0.5, reg_r0=702)   # runs up under the binding
    band("gold_band", 775, 801, lambda row: np.interp(row, [775, 790, 801], [25.5, 26.5, 26.5]), 140, [(P.det, 1.0)])
    band("silver_band_1", 800, 843, sh_r, 180, [(P.det, 1.0)])
    band("silver_band_2", 1004, 1053, sh_r, 180, [(P.det, 1.0)])
    band("silver_band_3", 1213, 1258, sh_r, 180, [(P.det, 1.0)])
    whip = teal & cent & (rows >= 1466) & (rows <= 1550)
    band("whipping", 1467, 1549, lambda row: np.minimum(sh_r(row), 22.5), 220, [(P.det, 1.4), (braid(whip), 1.0)],
         ends=(1.0, 1.0), step=0.5, nt=256)
    band("gold_band_2", 1546, 1587, sh_r, 160, [(P.det, 1.0)])
    band("plum_grip", 1585, 1720, sh_r, 300, [(P.det, 1.5)], ends=(0.0, 0.0), step=0.6, nt=256)
    band("ferrule", 1716, 1793, sh_r, 300, [(P.det, 1.1)], ends=(1.5, 2.5), gt=16)
    spike_reg = M & (np.abs(cols - cs(rows)) <= np.maximum(sh_r(rows) - 2.5, 1.0)) & (rows >= 1787)
    parts.append(turned_ph("butt_spike", 1788, 1906, cs, lambda row: np.maximum(sh_r(row) - 0.5, 0.4), spike_reg,
                           160, [(P.det, 0.4)], n_theta=256, step=0.5, game_theta=12))
    inset_paint(parts[-1], cs, lambda row: np.maximum(sh_r(row) - 0.5, 0.4), 1.5)

    # ---------------- straighten: the head is turned and moved onto the shaft's line, round the joint
    d_h = L.normalize(np.array([TIP[0] - COL[0], -(TIP[1] - COL[1])]))
    d_s = L.normalize(np.array([cs(TIP[1]) - cs(COL[1]), -(TIP[1] - COL[1])]))
    ang = np.arctan2(d_s[1], d_s[0]) - np.arctan2(d_h[1], d_h[0])
    R2 = np.array([[np.cos(ang), -np.sin(ang), 0], [np.sin(ang), np.cos(ang), 0], [0, 0, 1.0]])
    Jh = np.array([ch(JOINT), -JOINT, 0.0]); Js = np.array([cs(JOINT), -JOINT, 0.0])
    hx = lambda V: (np.asarray(V, float) - Jh) @ R2.T + Js
    print(f"  head turned {np.degrees(ang):.2f} deg and moved {Js[0] - Jh[0]:.1f} px onto the shaft line")

    def post(parts):
        for p in parts:
            if p.name in head:
                p.V = hx(p.V); p.N = p.N @ R2.T
                if p.game is not None:
                    g0 = p.game
                    def gnew(g0=g0):
                        V, F = g0(); return hx(V), F
                    p.game = gnew

    # ---------------- save
    tip_b = hx(np.array([TIP[0], -TIP[1], 0.0]))
    butt_b = np.array([cs(1906.0), -1906.0, 0.0])
    scale = LENGTH_M / np.linalg.norm(tip_b - butt_b)
    lean = -np.arctan(sa)
    ROT = np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    GRIP_ROW = (1053 + 1213) / 2.0
    origin = np.array([cs(GRIP_ROW), -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    base_b = hx(np.array([ch(BB), -float(BB), 0.0]))
    pivot = np.array([cs(626.0), -626.0, 0.0])
    hw_base = (np.ptp(blade[475].nonzero()[0]) + 1) / 2
    extra = dict(pic_view=dict(roll=round(float(ANG + np.degrees(lean)), 3)),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_half_width_base_m=round(float(hw_base * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 charm_pivot=w(pivot), charm_rest_direction=[0.0, -1.0, 0.0],
                 butt_tip=w(butt_b),
                 catalog_id="18", owner=None, kind="spear", group_label="Polearms",
                 origin="The grip point: the middle of the corded stretch of shaft between the second and third "
                        "silver bands, 54% of the way down from the point (the middle of the shaft, where a spear "
                        "this long is carried). The point is up (+Y); the flat of the head faces +Z, his painted "
                        "side; the edges face +X and -X. The feathers (charm) have their own origin at the binding "
                        "under the pearls, where they are tied.",
                 size_note=f"200 cm from the point to the tip of the butt spike (proposal). The head is "
                           f"{(tip_b[1] - base_b[1]) * scale * 100:.0f} cm to the gold collar; the shaft is "
                           f"{2 * R_WOOD * scale * 100:.1f} cm thick, as painted; the feathers reach "
                           f"{(626 - 885) * -scale * 100:.0f} cm down from the binding.")
    weights = {"blade": 2.2, "feathers": 1.3, "collar": 2.5, "socket_neck": 2.5, "binding": 2.0, "shaft": 0.8,
               "plum_wrap": 1.2, "plum_grip": 1.0, "whipping": 1.2, "butt_spike": 1.2, "ferrule": 1.6,
               "gold_band": 1.6, "gold_band_2": 1.6, "silver_band_1": 1.6, "silver_band_2": 1.6, "silver_band_3": 1.6}
    weights.update({f"pearl{i:02d}": 3.0 for i in range(12)})
    finish_weighted(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin,
                    groups={"blade": ["blade"], "charm": ["feathers"], "hilt": None}, weights=weights, rot=ROT,
                    pivots={"charm": pivot}, extra=extra, t0=t0, post=post)


if __name__ == "__main__":
    main()
