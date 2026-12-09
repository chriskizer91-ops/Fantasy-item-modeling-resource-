"""M7 The Witching Hour (a glaive, the one magic item of batch 2): sculpt, paint, bake.

How his picture was read (the picture is turned 43.85 degrees clockwise so the shaft stands straight up and the blade
points up; the ribbon and key are read in the original picture, where they hang straight down):
  blade      one big single-edged glaive blade of dark blue-violet steel. The long curved (convex) cutting edge is on
             the left as the picture is turned upright, with a ground bevel about 3 cm wide along it; the last 10 cm of
             the back near the point are sharpened too (a false edge). The rest of the back - the concave curve and the
             hooked shoulder above the clock - is a rounded spine. 6.4 mm thick at the base, 2.8 mm near the point. The
             steel's mottling is raised very slightly from the picture. The blade carries on hidden under the gold
             scrollwork and into the clock, so it is held.
  scrollwork the gold scrolls that grip the blade's base and frame the clock (brackets, curls, the little hook under
             the clock that the ribbon is tied to): one rounded gold piece, its outline read off the picture, thicker
             than the blade so it sits proud on both faces. Its dark gaps stay open where the picture shows black.
  clock      a round case turned round an axis pointing at the viewer: a flat parchment dial (radius 69 px, about
             8 cm) set a little below a rounded gold rim (out to 80 px). The two clock hands are thin raised pieces on
             the dial and the red heart jewel at the centre is a small dome. The hour ticks are raised from the
             picture. The back of the case copies the dial (a second face), with the hands painted on, not raised.
  cogs       the two brass cog wheels behind the clock's upper right: a thin gold piece set a little behind the clock,
             with the gaps between the spokes left open as in the picture, and two small round hubs.
  socket, shaft, bands, wrap, pommel   turned round one straight centre line fitted to the picture, as wide as the
             picture shows each row: the gold socket under the clock with its beaded ring; the near-black wood shaft
             in three lengths; four gold beaded bands; the plum leather wrap with crossed lacing (the lacing raised
             from the picture); the gold bell-shaped pommel with its small ball.
  charm      (read in the original picture) the plum ribbon knotted round the hook under the clock, and the small
             gold key with a trefoil bow hanging from it on a ring. The knot is a rounded lump. The ribbon is two
             thin tails (2.6 mm thick, rounded edges), split along the gold edge line where the right tail crosses in
             front of the left one. Each tail twists and swings in depth along its length (a twist angle and a depth
             set at eleven points down each tail, read from how wide and how turned the band looks), so it is a
             curling band, not a flat slab; both faces are painted from the picture. The right tail's lower half and
             the key lean a little forward so that when the charm swings to hang straight down beside the shaft it
             passes in front of it and does not poke through it.
  glow       the clock hands glow violet-white (glow by amount: how violet-white the painted colour is), the faint
             violet halo they cast on the dial glows a little, and the red heart glints faintly. The warm light along
             the blade's edge is paint, not glow.
Size (proposal): 200 cm from the blade's point to the end of the pommel, keeping the picture's proportions (so the
blade and the clock are as large against the shaft as he painted them).
Origin: the middle of the plum laced wrap (the main hand) is 0,0,0; the blade points up (+Y). The cutting edge faces +X;
to get that the model is turned half round, so his painted side faces -Z (seen from behind it is his picture).
Nodes: "blade" (the steel blade alone), "hilt" (everything else) and "charm" (ribbon, knot and key), whose own origin is
the top of the knot where it hangs from the hook, so it can swing.
"""
import os, time, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "m7-the-witching-hour", "The Witching Hour"
LENGTH_M = 2.00                         # proposal: blade point to pommel end
ANG, CEN, PAD = -43.85, (600, 650), 420
DEBUG = os.environ.get("M7_DEBUG")
SCR = "/home/claude/work/fw02/m7-the-witching-hour"

# clock (upright picture): dial centre, dial radius, rim's outer radius; depths in px (1 px is about 1.18 mm)
CX, CY, RD, RO = 988.0, 696.5, 69.0, 80.0
ZD, ZR, ZE = 6.0, 12.0, 7.5             # dial face, top of the rim, outer edge of the rim
# turned parts: (name, first row, last row, kind)
TURNED = [("socket", 784, 857, "gold"), ("bead_ring", 855, 880, "band"), ("shaft1", 878, 1015, "wood"),
          ("band2", 1013, 1044, "band"), ("shaft2", 1042, 1220, "wood"), ("band3", 1218, 1250, "band"),
          ("shaft3", 1248, 1466, "wood"), ("band4", 1464, 1496, "band"), ("wrap", 1494, 1733, "wrap"),
          ("band5", 1731, 1766, "band"), ("pommel", 1764, 1912, "pommel")]
