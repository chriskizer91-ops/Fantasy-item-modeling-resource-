"""04 Owl-Hush Knife: sculpt, paint, bake.

How his picture was read (the picture turned 116 degrees clockwise so the point is straight up and the owl's
head at the bottom; all numbers below are pixels of that upright picture, where the knife is 1,871 px from
the point to the bottom of the owl's head; at 32 cm one pixel is 0.171 mm):
  blade      a slender dagger blade, 17.3 cm of bare steel, 2.6 cm at its widest. DOUBLE-EDGED: the point sits
             on the blade's middle line, both long edges taper in nearly straight lines to it, and both carry a
             thin bright ground bevel (gold light along one, a fainter cool line along the other). The one on the
             right of the upright picture (the edge lit gold along its whole length) is the "edge" for the
             effects, toward +X. On the other edge, 2.6 cm above the guard, a small rounded notch where the
             sharpening stops; below it a short unsharpened flat (rounded, as thick as the blade). Section: a
             flattened diamond, 5.2 mm thick at the guard thinning to about 1 mm near the point, sharp at both
             edges. The pale lilac-silver feather down the middle (quill and soft barbs, from near the guard
             almost to the point) is inlaid in a shallow relief (about 0.2 mm), its quill on the middle ridge.
  guard      two owl wings in warm bronze-gold with lilac feathers, one each side, curving toward the point
             and ending in hooked tips (the right one reaches higher, as painted), cut from the picture's own
             outline as one rounded piece with the collar between them. The wings are 8.4 mm thick at the root,
             thinning to 4.3 mm at the hooked tips, with fully rounded edges; the layered feathers (small
             rows near the root, longer ones toward the tips) are raised from the picture's light and dark.
             The collar where the blade enters, with its engraved leaves and the pointed top that runs up onto
             the blade, is 5.8 mm thick at its top and swells to 2.1 cm at the bottom where it meets the grip.
  painting   the painted blade and guard sit 20 px (3.5 mm) right of the grip's middle line (a quirk of the
             painting, like the spear's head): they are built and painted as drawn, then moved onto the grip's
             line so the knife is straight.
  ferrule    the thin bronze ring between the guard and the grip, turned.
  grip       pale birch bark (cream, short dark dashes), round, 2.2 to 2.5 cm under the straps, swelling a little in
             the middle as painted; the plum leather straps crossing in X's over it (and the band of strap at
             the top and the wrap round the neck) stand 1.1 mm proud, raised from the picture's plum colour.
  knot       the plum cord knot on the neck, cut from the picture's outline as one rounded lump (7 mm deep).
  ring       the bronze ring with the braided band above the owl's head, turned.
  owl head   an egg-shaped carved head, 3.4 cm across (wider than the grip), turned round the grip's line,
             nine tenths as deep as wide, with the face flattened toward his painted side as an owl's facial
             disc is. The two facial discs are shallow dishes, the eyes stand out as domes, the small beak
             stands 2.6 mm proud; the feathering is raised from the picture. The face looks out of his painted
             side (+Z), turned as painted (the owl's crown is toward the bottom right of the upright picture).
             The back of the head is NOT a copy of the face: it is painted in rings of the brown and cream barred
             feathers of the head's right-hand rim, rings that close at the middle of the back, so it reads as
             the back of a feathered head. Seen points near the outline are painted from 7 px inside it (his
             blue rim light is in the outermost pixels).
  glow       the two amber eyes glow softly (his prompt: "two glowing amber eyes"): a glow map on the eyes only,
             as strong as the picture's amber is bright.
  charm      the cords tied in the knot, two short plum cords, each with a gold bead (with gold end caps) and a
             barred owl feather (bands of brown and cream, a pale quill raised along it). The two feathers are
             separate pieces with the gap between them open; each is 1.2 mm thick. The charm lies where he painted
             it, in the knife's middle plane beside the grip and the owl's head (the two feathers 0.7 mm either
             side of the plane so they never touch). Its material is connected from the knot outward: each cord
             starts at the knot and runs on into its bead, the bead's caps sit in it, and the feather's quill
             runs into the bead. Nothing starts inside the knife: away from the knot the charm is at least
             1.8 mm from it (live physics, written separately, makes it dangle). It is the "charm" node, with its
             origin where the cords leave the knot.
Size (proposal): 32 cm from the point to the bottom of the owl's head, every proportion of his picture kept (his
"looks better do that": a longer knife rather than a thicker grip); the hanging feathers are extra.
Grip point (proposal): on the grip's middle line halfway between the bronze ferrule and the neck wrap, the
middle of the strapped grip where the hand closes.
Origin: the grip point is 0,0,0; the point is up (+Y); the flat of the blade faces +Z, his painted side;
the gold-lit edge faces +X (the other edge, with the notch, faces -X).
Nodes: "blade" (the steel only, including the part hidden in the collar), "charm" (cords, beads, feathers,
origin at the knot), "hilt" (everything else).
"""
import os, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import kit, lib17 as L

