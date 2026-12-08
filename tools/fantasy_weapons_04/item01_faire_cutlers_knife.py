"""01 Faire Cutler's Knife: sculpt, paint, bake.

How his picture was read (the knife is built where it lies in his picture, then turned upright at the end; all
numbers are pixels of his picture, which is 1774 x 887):
  blade      a drop-point blade of rippled pattern-welded steel, the point at the lower left (col 25, row 796).
             The spine is the upper edge: nearly straight, dropping in a gentle curve to the point. The cutting
             edge is the lower edge, with a long belly, sharp from the point back to the finger notch. The notch is
             the small rounded bite cut into the edge beside the bolster (found as the hollow in the blade's
             outline); it is not sharp. The blade is a thin wedge: a full flat grind from the spine (3 mm thick at
             the bolster, thinning to under 0.6 mm toward the point, where the picture shows the bright bevel along
             the spine) to a sharp edge. The wavy light and dark bands, the gold light toward the point and the blue
             rim light along the edge are his paint; the bands are also raised very slightly.
  mark       the small gold crescent moon on the flat near the spine and the bolster: a thin gold inlay standing
             about 0.3 mm proud, on his painted side only.
  bolster    the brass collar between blade and handle, picked out by its brass colour. A thick rounded block,
             2.1 cm thick at the handle end (a little proud of the 2 cm handle), with a steep bevel down to the blade
             on its front (the bright strip he painted along its front edge). At the bottom it runs down into the
             small curved lip that guards the finger. Its hammered look is raised from his light and dark.
  handle     polished plum wood, as long and as curved as painted: the swell of the belly and the hooked "bird's
             beak" end. 2 cm thick, oval in section (flatter on the faces, rounded at the edges), as tall as the
             picture shows it at each point. The grain is raised a little from the picture.
  pins       three brass pins in a row along the middle, low domes on both faces (they go through).
  eyelet     the brass ring lining the lanyard hole near the butt (ring 8.2 mm across, hole 5.2 mm). The hole is a
             real see-through hole; the ring follows the curve of the handle on both faces and lines the hole.
  ribbon     the lilac silk ribbon threaded through the eyelet: two strands come out of the hole on his painted
             side and run down over the handle's edge to the knot (as painted); a matching strand runs down the
             back from the hole (the picture cannot show it). The knot is a rounded lump just below the handle's
             edge. The two tails hang from it and curl: the right tail in front, the left one behind it, each
             turning over where his picture shows it narrow. The ribbon is about 0.8 mm thick with rounded edges,
             and the gap between the two tails stays open.
Nothing glows.
Size (proposal): 24 cm from the point to the far end of the handle (the catalog's size); the ribbon is extra.
Origin: the grip point is 0,0,0: on the handle's centre line half way between the bolster and the end of the handle,
next to the middle pin, the middle of a hand that holds it. The point is up (+Y). In his picture the cutting edge is
down and the point to the left; turned point-up with his painted side toward the viewer, the edge would face -X, so
the model is turned half round: the edge faces +X and his painted side faces -Z (pic_view has "back": 1).
Nodes: "blade" (the steel and its gold mark), "hilt" (bolster, handle, pins, eyelet and the ribbon strands through the
eyelet, which are tied tight to the handle) and "charm" (the knot and the two tails), whose own origin is the middle of
the knot, where the tails hang from.
"""
import os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "01-faire-cutlers-knife", "Faire Cutler's Knife"
LENGTH_M = 0.24                       # proposal: point to the far end of the handle
SCR = "/home/claude/work/fw04/01-faire-cutlers-knife"
EYE = np.array([1638.0, 98.0])        # centre of the brass eyelet (picture col, row), fitted to its ring
R_IN, R_OUT = 27.5, 40.5              # eyelet: hole radius, ring's outer radius (px)
KNOT = np.array([1690.0, 258.0])      # middle of the knot
T_HANDLE = 76.0                       # half thickness of the handle (px): 1 cm
T_BOLSTER = 81.0                      # half thickness of the bolster at its handle end
CAP_BASE, CAP_TIP = 11.5, 2.2         # blade: half thickness of the spine at the bolster and near the point
RIB = 3.2                             # ribbon half thickness (px)
DRAFT = float(os.environ.get("SCULPT_LIN", "1")) < 1