# ribbon tails in the ORIGINAL picture: centre line (col, row), depth zc (px, toward the viewer) and twist (degrees)
TAIL_A = dict(path=[(328, 530), (300, 556), (270, 585), (248, 612), (236, 645), (244, 682), (262, 720), (285, 758),
                    (312, 795), (338, 825), (356, 848)],
              zc=[-3, -5, -8, -12, -19, -24, -24, -20, -15, -11, -9],
              tw=[0, 5, 10, 22, 40, 45, 35, 18, -5, -25, -35])
TAIL_B = dict(path=[(330, 535), (318, 575), (308, 620), (305, 665), (318, 705), (345, 737), (385, 765), (418, 795),
                    (432, 835), (438, 875), (445, 912)],
              zc=[2, 4, 6, 8, 11, 20, 32, 36, 36, 35, 33],
              tw=[-55, -50, -40, -20, -5, 5, 4, 3, -4, -10, -16])
# the line the right tail's gold edge draws over the left tail (original picture), top to bottom
DIVIDE = [(312, 500), (300, 540), (290, 580), (286, 620), (284, 660), (288, 700), (298, 740), (330, 775), (370, 795),
          (385, 812), (388, 850), (420, 900), (447, 930)]
KNOT = (333.0, 522.0)                   # centre of the knot (original picture)
PIVOT_O = (333.0, 511.0)                # top of the knot, where it hangs from the hook


def witch_mask(img):
    """The usual cut-out, but the gaps between the cog spokes, the key's ring and bow, and the opening inside the
    ribbon's curl stay open (only those: other small dark specks are filled as usual)."""
    full = make_mask(img, thr=12)
    holes = full & ~make_mask(img, thr=12, hole_max=8)
    lab, n = nd.label(holes)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    zone = (((xx > 338) & (xx < 448) & (yy > 292) & (yy < 402)) | ((xx > 328) & (xx < 398) & (yy > 514) & (yy < 602))
            | ((xx > 252) & (xx < 338) & (yy > 568) & (yy < 662)))
    keep = np.unique(lab[zone & holes])
    return full & ~np.isin(lab, keep[keep > 0])


def poly_path(P):
    P = np.asarray(P, float)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    return P, seg


def along(P, seg, x, y):
    """Nearest point on a polyline: (parameter in vertex units, signed distance across, + to the right of travel)."""
    best_d = np.full(len(x), np.inf); best_t = np.zeros(len(x)); best_a = np.zeros(len(x))
    for i in range(len(P) - 1):
        a, b = P[i], P[i + 1]; d = b - a; ll = d @ d
        t = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1]) / ll, 0, 1)
        px, py = a[0] + t * d[0], a[1] + t * d[1]
        dist = np.hypot(x - px, y - py)
        cr = d[0] * (y - a[1]) - d[1] * (x - a[0])          # picture rows go down: >0 is to the right of travel
        sel = dist < best_d
        best_d[sel] = dist[sel]; best_t[sel] = i + t[sel]; best_a[sel] = (np.sign(cr) * dist)[sel]
    return best_t, best_a


def finish_weighted(name, title, group, parts, cam, shape, pic, scale, origin, groups, texel, rot=np.eye(3),
                    pivots=None, extra=None, t0=None, post=None):
    """kit.finish_nodes, but each part gets its own share of the texture: texel = {part name: factor}. The UV layout
    is made on a copy of the game model where each part is scaled by its factor round its own middle, so the clock
    gets more texture and the long plain shaft less (the real model is not changed)."""
    t0 = t0 or time.time()
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    L.apply_relief(parts)
    L.colours(parts, pic)
    if post:
        post(parts)
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    GW = GV.copy()
    for li, p in enumerate(parts):
        sel = np.unique(GF[GL == li])
        c = GV[sel].mean(0)
        GW[sel] = c + (GV[sel] - c) * texel.get(p.name, 1.0)
    layout = L.uv_layout(GW, GF, 1024)
    g = L.bake(parts, GV, GF, GL, 1024, layout=layout)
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
    print({k: info[k] for k in ("sculpt_triangles", "triangles", "node_triangles", "kb", "size_m", "seconds")})
    print("  per part:", {p.name: p.game_tris for p in parts})
    print("  sculpt per node:", {k: int(sum(parts[i].ntri for i in v)) for k, v in gidx.items()})
    if DEBUG:
        Image.fromarray(g["color"]).save(f"{SCR}/dbg_color.png")
        if g.get("emissive") is not None:
            Image.fromarray(g["emissive"]).save(f"{SCR}/dbg_glow.png")
    return info