NAME, TITLE = "04-owl-hush-knife", "Owl-Hush Knife"
LENGTH_M = 0.32               # proposal (his "looks better do that", Dec 8): point to the bottom of the owl's head
MM = LENGTH_M / (1957.0 - 86.0) * 1000   # millimetres per picture pixel (0.171)
ANG, CEN, PAD = -116.0, (900, 450), 600
SCR = "/home/claude/work/fw04/04-owl-hush-knife"
DRAFT = os.environ.get("SCULPT_LIN", "1") != "1"

# landmarks (upright picture)
TIP_ROW = 86.0
BASE_ROW = 1095.0            # where the bare blade leaves the collar at its sides
NOTCH_ROW = 945.0            # the left edge is sharp above this, a rounded flat below
GRIP_ROWS = (1240.0, 1696.0) # ferrule bottom to the top of the neck wrap
KNOT = np.array([1386.0, 1718.0])   # the charm's origin: where the cords leave the knot (its outer side)
EYES = [((1503.0, 1847.0), 16.0), ((1446.0, 1892.0), 14.5)]
BEAK = [(1419, 1813), (1432, 1818), (1446, 1830), (1459, 1846), (1458, 1861), (1446, 1856), (1435, 1846), (1426, 1830)]
DISCS = [((1505.0, 1849.0), 58.0), ((1449.0, 1900.0), 52.0)]
Z_A, Z_B = -4.0, 4.0          # the two feathers lie in the middle plane, 0.7 mm either side of it, so they never touch


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def const(v):
    return lambda row: np.full_like(np.asarray(row, float), float(v))


def inset_paint(p, cen, rad, inset):
    """(from the spear) A turned part takes its paint from a little inside the picture's outline, so the
    painting's rim light is not smeared round the hidden side."""
    def sq(Q):
        row = -Q[:, 1]; c = cen(row); r = np.maximum(rad(row), 1.0)
        k = np.clip((r - inset) / r, 0.4, 1.0)
        return np.c_[c + k * (Q[:, 0] - c), Q[:, 1], Q[:, 2]]
    p.squeeze = sq
    return p


def slab_walled(mask, origin_rc, step, profile):
    """(from the axe) Like lib17.slab, but the outline keeps its thickness and front and back are joined by a
    straight wall: a light game mesh for a thin flat part that thinning would swallow."""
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


def walled_game(mask, step, prof, budget, zoff=0.0):
    r_, c_ = np.nonzero(mask); r0, c0 = r_.min() - 4, c_.min() - 4
    def g():
        V, F = slab_walled(mask[r0:r_.max() + 5, c0:c_.max() + 5], (r0, c0), step, prof)
        V[:, 2] += zoff
        return L.simplify(V, F, budget)
    return g


def edge_paint(p, mask, Tfn, inset):
    """A rounded flat piece takes the paint of its rounded edge from a few px inside the picture's outline
    (the outermost pixels are his dark edge line and rim light): a point on the edge (half way between front
    and back) copies the picture `inset` px further in; points on the front or back faces copy in place."""
    sdf = L.sdf_of_mask(mask); gy, gx = np.gradient(sdf)
    def sq(Q):
        x, row, z = Q[:, 0], -Q[:, 1], Q[:, 2]
        T = np.maximum(Tfn(x, row), 0.5)
        f = np.clip(1 - np.abs(z - getattr(p, "z0", 0.0)) / T, 0, 1) ** 1.5
        gxv, gyv = L.bilinear(gx, x, row), L.bilinear(gy, x, row); gl = np.maximum(np.hypot(gxv, gyv), 1e-6)
        sd = L.bilinear(sdf, x, row)
        sh = np.clip(inset - sd, 0, inset) * f
        return np.c_[x + gxv / gl * sh, -(row + gyv / gl * sh), z]
    p.squeeze = sq
    return p