# ribbon tails (picture): centre line, depth (px toward the viewer) and turn across the band (degrees)
TAIL_L = dict(path=[(1650, 305), (1580, 350), (1500, 395), (1420, 440), (1360, 490), (1322, 550), (1308, 620),
                    (1310, 680), (1312, 722)],
              zc=[-3, -6, -9, -12, -15, -17, -18, -19, -19], tw=[0, 8, 16, 24, 34, 22, 6, -4, -6])
TAIL_R = dict(path=[(1698, 305), (1702, 380), (1690, 440), (1640, 510), (1580, 570), (1520, 630), (1460, 700),
                    (1410, 770), (1375, 838)],
              zc=[3, 6, 9, 12, 14, 15, 16, 16, 15], tw=[0, -10, -20, -28, -18, -6, 8, 14, 14])
# the line between the two tails where they touch under the knot (left tail above/left of it)
DIVIDE = [(1668, 290), (1660, 330), (1650, 370), (1636, 405), (1608, 448), (1570, 490), (1500, 560), (1400, 680)]
# the two front strands from the eyelet down to the knot
STRANDS = [(1606, 96), (1614, 125), (1630, 160), (1645, 200), (1650, 232), (1716, 226), (1712, 196), (1700, 155),
           (1688, 118), (1680, 96), (1660, 88), (1628, 88)]
# the handle's lower edge where the strands and knot hide it, and the line under the handle through the black gap
EDGE_LINE = [(1440, 345), (1560, 322), (1612, 290), (1640, 248), (1712, 214), (1774, 205)]


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def knife_mask(img):
    """The usual cut-out, but the open part of the lanyard hole stays open (other pin-holes are filled)."""
    full = make_mask(img, thr=14)
    holes = full & ~make_mask(img, thr=14, hole_max=8)
    lab, n = nd.label(holes)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    keep = np.unique(lab[holes & (np.hypot(xx - EYE[0], yy - EYE[1]) < R_IN)])
    return full & ~np.isin(lab, keep[keep > 0])


def side_of(poly, xx, yy):
    """+1 below/right of a polyline running left to right (or top to bottom), -1 above/left (picture rows go down)."""
    P = np.asarray(poly, float)
    best = np.full(xx.shape, np.inf); sgn = np.zeros(xx.shape)
    for a, b in zip(P[:-1], P[1:]):
        d = b - a; ll = d @ d
        t = np.clip(((xx - a[0]) * d[0] + (yy - a[1]) * d[1]) / ll, 0, 1)
        dist = np.hypot(xx - a[0] - t * d[0], yy - a[1] - t * d[1])
        cr = d[0] * (yy - a[1]) - d[1] * (xx - a[0])
        sel = dist < best
        best[sel] = dist[sel]; sgn[sel] = np.sign(cr[sel])
    return sgn


def along(Pp, x, y):
    """Nearest point on a polyline: (parameter in vertex units, signed distance across)."""
    Pp = np.asarray(Pp, float)
    best_d = np.full(len(x), np.inf); best_t = np.zeros(len(x)); best_a = np.zeros(len(x))
    for i in range(len(Pp) - 1):
        a, b = Pp[i], Pp[i + 1]; d = b - a; ll = d @ d
        t = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1]) / ll, 0, 1)
        px, py = a[0] + t * d[0], a[1] + t * d[1]
        dist = np.hypot(x - px, y - py)
        cr = d[0] * (y - a[1]) - d[1] * (x - a[0])
        sel = dist < best_d
        best_d[sel] = dist[sel]; best_t[sel] = i + t[sel]; best_a[sel] = (np.sign(cr) * dist)[sel]
    return best_t, best_a