def main():
    t0 = time.time()
    P = kit.Pic("m7-the-witching-hour.png", angle=ANG, center=CEN, pad=PAD, thr=12, name=NAME, mask_fn=witch_mask)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    RGB = P.R.astype(np.int32)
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
    oc, orow = u2o(cols, rows)
    m0 = P.m0; H0, W0 = m0.shape
    oci = np.clip(np.round(oc).astype(int), 0, W0 - 1); ori = np.clip(np.round(orow).astype(int), 0, H0 - 1)
    inside0 = (oc >= 0) & (oc < W0) & (orow >= 0) & (orow < H0)
    up = lambda mo: mo[ori, oci] & inside0 & M                     # an original-picture mask -> upright
    yy0, xx0 = np.mgrid[0:H0, 0:W0]

    # ---------------- the straight centre line of the shaft
    rr = np.arange(900, 1720)
    ext = np.array([(np.nonzero(M[r, 930:1060])[0][[0, -1]] + 930) for r in rr], float)
    cfit = np.polyfit(rr, ext.mean(1), 1)
    cline = lambda row: np.polyval(cfit, row)
    print(f"  shaft centre line leans {np.degrees(np.arctan(cfit[0])):.2f} degrees in the turned picture")

    # ---------------- charm masks (original picture)
    keybox = (xx0 >= 341) & (xx0 <= 399) & (yy0 >= 518) & (yy0 <= 662)
    key0 = m0 & keybox & (np.hypot(xx0 - KNOT[0], yy0 - KNOT[1]) > 15.5)
    key0 = kit.largest(key0)
    rib0 = m0 & (xx0 >= 208) & (xx0 <= 472) & (yy0 >= 503) & (yy0 <= 930) & ~keybox
    rib0 |= m0 & (np.hypot(xx0 - KNOT[0], yy0 - KNOT[1]) <= 17) & (yy0 >= 503)
    # leave out the faint glow round the ribbon's outline, but keep its dark inner folds (fill small dark gaps; the
    # real opening inside the curl is already outside the cut-out)
    ribc = nd.binary_closing(rib0 & (P.img0.max(-1) >= 28), iterations=3) & rib0
    gaps = nd.binary_fill_holes(ribc) & ~ribc
    lab, n = nd.label(gaps); gsz = nd.sum(gaps, lab, range(1, n + 1))
    ribc |= np.isin(lab, 1 + np.nonzero(gsz < 400)[0])
    rib0 = kit.largest(nd.binary_opening(ribc, iterations=2))
    divp = np.array(DIVIDE + [(480, 940), (480, 495)], float)
    sideB = kit.poly(m0.shape, divp)
    tailB0 = rib0 & sideB & (np.hypot(xx0 - KNOT[0], yy0 - KNOT[1]) > 6)
    tailA0 = rib0 & ~sideB & (np.hypot(xx0 - KNOT[0], yy0 - KNOT[1]) > 6)
    tailA0 = kit.largest(nd.binary_opening(tailA0, iterations=1)); tailB0 = kit.largest(nd.binary_opening(tailB0, iterations=1))
    charm_up = up(nd.binary_dilation(rib0 | key0, iterations=2))
    keyU, tailAU, tailBU, ribU = up(key0), up(tailA0), up(tailB0), up(rib0)

    # ---------------- head masks (upright picture)
    d0 = np.hypot(cols - CX, rows - CY)
    disc = d0 < RO
    cogz = (cols > 1050) & (rows > 637) & (rows < 792) & ~(d0 < RO + 0.5)
    gold = (h > 18) & (h < 58) & (s > 0.35) & (v > 0.28)
    socket_zone = (rows > 783) & (np.abs(cols - cline(rows)) < 34)
    steel = M & (rows < 668) & ~disc & ~cogz & (~gold | (rows < 492)) & ~charm_up
    steel = kit.largest(nd.binary_opening(steel, iterations=1))
    bright = P.R.max(-1) >= 28                 # leaves out the faint painted glow round the blade's outline
    blade_geo = nd.binary_fill_holes(nd.binary_closing(steel, iterations=10)) & M & bright & (rows < 668) & ~cogz & ~charm_up
    blade_geo = kit.largest(nd.binary_opening(blade_geo, iterations=2))
    # the blade carries on hidden under the gold frame and into the top half of the clock
    into = (d0 < RO - 4) & (rows < CY - 12) & (cols > 915) & (cols < 1062)
    bridge = nd.binary_closing(blade_geo | into, iterations=14) & (M | into) & (rows < CY - 12) & ~cogz
    blade_geo = kit.largest(blade_geo | into | bridge)
    br0, br1 = int(np.nonzero(blade_geo.any(1))[0][0]), 667
    bext = []
    for r in range(br0, br1 + 1):
        xs = np.nonzero(blade_geo[r])[0]
        bext.append((xs.min(), xs.max()) if len(xs) else bext[-1])
    bext = np.array(bext, float)
    mid = lambda row: np.interp(row, np.arange(br0, br1 + 1), bext.mean(1))
    ol = kit.outline(blade_geo)
    sharp = ol & (rows < 668) & ~(d0 < RO + 3) & ~(rows > 640) & (cols < mid(rows))
    sharp |= ol & (rows < 330) & (cols >= mid(rows))
    print('  blade at its base row spans', np.nonzero(blade_geo[600])[0][[0, -1]])
    print(f"  blade: {blade_geo.sum()} px, sharp edge {sharp.sum()} px of {ol.sum()} px of outline")
    TOP = float(br0)
    tcols = np.nonzero(blade_geo[br0])[0]; TIP = np.array([tcols.mean(), TOP])
    BOT = float(np.nonzero((M & bright).any(1))[0][-1])     # end of the pommel's ball
    dsh = nd.distance_transform_edt(~sharp).astype(np.float32)
    BASE_ROW = 600.0
    CAP0, CAP1, EDGE, GRIND = 2.7, 1.2, 0.3, 26.0

    def blade_prof(sd, x, y, e):
        row = -y
        cap = CAP1 + (CAP0 - CAP1) * np.clip((row - TOP) / (BASE_ROW - TOP), 0, 1)
        ds = L.bilinear(dsh, x, row)
        wedge = EDGE + (cap - EDGE) * np.clip(ds / GRIND, 0, 1) ** 0.8
        rnd = cap * np.sqrt(np.clip(1 - (1 - np.minimum(sd, cap) / cap) ** 2, 0, 1))
        return np.minimum(wedge, rnd) * (sd > 0)
    parts = [kit.plate("blade", blade_geo, blade_prof, 0.64, steel, 1600, [(P.det, 0.35)])]

    # ---------------- gold scrollwork round the blade's base and the clock
    # (everything of the head that is not blade, clock, cogs or charm: the gold, with its lavender rim light)
    scroll = M & bright & (nd.binary_closing(gold, iterations=1) | ~blade_geo) & (rows >= 486) & (rows <= 800) & ~disc & ~cogz & ~charm_up & ~socket_zone & (cols > 880)
    scroll = nd.binary_opening(scroll, iterations=1)
    lab, n = nd.label(scroll); sz = nd.sum(scroll, lab, range(1, n + 1))
    scroll = np.isin(lab, 1 + np.nonzero(sz > 30)[0])
    print(f"  scrollwork: {(sz > 30).sum()} piece(s), {scroll.sum()} px")
    # its sides are painted from a little inside the outline, so the cold rim light on the very edge isn't smeared
    # down the sides (thin curls keep their own pixels)
    core = nd.binary_erosion(scroll, iterations=2)
    scroll_paint = core | (scroll & ~nd.binary_dilation(core, iterations=3))
    parts.append(kit.plate("scrollwork", scroll, kit.round_prof(6.0), 0.4, scroll_paint, 1300, [(P.det, 1.1)]))

    # ---------------- the clock: a case turned round an axis pointing at the viewer
    O = np.array([CX, -CY, 0.0])

    def zfront(r):
        rim = ZE + (ZR - ZE) * np.sin(np.pi * np.clip((r - RD) / (RO - RD), 0, 1)) ** 0.7
        lip = ZD + (ZE + 0.5 - ZD) * np.clip((r - (RD - 1.5)) / 1.5, 0, 1)
        return np.where(r < RD - 1.5, ZD, np.where(r < RD, lip, rim))

    def case(rf, nside, nt):
        zf = zfront(rf)
        side = np.linspace(ZE - 1.0, -(ZE - 1.0), nside)[1:-1]
        rt = np.r_[rf, np.full_like(side, RO), rf[::-1]]
        yt = np.r_[zf, side, -zf[::-1]]
        return L.lathe(rt, yt, None, O, axis=(0, 0, 1), ref=(1, 0, 0), n_theta=nt)
    Vc, Fc = case(np.r_[np.linspace(0, RD - 1.5, 90), np.linspace(RD - 1.4, RO - 0.001, 70)], 24, 480)
    RF_GAME = np.array([0, 38, RD - 1.5, RD, RD + 2.5, RD + 5.5, RD + 8.5, RO - 0.001])

    def csq(Q):              # where on the picture a point of the case is painted (its edge copies the rim)
        dd = Q[:, :2] - O[:2]; r = np.hypot(dd[:, 0], dd[:, 1])
        k = np.where(r > RO - 2.5, (RO - 2.5) / np.maximum(r, 1e-6), 1.0)
        return np.c_[O[:2] + dd * k[:, None], Q[:, 2]]
    clock = L.Part("clock", Vc, Fc, fill="map", region=M & disc, budget=900, relief=[(P.det, 0.7)],
                   game=lambda: case(RF_GAME, 4, 30))
    clock.squeeze = csq
    clock.mapfn = lambda Q: csq(np.c_[Q[:, :2], np.abs(Q[:, 2])])
    parts.append(clock)

    # hands (violet-white) and the heart (red) on the dial
    vio = (RGB[..., 2] - RGB[..., 1])
    hands = M & (d0 < RD - 2) & (((vio > 62) & (v > 0.62)) | ((s < 0.2) & (v > 0.9)))
    hands = nd.binary_opening(hands, iterations=1)
    lab, n = nd.label(hands); sz = nd.sum(hands, lab, range(1, n + 1))
    hands = nd.binary_closing(np.isin(lab, 1 + np.nonzero(sz > 25)[0]), iterations=1)
    heart = M & (d0 < 25) & ((h < 16) | (h > 335)) & (s > 0.42)
    heart = nd.binary_fill_holes(nd.binary_closing(kit.largest(heart), iterations=2))
    hands &= ~heart
    print(f"  clock hands {hands.sum()} px, heart {heart.sum()} px")
    parts.append(kit.plate("hands", hands, kit.round_prof(1.1), 0.3, hands, 200, [(P.det, 0.2)], z0=ZD + 0.9))
    parts.append(kit.plate("heart", heart, kit.round_prof(3.6), 0.3, heart, 90, [(P.det, 0.3)], z0=ZD))

    # cog wheels behind the clock's upper right, and their hubs
    cogs = M & cogz & ~charm_up
    cogs = nd.binary_opening(cogs, iterations=1)
    lab, n = nd.label(cogs); sz = nd.sum(cogs, lab, range(1, n + 1))
    cogs = np.isin(lab, 1 + np.nonzero(sz > 40)[0])
    lab, nholes = nd.label(nd.binary_fill_holes(cogs) & ~cogs)
    print(f"  cogs: {cogs.sum()} px with {nholes} open gaps")
    parts.append(kit.plate("cogs", cogs, kit.round_prof(2.6), 0.35, cogs, 650, [(P.det, 0.6)], z0=-2.5))
    for k, (hx, hy, hr, hz) in enumerate([(1093.0, 697.5, 6.0, 5.5), (1072.0, 742.0, 4.5, 4.0)]):
        c = [hx, -hy, 0.5]
        Vh, Fh = L.ellipsoid(c, [hr, hr, hz], n=96)
        parts.append(L.Part(f"hub{k}", Vh, Fh, fill="nearest", region=M & (np.hypot(cols - hx, rows - hy) < hr),
                            budget=40, game=lambda c=c, hr=hr, hz=hz: L.ellipsoid(c, [hr, hr, hz], n=8)))

    # ---------------- socket, shaft, bands, wrap, pommel: turned round the straight centre line
    _, rad = kit.row_table(P, 776, 1912, colmask=np.abs(cols - cline(rows)) < 40, smooth_c=1, smooth_r=3)
    wood_rows = np.r_[np.arange(886, 1008), np.arange(1050, 1212), np.arange(1256, 1458)]
    R_WOOD = float(np.median(rad(wood_rows)))
    R_WRAP = float(np.median(rad(np.arange(1502, 1726))))
    print(f"  shaft radius {R_WOOD:.1f} px, wrap radius {R_WRAP:.1f} px")
    const = lambda R: (lambda row: np.full_like(np.asarray(row, float), R))
    for nm, r0, r1, kind in TURNED:
        # painted only from the middle of the part: the cold blue rim light along its right edge (and the dark
        # left edge) would otherwise be copied all the way round
        rr_ = np.arange(r0, r1 + 1); rmax = float(np.median(rad(rr_)))
        reg = M & (rows >= r0) & (rows <= r1) & ~charm_up
        reg &= (cols - cline(rows) < rmax * 0.62) & (cols - cline(rows) > -rmax * 0.85)
        if kind == "wood":
            parts.append(kit.turned(nm, r0, r1, cline, const(R_WOOD), reg, 192, [(P.det, 0.6)], ends=(0, 0),
                                    step=0.8, n_theta=256, game_theta=16, game_rows=6))
        elif kind == "wrap":
            parts.append(kit.turned(nm, r0, r1, cline, const(R_WRAP), reg, 448, [(P.det, 1.8)], ends=(0, 0),
                                    step=0.6, n_theta=320, game_theta=16, game_rows=14))
        elif kind == "band":
            rb = float(np.percentile(rad(np.arange(r0 + 3, r1 - 2)), 70))
            parts.append(kit.turned(nm, r0, r1, cline, const(rb), reg, 160, [(P.det, 1.4)], ends=(3.0, 3.0),
                                    step=0.4, n_theta=320, game_theta=16, game_rows=5))
        elif kind == "gold":
            rs = lambda row: rad(np.maximum(row, 797.0))
            parts.append(kit.turned(nm, r0, r1, cline, rs, reg, 300, [(P.det, 1.2)], ends=(0, 2.0),
                                    step=0.5, n_theta=320, game_theta=16))
        else:   # pommel
            parts.append(kit.turned(nm, r0, r1, cline, rad, reg, 420, [(P.det, 1.2)], ends=(0, 7.0),
                                    step=0.4, n_theta=320, game_theta=16, game_rows=13))

    # ---------------- charm (built in the original picture, where it hangs straight down)
    charm_names = []
    kc = [KNOT[0], -KNOT[1], 1.5]
    Vk, Fk = L.ellipsoid(kc, [16.5, 14.5, 12.0], n=120)
    knot = L.Part("knot", o2u_V(Vk), Fk, fill="nearest", region=up(rib0 & (np.hypot(xx0 - KNOT[0], yy0 - KNOT[1]) < 15)),
                  budget=90, relief=[(P.det, 1.0)], game=lambda: (o2u_V(L.ellipsoid(kc, [16.5, 14.5, 12.0], n=10)[0]),
                                                                 L.ellipsoid(kc, [16.5, 14.5, 12.0], n=10)[1]))
    parts.append(knot); charm_names.append("knot")

    keyp = kit.plate("key", key0, kit.round_prof(2.4), 0.3, keyU, 380, [(P.det, 0.5)])
    keyp.V[:, 2] += 10.0 + np.clip(-keyp.V[:, 1] - 525.0, 0, None) * 0.16     # leans a little forward as it hangs
    keyp.V = o2u_V(keyp.V)
    parts.append(keyp); charm_names.append("key")

    def tail(nm, mask0, regU, spec, budget):
        p = kit.plate(nm, mask0, kit.round_prof(1.1), 0.55, regU, budget, [(P.det, 0.7)])
        Pp, seg = poly_path(spec["path"])
        t, acr = along(Pp, seg, p.V[:, 0], -p.V[:, 1])
        idx = np.arange(len(Pp))
        zc = np.interp(t, idx, spec["zc"]); tw = np.radians(np.interp(t, idx, spec["tw"]))
        p.V[:, 2] += zc + acr * np.tan(tw)
        p.V = o2u_V(p.V)
        return p
    # the left tail carries on a little way behind the right one, so no slit shows between them from an angle
    tailA_geo = tailA0 | (nd.binary_dilation(tailA0, iterations=6) & tailB0)
    parts.append(tail("ribbon_left", tailA_geo, tailAU, TAIL_A, 560)); charm_names.append("ribbon_left")
    parts.append(tail("ribbon_right", tailB0, tailBU, TAIL_B, 560)); charm_names.append("ribbon_right")

    # ---------------- glow: the hands (fully), their halo on the dial (a little), the heart (a faint glint)
    def glow(parts):
        for p in parts:
            if p.name not in ("hands", "clock", "heart"):
                continue
            C = p.C.astype(np.float32)
            vv = C.max(1) / 255
            violet = np.clip((C[:, 2] - C[:, 1] - 18) / 60, 0, 1) * np.clip((vv - 0.45) / 0.35, 0, 1)
            white = np.clip((C.min(1) - 200) / 40, 0, 1)
            e = np.maximum(violet, white * 0.9)
            if p.name == "clock":
                e = e * 0.55
            if p.name == "heart":
                e = 0.3 * np.clip((C[:, 0] - 140) / 100, 0, 1)
            p.emissive = np.clip(e, 0, 1)
            print(f"  glow on {p.name}: {np.mean(p.emissive > 0.3) * 100:.0f}% of its surface glows")

    # ---------------- blade points for effects
    def bmid(row):
        r = int(round(row)); xs = np.nonzero(blade_geo[r])[0]
        return (xs.min() + xs.max()) / 2.0, (xs.max() - xs.min()) / 2.0
    crow = np.linspace(BASE_ROW, TOP + 14, 40)
    curve = np.array([[bmid(r)[0], r] for r in crow])
    curve = np.r_[curve, [TIP]]
    curve[:, 0] = np.r_[nd.uniform_filter1d(curve[:-1, 0], 5), TIP[0]]
    segl = np.r_[0, np.cumsum(np.hypot(*np.diff(curve, axis=0).T))]
    pick = np.interp(np.linspace(0, segl[-1], 16), segl, np.arange(len(curve)))
    curve16 = np.c_[np.interp(pick, np.arange(len(curve)), curve[:, 0]), np.interp(pick, np.arange(len(curve)), curve[:, 1])]
    base_b = np.array([curve[0, 0], -BASE_ROW, 0.0]); tip_b = np.array([TIP[0], -TIP[1], 0.0])

    # ---------------- save
    scale = LENGTH_M / (BOT - TOP)
    grip_row = (1494 + 1733) / 2
    lean = -np.arctan(cfit[0])
    FLIP = np.diag([-1.0, 1.0, -1.0])            # half turn round Y: the cutting edge faces +X
    ROT = FLIP @ np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    origin = np.array([float(cline(grip_row)), -grip_row, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    pc, prw = o2u(*PIVOT_O)
    pivot = np.array([pc, -prw, 0.0])
    dc, drw = o2u(PIVOT_O[0], PIVOT_O[1] + 200.0)
    rest = L.normalize(np.asarray(w(np.array([dc, -drw, 0.0]))) - np.asarray(w(pivot)))

    # does the charm, swung to hang straight down, clear the socket and shaft? (printed as a check)
    Vch = np.concatenate([p.V for p in parts if p.name in charm_names])
    Wch = (Vch - origin) @ (ROT * scale).T
    piv_w = np.asarray(kit.to_world(pivot, origin, scale, ROT))
    ang = np.arctan2(rest[0], -rest[1])            # turn round Z that takes rest to straight down
    Rz = np.array([[np.cos(-ang), -np.sin(-ang), 0], [np.sin(-ang), np.cos(-ang), 0], [0, 0, 1]])
    Hn = (Wch - piv_w) @ Rz.T + piv_w
    ax_rows = np.arange(784, 1500)
    ax_w = np.array([kit.to_world(np.array([cline(r), -r, 0.0]), origin, scale, ROT) for r in ax_rows])
    rad_w = np.array([max(rad(r), R_WOOD) for r in ax_rows]) * scale
    j = np.clip(np.searchsorted(-ax_w[:, 1], -Hn[:, 1]), 0, len(ax_rows) - 1)
    clear = np.hypot(Hn[:, 0] - ax_w[j, 0], Hn[:, 2] - ax_w[j, 2]) - rad_w[j]
    inband = (Hn[:, 1] <= ax_w[0, 1]) & (Hn[:, 1] >= ax_w[-1, 1])
    ofs = 0
    for p in parts:
        if p.name in charm_names:
            cl = clear[ofs:ofs + len(p.V)][inband[ofs:ofs + len(p.V)]]
            if len(cl):
                print(f"    {p.name}: closest {cl.min() * 1000:.1f} mm")
            ofs += len(p.V)
    print(f"  charm hanging straight down: closest to the socket/shaft {clear[inband].min() * 1000:.1f} mm "
          f"({(clear[inband] < 0).sum()} sculpt points inside)")

    extra = dict(catalog_id="M7", owner=None, kind="glaive", group_label="Polearms",
                 origin="The middle of the plum laced wrap, where the main hand holds it (the second hand goes on the "
                        "dark shaft above). The blade points up (+Y), the cutting edge faces +X, the flat faces +Z/-Z; "
                        "his painted side faces -Z.",
                 size_note=(f"200 cm from the blade's point to the end of the pommel, keeping the picture's proportions: "
                            f"{np.linalg.norm(tip_b - base_b) * scale * 100:.0f} cm of bare steel above the gold, a "
                            f"{2 * RO * scale * 100:.0f} cm clock, a {2 * R_WOOD * scale * 100:.0f} cm thick shaft "
                            f"(proposal)."),
                 pic_view=dict(roll=round(float(ANG + np.degrees(lean)), 3), back=1),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_curve_m=[w(np.array([c, -r, 0.0])) for c, r in curve16],
                 blade_curve_length_m=round(float(segl[-1] * scale), 4),
                 blade_half_width_base_m=round(float(bmid(BASE_ROW)[1] * scale), 4),
                 blade_thickness_base_m=round(float(2 * CAP0 * scale), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=round(float((1733 - 1494) * scale), 4),
                 second_hand_m=w(np.array([float(cline(1130.0)), -1130.0, 0.0])),
                 clock_centre_m=w(np.array([CX, -CY, 0.0])), clock_radius_m=round(float(RO * scale), 4),
                 charm_pivot=w(pivot), charm_rest_direction=[round(float(x), 3) for x in rest],
                 glow_note="the clock hands glow violet-white, their halo on the dial faintly, and the red heart "
                           "jewel glints; the warm light on the blade's edge is paint, not glow")
    texel = {"clock": 2.2, "hands": 2.5, "heart": 2.5, "scrollwork": 1.35, "cogs": 1.35, "hub0": 1.2, "hub1": 1.2,
             "blade": 1.0, "shaft1": 0.5, "shaft2": 0.5, "shaft3": 0.5, "wrap": 0.7, "socket": 0.9,
             "pommel": 0.9, "key": 1.6, "knot": 1.2, "ribbon_left": 1.15, "ribbon_right": 1.15}
    if DEBUG:
        o = P.R.copy()
        for msk, col in ((steel, (60, 60, 255)), (scroll, (255, 220, 0)), (cogs, (255, 120, 0)), (hands, (0, 255, 0)),
                         (heart, (255, 0, 0)), (tailAU, (0, 200, 200)), (tailBU, (255, 0, 255)), (keyU, (255, 255, 255)),
                         (sharp, (255, 255, 255))):
            o[msk] = (0.45 * o[msk] + 0.55 * np.array(col)).astype(np.uint8)
        r_, c_ = np.nonzero(M)
        Image.fromarray(o[r_.min() - 10:r_.max() + 10, c_.min() - 10:c_.max() + 10]).save(f"{SCR}/dbg_masks.png")
        Image.fromarray(o[480:960, 700:1130]).resize((860, 960)).save(f"{SCR}/dbg_head.png")
        o = P.R.copy(); o[blade_geo] = (0.5 * o[blade_geo] + [0, 100, 0]).astype(np.uint8)
        for c_, r_ in curve16:
            o[int(r_) - 2:int(r_) + 3, int(c_) - 2:int(c_) + 3] = (255, 0, 0)
        Image.fromarray(o[200:700, 860:1100]).resize((480, 1000)).save(f"{SCR}/dbg_blade.png")
        if os.environ.get("M7_MASKS_ONLY"):
            raise SystemExit
    finish_weighted(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin,
                    groups={"blade": ["blade"], "charm": charm_names, "hilt": None}, texel=texel, rot=ROT,
                    pivots={"charm": pivot}, t0=t0, extra=extra, post=glow)


if __name__ == "__main__":
    main()