def seg_dist(x, y, p0, p1):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = p1 - p0
    t = np.clip(((x - p0[0]) * d[0] + (y - p0[1]) * d[1]) / (d @ d), 0, 1)
    return np.hypot(x - p0[0] - t * d[0], y - p0[1] - t * d[1])


def finish_weighted(name, title, group, parts, cam, shape, pic, scale, origin, groups, weights, rot=np.eye(3),
                    pivots=None, extra=None, t0=None, post=None):
    """(from the spear) kit.finish_nodes, but the texture is shared out by weight (busy parts get more texture
    per centimetre) and colours are baked from the sculpt's un-raised surface, so raised straps, quills and
    feathers keep their colour; the relief stays in the surface direction (the normal map)."""
    t0 = t0 or time.time()
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    L.paint(parts, cam, shape, tol=3.0, log=lambda *a: None)
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)
    L.colours(parts, pic)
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
    per = {p.name: (int(p.ntri), int(p.game_tris)) for p in parts}
    json.dump(per, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    print(str(info))
    return info


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = kit.Pic("04-owl-hush-knife.png", angle=ANG, center=CEN, pad=PAD, thr=14, name=NAME)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    det2 = L.detail_map(P.R, M, 2.0, 9.0)             # feather-sized light and dark (wings)
    gold = M & (h > 15) & (h < 55) & (s > 0.3) & (v > 0.35)
    plum = M & ((h > 285) | (h < 8)) & (s > 0.40)

    # ---------------- the grip's middle line (straight, upright)
    gr_ = np.arange(1250, 1680)
    mids = []
    for r in gr_:
        xs = np.nonzero(M[r, 1395:1600])[0] + 1395
        mids.append((xs.min() + xs.max()) / 2)
    HC = float(np.median(mids))
    hc = const(HC)
    bmid = np.median([(np.nonzero(M[r, 1380:1600])[0][[0, -1]] + 1380).mean() for r in range(300, 900)])
    SHIFT = HC - bmid
    print(f"  grip line at column {HC:.1f}; blade middle at {bmid:.1f}; blade and guard moved {SHIFT:.1f} px")

    parts = []
    # ---------------- blade
    arch = lambda c: np.interp(c, [1380, 1430, 1450, 1470, 1490, 1507, 1530, 1550, 1575, 1620],
                               [1104, 1102, 1096, 1083, 1062, 1043, 1074, 1087, 1098, 1104])
    blade_vis = kit.largest(M & (rows < arch(cols)) & (cols > 1400) & (cols < 1586) & (rows < 1106))
    lo_l, lo_r = np.nonzero(blade_vis[1084])[0][[0, -1]]
    blade_geo = blade_vis | ((rows >= 1080) & (rows <= 1150) & (cols >= lo_l) & (cols <= lo_r))
    bmidc = 0.5 * (lo_l + lo_r)
    outl = kit.outline(blade_geo)
    sharp = outl & (((cols > bmid) & (rows < 1080)) | ((cols < bmid) & (rows < NOTCH_ROW)))
    dsh = nd.distance_transform_edt(~sharp).astype(np.float32)
    sdf_b = L.sdf_of_mask(blade_geo)
    rws = np.arange(int(TIP_ROW), 1151)
    D = nd.uniform_filter1d(np.array([max(sdf_b[r][blade_geo[r]].max(), 1.0) if blade_geo[r].any() else 1.0 for r in rws]), 9)
    Dr = lambda row: np.interp(row, rws, D)
    cap = lambda row: np.interp(row, [TIP_ROW, 300, 1100], [3.0, 6.5, 15.2])   # half thickness (px): 4.4 mm at the guard
    EDGE = 0.35

    def blade_wedge(x, row):
        t = np.clip(L.bilinear(dsh, x, row) / np.maximum(Dr(row), 1.0), 0, 1)
        return EDGE + (cap(row) - EDGE) * t ** 0.8

    def blade_prof(sd, x, y, e):
        row = -y; c = cap(row)
        rnd = c * np.sqrt(np.clip(1 - (1 - np.minimum(sd, c) / c) ** 2, 0, 1))
        return np.minimum(blade_wedge(x, row), rnd)
    feather_b = blade_vis & (v > 0.42) & (s < 0.42) & ((h > 220) | (h < 15))
    feather_b &= np.abs(cols - bmidc) < 0.72 * np.interp(rows, rws, D) + 4
    fade = np.clip(sdf_b / 10.0, 0, 1)
    fea_relief = nd.gaussian_filter(feather_b.astype(np.float32), 1.0) * fade
    det_b = P.det * fade
    blade = kit.plate("blade", blade_geo, blade_prof, 0.8, blade_vis, 1300, [(det_b, 0.35), (fea_relief, 1.1)])
    blade.game = walled_game(blade_geo, 5.0, lambda sd, x, y, e: blade_wedge(x, -y), 1300)
    parts.append(blade)
    print(f"  blade: sharp edge {sharp.sum()} px of {outl.sum()} px of outline; widest {2 * D.max() * MM:.1f} mm")

    # ---------------- guard: both wings and the collar, one rounded piece cut from the outline
    lim = np.where(np.abs(cols - HC) < 74, 1222, 1238)
    guard = kit.largest(M & ~nd.binary_dilation(blade_vis, iterations=1) & (rows >= 880) & (rows <= lim))
    GC = bmid

    def guard_T(x, row):
        dx = np.abs(x - GC)
        Tc = np.interp(row, [1040, 1100, 1160, 1222], [17.0, 30.0, 50.0, 62.0])
        Tw = np.interp(dx, [70, 120, 235], [24.5, 22.0, 12.5])
        w = smoothstep((100 - dx) / 35.0)
        return Tw + (Tc - Tw) * w

    def guard_prof(sd, x, y, e):
        T = guard_T(x, -y)
        return T * np.sqrt(np.clip(1 - (1 - np.minimum(sd, T) / T) ** 2, 0, 1))
    g_part = kit.plate("guard", guard, guard_prof, 0.68, guard, 2300, [(P.det, 1.1), (det2, 2.6)])
    parts.append(edge_paint(g_part, guard, guard_T, 7.0))

    # ---------------- ferrule, grip, ring (turned round the grip line)
    fr_c, fr_r = kit.row_table(P, 1214, 1246, colmask=(cols > 1405) & (cols < 1570), smooth_c=1, smooth_r=3)
    fer_reg = M & (rows >= 1223) & (rows <= 1246) & (np.abs(cols - HC) < 69) & gold
    parts.append(inset_paint(kit.turned("ferrule", 1216, 1246, hc, lambda r: np.minimum(fr_r(r), 70.0), fer_reg, 160,
                                        [(P.det, 0.8)], ends=(2.0, 2.0), step=0.4, n_theta=320, game_theta=16),
                             hc, lambda r: np.minimum(fr_r(r), 70.0), 3.0))
    rr = np.arange(1236, 1753)
    rad_o = []
    for r in rr:
        xs = np.nonzero(M[r, 1395:1600])[0] + 1395
        rad_o.append((xs.max() - HC) if r > 1690 else (xs.max() - xs.min()) / 2)
    rad_o = np.array(rad_o, float)
    base = nd.uniform_filter1d(nd.minimum_filter1d(rad_o, 71), 61, mode="nearest") - 2.0
    base = np.clip(base, 62.0, 74.0)
    grad = lambda row: np.interp(row, rr, base)
    grip_reg = M & (rows >= 1240) & (rows <= 1752) & (np.abs(cols - HC) <= grad(rows) + 6) & ~((cols < 1440) & (rows > 1692))
    strap = nd.gaussian_filter((plum & grip_reg).astype(np.float32), 1.3)
    parts.append(inset_paint(kit.turned("grip", 1236, 1752, hc, grad, grip_reg, 900, [(P.det, 1.3), (strap, 6.5)],
                                        ends=(0.0, 0.0), step=0.7, n_theta=320, game_theta=18), hc, grad, 9.0))
    print(f"  grip: {2 * grad(1300) * MM:.1f} to {2 * base.max() * MM:.1f} mm across the bark, straps {6.5 * MM:.1f} mm proud")
    rg_c, rg_r = kit.row_table(P, 1746, 1796, colmask=(cols > 1392) & (cols < 1600), smooth_c=1, smooth_r=5)
    ring_r = lambda r: np.clip(rg_r(r), 76.0, 90.0)
    ring_reg = M & (rows >= 1748) & (rows <= 1794) & (np.abs(cols - HC) < 86) & ~((cols < 1440) & (rows < 1752))
    parts.append(inset_paint(kit.turned("ring", 1745, 1795, hc, ring_r, ring_reg, 300, [(P.det, 1.3)],
                                        ends=(2.5, 2.0), step=0.4, n_theta=360, game_theta=20), hc, ring_r, 3.0))

    # ---------------- knot: one rounded lump cut from the outline
    knot = kit.largest(M & (rows >= 1694) & (rows <= 1752) & (cols >= 1386) & (cols <= 1440) &
                       ~((cols > 1426) & (np.abs(cols - HC) < grad(rows) - 2)))
    kn = kit.plate("knot", knot, kit.round_prof(21.0), 0.5, knot, 160, [(P.det, 1.2)], fill="through")
    parts.append(edge_paint(kn, knot, lambda x, row: np.full_like(x, 21.0), 4.0))

    # ---------------- owl head
    hd_r = []; hr = np.arange(1782, 1958)
    for r in hr:
        xs = np.nonzero(M[r, 1380:1600])[0] + 1380
        hd_r.append((xs.max() - xs.min()) / 2 if len(xs) else 1.0)
    hd_r = np.array(hd_r, float); hd_r[hr < 1797] = hd_r[hr == 1797][0] - 6.0   # the top sits inside the ring
    hd_r = nd.uniform_filter1d(hd_r, 5, mode="nearest")
    hrad = lambda row: np.interp(row, hr, hd_r)
    SQZ, FACE = 0.92, 0.70           # depth / width; the face is flattened at FACE of the depth

    def head_radius(S, T):
        row = -S
        r = hrad(row)
        eb = 10.0
        r = r - eb * (1 - np.sqrt(np.clip(1 - (np.clip(row - (1957 - eb), 0, eb) / eb) ** 2, 0, 1)))
        r = r / np.sqrt(np.cos(T) ** 2 / SQZ ** 2 + np.sin(T) ** 2)
        zf = FACE * SQZ * hrad(row)
        c = np.cos(T)
        lim_ = np.where(c > 0.05, zf / np.maximum(c, 0.05), 1e6)
        k = 7.0
        return np.maximum(-k * np.log(np.exp(-r / k) + np.exp(-lim_ / k)), 0.5)   # smooth: the rounder of the two

    def head_make(rw, nt):
        V, F = L.revolve(-rw, head_radius, np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=nt)
        V[:, 0] += HC
        return V, F
    Vh, Fh = head_make(np.arange(1782, 1957.01, 0.4), 400)
    head_reg = M & (rows >= 1794) & (rows <= 1958) & (cols > 1380) & (cols < 1600)

    HCY = 1872.0                     # the head's middle (picture row)
    angs = np.radians(np.arange(-180.0, 180.5, 1.0)); Rout = []
    for a_ in angs:                  # distance from the middle to the outline, all round
        t_ = np.arange(0, 140, 0.5)
        cc_ = np.clip(np.round(HC + t_ * np.cos(a_)).astype(int), 0, M.shape[1] - 1)
        rr2 = np.clip(np.round(HCY - t_ * np.sin(a_)).astype(int), 0, M.shape[0] - 1)
        ins = head_reg[rr2, cc_]
        Rout.append(t_[ins].max() if ins.any() else 80.0)
    Rout = nd.uniform_filter1d(np.array(Rout), 5, mode="wrap")
    Rf = lambda a_: np.interp(a_, angs, Rout)
    PS0, SPAN = np.radians(-44.0), np.radians(90.0)   # the barred stretch of the right-hand rim (360/90 even: no seam)

    def head_map(Q):                 # hidden points: rings of the rim's barred feathers round the back of the head
        dx, dy, dz = Q[:, 0] - HC, Q[:, 1] + HCY, Q[:, 2]
        n = np.sqrt(dx ** 2 + dy ** 2 + dz ** 2) + 1e-9
        th = np.arccos(np.clip(-dz / n, -1, 1))        # 0 at the middle of the back, 90 degrees at the outline
        psi = np.arctan2(dy, dx)                        # round the outline, as in the picture
        f = (psi - PS0) / SPAN
        ps2 = PS0 + SPAN * (1 - np.abs((f % 2) - 1))     # every direction copies the barred stretch (mirrored)
        pc = PS0 + 0.5 * SPAN
        ps2 = pc + (ps2 - pc) * np.clip(th / (np.pi / 2), 0, 1) ** 1.4   # the rings close at the middle of the back
        q = (np.pi / 2 - th) / 0.32 + 0.3 * np.sin(3 * psi) * np.clip(th / 0.8, 0, 1)
        inset = 5.0 + 10.0 * (1 - np.abs((q % 2) - 1))  # ring by ring, between the rim light and the facial disc
        r2 = np.maximum(Rf(ps2) - inset, 4.0)
        return np.c_[HC + r2 * np.cos(ps2), r2 * np.sin(ps2) - HCY, dz]

    def head_sq(Q):                  # seen points near the outline: paint from 7 px inside (his rim light is there)
        dx, dy = Q[:, 0] - HC, Q[:, 1] + HCY
        r = np.hypot(dx, dy) + 1e-9
        zf = np.clip(Q[:, 2] / (SQZ * np.maximum(hrad(-Q[:, 1]), 1.0)), 0, 1)
        k = np.clip((r - 7.0 * (1 - np.clip(zf / 0.45, 0, 1))) / r, 0.5, 1.0)
        return np.c_[HC + dx * k, dy * k - HCY, Q[:, 2]]
    ys_, xs_ = rows, cols
    dish = np.zeros(M.shape, np.float32); eyes = np.zeros(M.shape, np.float32)
    for (cx, cy), rd in DISCS:
        d = np.hypot(xs_ - cx, ys_ - cy) / rd
        dish = np.minimum(dish, -np.clip(1 - d ** 2, 0, 1))
    for (cx, cy), re in EYES:
        d = np.hypot(xs_ - cx, ys_ - cy) / re
        eyes = np.maximum(eyes, np.sqrt(np.clip(1 - d ** 2, 0, 1)))
    beak = nd.gaussian_filter(kit.poly(M.shape, BEAK).astype(np.float32), 2.5)
    head = L.Part("owl_head", Vh, Fh, fill="map", region=head_reg, budget=1200,
                  relief=[(P.det, 1.2), (dish * M, 5.0), (eyes * M, 7.0), (beak * M, 15.0)],
                  game=lambda: head_make(np.linspace(1782, 1957, 30), 22))
    head.mapfn = head_map
    head.squeeze = head_sq
    parts.append(head)

    # ---------------- charm: cords, beads with caps, two feathers
    charm = []
    BEADS = {"A": (np.array([1288.0, 1706.0]), 15.5, Z_A), "B": (np.array([1339.0, 1685.0]), 16.5, Z_B)}
    CORDS = {"A": [(1387, 1723), (1380, 1723), (1360, 1721), (1335, 1718), (1308, 1714)],
             "B": [(1387, 1712), (1381, 1706), (1372, 1699), (1357, 1693)]}
    TIPS = {"A": np.array([1062.0, 1462.0]), "B": np.array([1155.0, 1455.0])}
    cord_m = np.zeros(M.shape, bool)
    for k in "AB":
        pts = np.array(CORDS[k], float)
        tt = np.linspace(0, 1, 400)
        cu = np.c_[np.interp(tt, np.linspace(0, 1, len(pts)), pts[:, 0]), np.interp(tt, np.linspace(0, 1, len(pts)), pts[:, 1])]
        bc, br, bz = BEADS[k]
        tt_ = np.clip((pts[0, 0] - cu[:, 0]) / (pts[0, 0] - pts[-1, 0]), 0, 1)
        zz = bz * tt_ ** 0.7                       # the cords leave the knot heading back at once
        path = np.c_[cu[:, 0], -cu[:, 1], zz]
        into = np.linspace(path[-1], np.array([bc[0], -bc[1], bz]), 30)[1:]       # the cord runs on into the bead
        path = np.r_[path, into]
        reg = M & (np.min([seg_dist(cols, rows, a, b) for a, b in zip(pts[:-1], pts[1:])], axis=0) < 6) & (cols < 1395)
        cord_m |= reg
        Vc, Fc = L.tube(path, 5.6, n_around=40)
        p = L.Part(f"cord_{k}", Vc, Fc, fill="nearest", region=reg, budget=110, relief=[(P.det, 0.7)],
                   game=lambda path=path: L.tube(np.r_[path[:-1:40], path[-1:]], 5.6, n_around=7))
        parts.append(p); charm.append(p.name)
        # bead: a gold ball on the cord's line, with a gold cap at each end
        dvec = L.normalize(np.array([pts[-1, 0] - pts[-2, 0], -(pts[-1, 1] - pts[-2, 1]), 0.0]))
        if k == "B":
            dvec = L.normalize(np.array([bc[0] - pts[-1, 0], -(bc[1] - pts[-1, 1]), 0.0]))
        c3 = np.array([bc[0], -bc[1], bz])
        axes = np.array([np.cross(dvec, [0, 0, 1.0]), dvec, [0, 0, 1.0]])      # rows: local x, y (along the cord), z
        Vb, Fb_ = L.ellipsoid(np.zeros(3), [br, br * 0.92, br], n=128)
        Vb = Vb @ axes + c3
        breg = M & (np.hypot(cols - bc[0], rows - bc[1]) < br - 1.5)
        pb = L.Part(f"bead_{k}", Vb, Fb_, fill="nearest", region=breg, budget=90, relief=[(P.det, 0.5)],
                    game=lambda axes=axes, c3=c3, br=br: ((lambda VF: (VF[0] @ axes + c3, VF[1]))(L.ellipsoid(np.zeros(3), [br, br * 0.92, br], n=10))))
        parts.append(pb); charm.append(pb.name)
        for side, sg in (("in", -1), ("out", 1)):
            cc = c3 + dvec * sg * br * 0.95
            cpath = np.array([cc - dvec * 3.5, cc, cc + dvec * 3.5])
            rr_cap = br * 0.62
            Vk, Fk = L.tube(np.linspace(cpath[0], cpath[-1], 12), rr_cap, n_around=64)
            creg = M & (np.hypot(cols - (bc[0] + dvec[0] * sg * br), rows - (bc[1] - dvec[1] * sg * br)) < 8)
            pk = L.Part(f"cap_{k}_{side}", Vk, Fk, fill="nearest", region=creg if creg.any() else breg, budget=40,
                        relief=[], game=lambda cpath=cpath, rr_cap=rr_cap: L.tube(cpath[[0, -1]], rr_cap, n_around=8))
            parts.append(pk); charm.append(pk.name)

    # feathers: split between the two quills; each a thin flat piece in the knife's middle plane
    fm = M & (cols < 1360) & (rows > 1430) & (rows < 1716) & (P.R.max(-1) > 32) & ~cord_m
    for k in "AB":
        bc, br, _ = BEADS[k]
        fm &= np.hypot(cols - bc[0], rows - bc[1]) > br + 3.0
    dA = seg_dist(cols, rows, BEADS["A"][0], TIPS["A"]); dB = seg_dist(cols, rows, BEADS["B"][0], TIPS["B"])
    for k, own, other in (("A", dA, dB), ("B", dB, dA)):
        m = fm & (own < other - 1.0)
        m = kit.largest(nd.binary_opening(m, iterations=1))
        m = nd.binary_fill_holes(m)
        bc, br, bz = BEADS[k]
        stub = (seg_dist(cols, rows, bc, TIPS[k]) < 3.0) & (np.hypot(cols - bc[0], rows - bc[1]) < br + 5.0)
        mg = m | stub                                  # the quill runs on into the bead (connected material)
        quill = np.exp(-(seg_dist(cols, rows, bc, TIPS[k]) / 2.2) ** 2).astype(np.float32) * m
        tip_fade = np.clip(np.hypot(cols - TIPS[k][0], rows - TIPS[k][1]) / 40.0, 0, 1)
        prof = lambda sd, x, y, e: 3.4 * np.sqrt(np.clip(1 - (1 - np.minimum(sd, 2.5) / 2.5) ** 2, 0, 1))
        pf = kit.plate(f"feather_{k}", mg, prof, 0.7, m, 380, [(P.det * m, 0.8), (quill * tip_fade, 2.4)], z0=bz)
        pf.game = walled_game(mg, 4.0, lambda sd, x, y, e: np.full_like(sd, 3.0), 380, zoff=bz)
        parts.append(pf); charm.append(pf.name)
        print(f"  feather {k}: {m.sum()} px, {bz * MM:+.1f} mm from the middle plane")

    # ---------------- after painting: move the blade and guard onto the grip line; the eyes glow
    moved = ["blade", "guard"]
    T3 = np.array([SHIFT, 0.0, 0.0])

    def post(parts):
        for p in parts:
            if p.name in moved:
                p.V = p.V + T3
                if p.game is not None:
                    g0 = p.game
                    p.game = (lambda g0=g0: (lambda VF: (VF[0] + T3, VF[1]))(g0()))
            if p.name == "owl_head":
                C = p.C.astype(np.float32)
                src = p.src
                near = np.zeros(len(C))
                for (cx, cy), re in EYES:
                    dd = np.hypot(src[:, 0] - cx, src[:, 1] - cy)
                    near = np.maximum(near, np.clip((re + 1.0 - dd) / 3.0, 0, 1))
                amber = np.clip((C[:, 0] - C[:, 2] - 50) / 90, 0, 1) * np.clip((C[:, 0] - 90) / 120, 0, 1)
                p.emissive = near * np.clip(0.35 + 0.65 * amber, 0, 1) * p.vis
                print(f"  eye glow: {np.mean(p.emissive > 0.3) * 100:.2f}% of the head's surface")

    # ---------------- numbers
    BOTTOM = 1957.0
    scale = LENGTH_M / (BOTTOM - TIP_ROW)
    GRIP_ROW = 0.5 * (GRIP_ROWS[0] + GRIP_ROWS[1])
    origin = np.array([HC, -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale)]
    tipc = float(cols[int(TIP_ROW) + 1][M[int(TIP_ROW) + 1]].mean())
    tip_b = np.array([tipc + SHIFT, -TIP_ROW, 0.0])
    base_b = np.array([bmidc + SHIFT, -BASE_ROW, 0.0])
    hw = (lo_r - lo_l + 1) / 2
    pivot = np.array([KNOT[0], -KNOT[1], 0.0])
    ch_pix = (fm | cord_m) & (cols < 1400)
    r_, c_ = np.nonzero(ch_pix)
    cen = np.array([c_.mean(), -r_.mean()])
    rest = L.normalize(np.array([cen[0] - KNOT[0], cen[1] + KNOT[1], 0.0]))
    cm = lambda px: round(float(px) * scale * 100, 1)
    extra = dict(pic_view=dict(roll=round(float(ANG), 3)),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_half_width_base_m=round(float(hw * scale), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 charm_pivot=w(pivot), charm_rest_direction=[round(float(x), 3) for x in rest],
                 glow_note="the owl's two amber eyes",
                 catalog_id="04", owner=None, kind="dagger", group_label="Knives",
                 origin=("The grip point: on the grip's middle line halfway between the bronze ferrule and the neck "
                         "wrap, the middle of the strapped grip where the hand closes. The point is up (+Y); the flat "
                         "of the blade faces +Z, his painted side; the gold-lit edge faces +X. The cords, beads and "
                         "feathers (charm) hang from the knot on the neck, where the cords leave it."),
                 size_note=(f"32 cm from the point to the bottom of the owl's head (proposal), feathers extra; his "
                            f"proportions kept. Blade {cm(BASE_ROW - TIP_ROW)} cm long, {cm(2 * hw)} cm wide, "
                            f"{2 * 15.2 * MM:.1f} mm thick; wings {cm(1719 - 1244)} cm across, {2 * 24.5 * MM:.1f} mm thick; "
                            f"grip {cm(2 * grad(1300))} to {cm(2 * base.max())} cm across the bark; owl head "
                            f"{cm(2 * hd_r.max())} cm; feathers {cm(np.linalg.norm(TIPS['A'] - BEADS['A'][0]))} cm."))
    weights = {"blade": 1.6, "guard": 2.4, "ferrule": 1.5, "grip": 1.1, "ring": 2.2, "knot": 1.4, "owl_head": 3.2,
               "feather_A": 1.7, "feather_B": 1.7, "cord_A": 1.0, "cord_B": 1.0, "bead_A": 1.8, "bead_B": 1.8}
    finish_weighted(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin,
                    groups={"blade": ["blade"], "charm": charm, "hilt": None}, weights=weights,
                    pivots={"charm": pivot}, extra=extra, t0=t0, post=post)


if __name__ == "__main__":
    main()