def plate_z(name, mask, prof, step, region, budget, relief, zfn=None, mirror=False, game_step=4.0, fill="through"):
    """kit.plate, then moved toward or away from the viewer point by point (zfn(V) -> z offset), and optionally
    mirrored to the back. Its game version is the same shape built coarsely and then thinned (thinning the fine
    sculpt of a thin piece can swallow it)."""
    r_, c_ = np.nonzero(mask)
    r0, r1, c0, c1 = r_.min() - 4, r_.max() + 5, c_.min() - 4, c_.max() + 5
    sub = mask[r0:r1, c0:c1]

    def make(st):
        V, F = L.slab(sub, (r0, c0), st, prof)
        if zfn is not None:
            V[:, 2] += zfn(V)
        if mirror:
            V[:, 2] *= -1; F = F[:, [0, 2, 1]]
        return V, F
    V, F = make(step)

    def game():
        Vg, Fg = make(game_step)
        return L.simplify(Vg, Fg, budget)
    return L.Part(name, V, F, fill=fill, region=region, budget=budget, relief=relief, game=game)


def eyelet_mesh(Hh, n_t, n_r, n_w):
    """The brass eyelet as one closed ring: the front flange (following the handle's curved face, domed a little),
    down into the wood at its outer edge, the back flange, and the lining of the hole joining them."""
    th = np.linspace(0, 2 * np.pi, n_t, endpoint=False)
    RM, HW = (R_IN + R_OUT) / 2, (R_OUT - R_IN) / 2
    fr = R_IN + (R_OUT - R_IN) * (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n_r)))      # flange, inner to outer
    loop = [(r, +1, "f") for r in fr] + [(R_OUT, +1, "in"), (R_OUT, -1, "in")] + [(r, -1, "f") for r in fr[::-1]]
    wz = np.linspace(-1, 1, n_w + 2)[1:-1]
    loop += [(R_IN, z, "w") for z in wz]
    V = np.zeros((n_t, len(loop), 3))
    for j, (r, sg, kind) in enumerate(loop):
        x = EYE[0] + r * np.cos(th); row = EYE[1] + r * np.sin(th)
        hs = L.bilinear(Hh, x, row)
        if kind == "f":
            z = sg * (hs + 1.0 + 4.5 * np.sqrt(np.clip(1 - ((r - RM) / HW) ** 2, 0, 1)))
        elif kind == "in":
            z = sg * np.maximum(hs - 8.0, 0.5)
        else:
            z = sg * (hs + 1.0)
        V[:, j] = np.c_[x, -row, z]
    nl = len(loop)
    ids = np.arange(n_t * nl).reshape(n_t, nl)
    a = ids; b = np.roll(ids, -1, 1); c = np.roll(ids, -1, 0); d = np.roll(c, -1, 1)
    F = np.r_[np.c_[a.ravel(), b.ravel(), c.ravel()], np.c_[b.ravel(), d.ravel(), c.ravel()]]
    V = V.reshape(-1, 3)
    fn_ = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    front = (F % nl < n_r - 1).all(1)                      # faces of the front flange must face the viewer
    if (fn_[front, 2] < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return V, F


def finish_weighted(name, title, group, parts, cam, shape, pic, scale, origin, groups, weights, rot=np.eye(3),
                    pivots=None, extra=None, t0=None):
    """kit.finish_nodes with two changes (as for the spear): the texture is shared out by weight (busy parts get more
    texture per centimetre), and colours are baked from the sculpt's un-raised surface, so raised detail keeps its
    colour."""
    t0 = t0 or time.time()
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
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
    P = kit.Pic("01-faire-cutlers-knife.png", angle=0.0, pad=0, thr=14, name=NAME, mask_fn=knife_mask)
    M, yy, xx, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    H, W = M.shape
    gold = (h > 18) & (h < 60) & (s > 0.35) & (v > 0.3)

    # ---------------- the knife's long line: from the far end of the handle to the point
    ys_, xs_ = np.nonzero(M)
    i = np.argmin(xs_); TIP = np.array([float(xs_[i]), float(ys_[i])])
    d0 = L.normalize(np.array([1699.0, -714.0]))
    hm = M & (yy < 260)                                   # the handle's end (not the ribbon)
    hy, hx = np.nonzero(hm)
    j = np.argmax((hx - TIP[0]) * d0[0] + (hy - TIP[1]) * d0[1]); BUTT = np.array([float(hx[j]), float(hy[j])])
    AX = L.normalize(BUTT - TIP)                          # picture (col, row) direction, point -> butt
    PERP = np.array([-AX[1], AX[0]])                      # toward the edge side (down in the picture)
    S = (xx - TIP[0]) * AX[0] + (yy - TIP[1]) * AX[1]      # distance along the knife from the point (px)
    Q = (xx - TIP[0]) * PERP[0] + (yy - TIP[1]) * PERP[1]  # distance across (+ toward the edge)
    LEN = float(np.linalg.norm(BUTT - TIP))
    print(f"  point {TIP}, far end of the handle {BUTT}, {LEN:.0f} px long")

    # ---------------- bolster (by its brass colour, inside a zone round it)
    bz = kit.poly(M.shape, [(812, 322), (838, 296), (942, 258), (990, 330), (1040, 462), (1032, 505), (990, 560),
                            (968, 625), (920, 610), (895, 520), (858, 432)])
    bol = M & bz & (gold | ((h < 70) & (s > 0.45) & (v > 0.18)))
    bol = nd.binary_closing(bol, iterations=4) & M
    bol = nd.binary_fill_holes(bol)
    bol = kit.largest(nd.binary_opening(bol, iterations=2))

    # ---------------- blade, notch, sharp edge
    blade = kit.largest(M & ~bol & (xx < 980))
    from skimage.morphology import convex_hull_image
    pocket = convex_hull_image(blade | bol) & ~blade & ~bol
    lab, n = nd.label(pocket)
    notch_pt = (560, 872)
    dd = [np.min(np.hypot(*(np.array(np.nonzero(lab == k + 1)) - np.array(notch_pt)[:, None]))) for k in range(n)]
    notch = (lab == 1 + int(np.argmin(dd))) & (xx > 808)        # the bite itself (the hull's chord runs further)
    print(f"  finger notch: {notch.sum()} px")
    ol = kit.outline(blade)
    sline = side_of([(TIP[0], TIP[1]), (879.0, 441.0)], xx, yy)
    sharp = ol & (sline > 0) & ~nd.binary_dilation(notch, iterations=4) & ~nd.binary_dilation(bol, iterations=4)
    spine = ol & ~sharp & ~nd.binary_dilation(bol, iterations=2)
    print(f"  sharp edge: {sharp.sum()} px of outline, spine {spine.sum()} px")
    blade_geo = blade | (bol & nd.binary_dilation(blade, iterations=26))
    d_sh = nd.distance_transform_edt(~sharp).astype(np.float32)
    d_sp = nd.distance_transform_edt(~(kit.outline(blade_geo) & ~sharp)).astype(np.float32)
    sdf_b = L.sdf_of_mask(blade_geo)

    def blade_h(x, row):
        u = (x - TIP[0]) * AX[0] + (row - TIP[1]) * AX[1]
        cap = CAP_TIP + (CAP_BASE - CAP_TIP) * smoothstep(u / 560.0)
        ds = L.bilinear(d_sh, x, row); dp = L.bilinear(d_sp, x, row); sd = np.maximum(L.bilinear(sdf_b, x, row), 0)
        t = ds / np.maximum(ds + dp, 1e-3)
        wedge = 0.3 + (cap - 0.3) * t ** 0.85                                  # full flat grind
        rnd = cap * np.sqrt(np.clip(1 - (1 - np.minimum(sd, cap) / cap) ** 2, 0, 1))   # rounded spine
        return np.minimum(wedge, rnd)

    def blade_prof(sd, x, y, e):
        return blade_h(x, -y) * (sd > 0)

    # ---------------- moon mark
    moon = nd.binary_fill_holes(M & gold & (np.hypot(xx - 797, yy - 405) < 34))
    moon = kit.largest(nd.binary_opening(moon, iterations=1))
    print(f"  moon mark: {moon.sum()} px")

    # ---------------- handle zone, strands, knot, tails
    below = side_of(EDGE_LINE, xx, yy) > 0
    hzone = (xx > 900) & ~(below & (xx > 1440))
    in_hole = np.hypot(xx - EYE[0], yy - EYE[1]) < R_IN - 1
    strands = kit.poly(M.shape, STRANDS) & M & (~in_hole | (yy > EYE[1] - 2))    # in the hole: its lower half only
    strands = nd.binary_opening(strands, iterations=1)
    handle = kit.largest(M & ~bol & hzone & (xx > 960))
    knot = M & below & (((xx - KNOT[0]) / 50.0) ** 2 + ((yy - KNOT[1]) / 44.0) ** 2 < 1) & (yy < 300)
    knot = kit.largest(nd.binary_opening(knot, iterations=2))
    tails = M & below & (xx > 1250) & ~knot & ~strands
    tails = nd.binary_opening(tails, iterations=1)
    lab, n = nd.label(tails); sz = nd.sum(tails, lab, range(1, n + 1))
    tails = np.isin(lab, 1 + np.nonzero(sz > 300)[0])
    sdiv = side_of(DIVIDE, xx, yy)
    tail_l = kit.largest(tails & (sdiv > 0))             # left of (above) the dividing line
    tail_r = kit.largest(tails & (sdiv < 0))
    # the knot sits just under the tails' tops: let each tail reach a little way up behind the knot
    tail_l_geo = tail_l | (nd.binary_dilation(tail_l, iterations=8) & knot)
    tail_r_geo = tail_r | (nd.binary_dilation(tail_r, iterations=8) & knot)
    print(f"  handle {handle.sum()} px, strands {strands.sum()}, knot {knot.sum()}, tails {tail_l.sum()} + {tail_r.sum()} px")

    # pins: brass discs on the handle
    pinm = handle & gold & ~(np.hypot(xx - EYE[0], yy - EYE[1]) < R_OUT + 6)
    pinm = nd.binary_opening(pinm, iterations=2)
    lab, n = nd.label(pinm); sz = nd.sum(pinm, lab, range(1, n + 1))
    PINS = []
    for k in np.nonzero(sz > 300)[0]:
        r_, c_ = np.nonzero(lab == k + 1)
        PINS.append((c_.mean(), r_.mean(), np.sqrt(len(r_) / np.pi)))
    PINS.sort()
    print("  pins:", [(round(a), round(b), round(c, 1)) for a, b, c in PINS])

    # ---------------- handle thickness map (the hole is not cut here; the bolster continues it)
    hext = handle | bol | strands
    hext = nd.binary_fill_holes(hext)
    sdf_h = L.sdf_of_mask(hext)
    D = nd.maximum_filter(np.maximum(sdf_h, 0), size=201)
    D = nd.gaussian_filter(D, 12)
    t = np.clip(np.maximum(sdf_h, 0) / np.maximum(D, 1), 0, 1)
    PEX = 2.4
    Hh = (T_HANDLE * (1 - (1 - t) ** PEX) ** (1 / PEX) * hext).astype(np.float32)
    gy_h, gx_h = np.gradient(nd.gaussian_filter(sdf_h, 2.0))

    def handle_prof(sd, x, y, e):
        return L.bilinear(Hh, x, -y) * np.clip(sd / 1.2, 0, 1) ** 0.5

    def inset(sdf_g, tfun, k=7.0):
        """Paint round edges from a few pixels inside the outline (his rim light stays on the rim): a point low on the
        part's rounded side (its height well under the part's full thickness tfun) copies the picture further in."""
        gy_, gx_ = sdf_g
        def sq(Qv):
            x, row, z = Qv[:, 0], -Qv[:, 1], Qv[:, 2]
            hh = np.maximum(tfun(x, row), 1.0)
            zf = np.clip(np.abs(z) / hh, 0, 1)
            gx, gy = L.bilinear(gx_, x, row), L.bilinear(gy_, x, row); gl = np.maximum(np.hypot(gx, gy), 1e-6)
            sh = k * (1 - zf) ** 1.5
            return np.c_[x + gx / gl * sh, -(row + gy / gl * sh), z]
        return sq

    # ---------------- parts
    parts = []
    blade_reg = blade & ~nd.binary_dilation(moon, iterations=2)
    bp = plate_z("blade", blade_geo, blade_prof, 0.9, blade_reg, 1900, [(P.det, 0.35)], game_step=5.0)
    d_moon = nd.distance_transform_edt(~moon).astype(np.float32)
    def blade_sq(Qv):         # the back of the blade behind the mark copies the steel a little nearer the point,
        x, row, z = Qv[:, 0], -Qv[:, 1], Qv[:, 2]          # along the wavy bands (the mark is on one side only)
        wgt = smoothstep((16.0 - L.bilinear(d_moon, x, row)) / 12.0) * (z < 0)
        return np.c_[x - 70.0 * wgt * AX[0], -(row - 70.0 * wgt * AX[1]), z]
    bp.squeeze = blade_sq
    parts.append(bp)

    def moon_z(V):
        return blade_h(V[:, 0], -V[:, 1]) - 0.2
    parts.append(plate_z("moon", moon, kit.round_prof(1.6), 0.35, moon, 120, [(P.det, 0.25)], zfn=moon_z,
                         game_step=1.5))

    # bolster: steep bevel to the blade at its front, rounded block behind
    d_front = nd.distance_transform_edt(~nd.binary_dilation(blade, iterations=1)).astype(np.float32)
    sdf_bo = L.sdf_of_mask(bol)
    def bol_h(x, row):
        df = L.bilinear(d_front, x, row); sd = np.maximum(L.bilinear(sdf_bo, x, row), 0)
        T = 15.0 + (T_BOLSTER - 15.0) * smoothstep(df / 34.0)
        R = 42.0
        return T * (1 - (1 - np.minimum(sd, R) / R) ** 2.2) ** (1 / 2.2)
    bolp = plate_z("bolster", bol, lambda sd, x, y, e: bol_h(x, -y) * (sd > 0), 0.7, bol, 800, [(P.det, 0.9)],
                   game_step=3.0)
    bolp.squeeze = inset(np.gradient(nd.gaussian_filter(sdf_bo, 2.0)),
                         lambda x, row: 15.0 + (T_BOLSTER - 15.0) * smoothstep(L.bilinear(d_front, x, row) / 34.0), 10.0)
    parts.append(bolp)

    # handle: cut at the eyelet (the ring covers the cut) and reaching a little way into the bolster
    hole = np.hypot(xx - EYE[0], yy - EYE[1]) < R_OUT - 6
    handle_geo = (handle | strands | (bol & nd.binary_dilation(handle, iterations=22))) & hext & ~hole
    handle_geo = nd.binary_fill_holes(handle_geo | hole) & ~hole
    pin_any = np.zeros_like(M)
    for (pc, pr, prr) in PINS:
        pin_any |= np.hypot(xx - pc, yy - pr) < prr + 3
    handle_reg = handle & ~strands & ~(np.hypot(xx - EYE[0], yy - EYE[1]) < R_OUT + 3) & ~pin_any & (sdf_h > 3)
    handle_reg &= ~((sdf_h < 16) & (xx > 1590) & (yy > 140))     # the wood hidden under the strands: not the rim light
    hp = plate_z("handle", handle_geo, handle_prof, 1.1, handle_reg, 2200, [(P.det, 0.6)], game_step=6.0)
    hp.squeeze = inset((gy_h, gx_h), lambda x, row: np.full_like(x, T_HANDLE), 18.0)
    parts.append(hp)

    for k, (pc, pr, prr) in enumerate(PINS):
        for side, sg in (("f", 1), ("b", -1)):
            z0 = float(L.bilinear(Hh, np.array([pc]), np.array([pr]))[0]) - 1.2
            c = [pc, -pr, sg * z0]
            Vp, Fp = L.ellipsoid(c, [prr, prr, 4.2], n=96)
            reg = M & (np.hypot(xx - pc, yy - pr) < prr - 1.5)
            parts.append(L.Part(f"pin{k}{side}", Vp, Fp, fill="through", region=reg, budget=100, relief=[(P.det, 0.2)],
                                game=lambda c=c, prr=prr: L.ellipsoid(c, [prr, prr, 4.2], n=12)))

    # eyelet: a brass ring following the handle's curve on both faces, lining the hole
    ring = (np.hypot(xx - EYE[0], yy - EYE[1]) >= R_IN) & (np.hypot(xx - EYE[0], yy - EYE[1]) <= R_OUT)
    ring_reg = ring & gold & ~strands
    Ve, Fe = eyelet_mesh(Hh, 480, 26, 8)
    parts.append(L.Part("eyelet", Ve, Fe, fill="through", region=ring_reg, budget=400, relief=[(P.det, 0.3)],
                        game=lambda: eyelet_mesh(Hh, 22, 3, 2)))

    # ribbon strands through the eyelet: on his painted side as painted, dipping into the hole; one down the back
    Hs = nd.gaussian_filter(nd.maximum_filter(Hh, size=9), 2.0).astype(np.float32)
    def strand_z(V):
        x, row = V[:, 0], -V[:, 1]
        r = np.hypot(x - EYE[0], row - EYE[1])
        dip = smoothstep((r - 6.0) / (R_IN - 6.0))          # inside the hole the ribbon goes through to the back
        return (L.bilinear(Hs, x, row) + RIB + 1.5) * np.where(r < R_IN, dip, 1.0)
    rprof = kit.round_prof(RIB)
    parts.append(plate_z("strands_front", strands, rprof, 0.5, strands, 420, [(P.det, 0.5)], zfn=strand_z,
                         game_step=2.5))
    parts.append(plate_z("strands_back", strands, rprof, 0.7, strands, 260, [(P.det, 0.3)], zfn=strand_z,
                         mirror=True, game_step=3.0))

    # knot and tails (charm)
    parts.append(plate_z("knot", knot, kit.round_prof(24.0), 0.6, knot, 300, [(P.det, 2.2)], game_step=2.5))

    def tail_z(spec):
        def f(V):
            tt, acr = along(spec["path"], V[:, 0], -V[:, 1])
            idx = np.arange(len(spec["path"]))
            zc = np.interp(tt, idx, spec["zc"]); tw = np.radians(np.interp(tt, idx, spec["tw"]))
            return zc + acr * np.tan(tw)
        return f
    parts.append(plate_z("tail_left", tail_l_geo, rprof, 0.95, tail_l, 700, [(P.det, 0.6)], zfn=tail_z(TAIL_L),
                         game_step=4.0))
    parts.append(plate_z("tail_right", tail_r_geo, rprof, 0.95, tail_r, 700, [(P.det, 0.6)], zfn=tail_z(TAIL_R),
                         game_step=4.0))

    # ---------------- debug picture of the parts
    dbg = (P.R.astype(np.float32) * 0.45).astype(np.uint8)
    for m_, col in [(blade_geo, (120, 120, 255)), (bol, (255, 200, 0)), (handle_geo, (255, 60, 60)),
                    (strands, (0, 255, 255)), (knot, (0, 255, 0)), (tail_l, (255, 0, 255)), (tail_r, (255, 255, 255)),
                    (moon, (255, 128, 0)), (sharp, (0, 255, 0)), (notch, (0, 128, 255)), (pin_any, (255, 255, 0))]:
        dbg[kit.outline(m_) if m_ is not sharp else m_] = col
    Image.fromarray(dbg).save(os.path.join(SCR, "parts_debug.png"))

    # ---------------- points and the turn upright
    s_bol_rear = float(np.percentile(S[bol], 97))
    s_grip = (s_bol_rear + LEN) / 2
    band = handle & (np.abs(S - s_grip) < 1.5)
    qq = Q[band]
    q_mid = (qq.min() + qq.max()) / 2
    GP = TIP + AX * s_grip + PERP * q_mid
    print(f"  grip point {GP.round(1)} (half way from the bolster's back, {s_bol_rear:.0f} px, to the end, {LEN:.0f} px)")
    # blade base: the middle of the blade where it leaves the bolster
    fr = blade & nd.binary_dilation(bol, iterations=2)
    qf = Q[fr]
    sb = float(np.median(S[fr]))
    BASE = TIP + AX * sb + PERP * (qf.min() + qf.max()) / 2
    # half width of the blade just in front of the notch
    nf = float(S[notch].min()) - 8
    sl = blade & (np.abs(S - nf) < 1.5)
    hw_base = (Q[sl].max() - Q[sl].min()) / 2

    scale = LENGTH_M / LEN
    v_up = np.array([-AX[0], AX[1]])                       # point direction in build units (x, y = -row)
    th = np.pi / 2 - np.arctan2(v_up[1], v_up[0])
    Rz = np.array([[np.cos(th), -np.sin(th), 0], [np.sin(th), np.cos(th), 0], [0, 0, 1.0]])
    FLIP = np.diag([-1.0, 1.0, -1.0])                      # half turn round Y: the edge faces +X
    ROT = FLIP @ Rz
    origin = np.array([GP[0], -GP[1], 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    pivot = np.array([KNOT[0], -KNOT[1], 0.0])
    tc = np.array([xx[tail_l | tail_r].mean(), yy[tail_l | tail_r].mean()])   # where the tails' weight is
    rest = ROT @ L.normalize(np.array([tc[0] - KNOT[0], -(tc[1] - KNOT[1]), 0.0]))   # knot -> that, as built
    base_b = np.array([BASE[0], -BASE[1], 0.0]); tip_b = np.array([TIP[0], -TIP[1], 0.0])
    edge_dir = ROT @ np.array([PERP[0], -PERP[1], 0.0])
    print(f"  turned {np.degrees(th):.2f} deg; the cutting edge now faces {np.round(edge_dir, 3)}")
    cm = lambda px: round(px * scale * 100, 1)
    hw = (Q[handle & (np.abs(S - s_grip) < 1.5)].max() - Q[handle & (np.abs(S - s_grip) < 1.5)].min())
    extra = dict(pic_view=dict(roll=round(float((np.degrees(th) + 180) % 360 - 180), 3), back=1),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_half_width_base_m=round(float(hw_base * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 charm_pivot=w(pivot), charm_rest_direction=[round(float(x), 3) for x in rest],
                 catalog_id="01", owner="anyone (sold at the Moon Faire)", kind="utility knife", group_label="Knives",
                 origin=("The grip point: on the handle's centre line half way between the back of the bolster and the "
                         "end of the handle, by the middle pin, the middle of the hand. The point is up (+Y); the "
                         "cutting edge faces +X; his painted side faces -Z. The ribbon's knot and tails (charm) have "
                         "their own origin at the middle of the knot, where the tails hang from."),
                 size_note=(f"24 cm from the point to the end of the handle (proposal). Blade {cm(np.linalg.norm(tip_b - base_b))} cm "
                            f"from the bolster to the point, {cm(2 * hw_base)} cm wide, 3 mm thick at the spine; handle "
                            f"{cm(LEN - s_bol_rear)} cm long, {cm(hw)} cm tall at the grip and 2 cm thick; bolster 2.1 cm thick. "
                            f"The ribbon hangs about {cm(838 - 258)} cm below the knot."))
    weights = {"blade": 2.0, "moon": 4.0, "bolster": 1.6, "handle": 1.0, "eyelet": 2.5, "strands_front": 1.4,
               "strands_back": 0.6, "knot": 1.4, "tail_left": 1.0, "tail_right": 1.0}
    weights.update({p.name: 2.0 for p in parts if p.name.startswith("pin")})
    charm = ["knot", "tail_left", "tail_right"]
    finish_weighted(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin,
                    groups={"blade": ["blade", "moon"], "charm": charm, "hilt": None}, weights=weights, rot=ROT,
                    pivots={"charm": pivot}, extra=extra, t0=t0)


if __name__ == "__main__":
    main()
