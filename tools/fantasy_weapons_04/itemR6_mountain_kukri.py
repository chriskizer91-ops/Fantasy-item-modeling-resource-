"""R6 The Mountain Kukri: sculpt, paint, bake.

How his picture was read (the picture is turned 106.8 degrees clockwise so the grip stands exactly upright, blade at
the top; every number below is a pixel of that upright picture. Laid out like that the knife is 1,612 px from the point
to the end of the brass cap; at 40 cm, 1 px is 0.25 mm):
  blade      one piece of forged steel, read straight off the picture's outline. It leaves the bolster 4.0 cm wide,
             runs straight up for about 10 cm, then bends forward (toward the cutting edge) and widens into a belly
             6.5 cm across, and ends in a point. The cutting edge is the inner edge of the bend: almost straight and a
             little hollow near the handle, then bulging round the belly to the point. The spine is the outer edge:
             straight up from the bolster to a corner 10 cm up, then a long slanting curve down to the point.
             The bright polished bevel along the whole cutting edge is traced by hand from the picture (about 1.2 to
             1.6 cm wide) and meets the dark forged flats at a crisp line, as painted: the bevel is ground steeper
             than the flats, so the line is a real corner.
             Thickness: 7 mm at the spine by the bolster, 5.4 mm at the bend, 3.5 mm in the belly, under 1 mm at
             the point; the flats taper from the spine to half that at the bevel line, and the bevel runs down to a
             0.3 mm edge. Along the slanting spine the painting has a narrow pale band: built as a worn chamfer on the
             spine's corner (the spine is a little thinner there), painted from that band. The rough, pitted forge
             finish is raised from the picture's own light and dark (strongly on the flats, faintly on the polished
             bevel).
  notch      at the base of the cutting edge, 2.3 cm above the bolster, the bevel stops at a squared shoulder; below
             it the blade is unsharpened (a short ricasso) and stays thick, so the edge starts with a small step, as
             painted.
  bolster    the brass collar round the grip's centre line, 2.1 cm long and as wide as the grip. The picture sees its
             top face; that is where the blade goes in, with at least 6 mm of brass all round it. On the cutting-edge
             side its top runs out as a thick rounded tongue (the lip) that curls down into the collar, its outline
             traced by hand from the picture; seen from above, bolster and lip make a teardrop.
  grip       dark water-buffalo horn, as wide as the picture shows it on each row: it swells from 4.4 cm by the
             bolster to 5.0 cm in the middle and narrows to 4.6 cm by the cap. Two raised rings round it, each a
             pair of round beads with a groove between, as painted. The faint grey streaks are paint from the
             picture, with a little relief.
  cap        the brass end cap, flaring from 4.8 cm where it covers the horn to 5.5 cm at its rounded lip, 1.8 cm
             long, closed at the end. One small domed pin on its side (as painted, a little right of the front); the
             pin goes through, so the back has one too (that one is not in his picture).
  oval       grip, rings, bolster, lip and cap are oval, not round (chosen by the coordinator, Dec 8): as wide as
             painted, 0.7 times as deep front to back, so the grip is 3.1 to 3.5 cm deep. They are painted while
             round, exactly as his picture shows them, then flattened; the pins are moved (not squashed) onto the
             flatter cap.
The viewpoint: the picture looks down the knife a little from the blade end (the bolster's top face shows, and the
rings and the cap's edges curve: about 12 degrees at the bolster, 17 at the second ring, 21 at the cap, because the
camera is close). The knife is built straight-on, as usual, but the turned parts are painted from where the tilted
view shows each point (the front of a ring is painted from its curved line, not from straight across), and from a
few pixels inside the outline so his blue rim light is not smeared round the back. The foot of the blade, where his
picture shows the bolster's bright rim behind it, is painted from the steel just above.
Nothing glows and nothing hangs.
Size: 40 cm from the point to the end of the brass cap, measured in a straight line (chosen by the coordinator; a
proposal until Christopher confirms). Every proportion is his picture's.
Origin: the grip point is 0,0,0: on the grip's centre line halfway between the two rings, the middle of the hand.
The grip is upright (+Y up, blade at the top); the oval grip's wider way lies in the plane of the blade. As painted
the cutting edge faces -X, so, like the hook knife and the axe, the finished model is turned half round: the cutting
edge faces +X and his painted side faces -Z (the proof sheet looks at it from behind to match his picture).
Nodes: "blade" (the steel), "hilt" (bolster, lip, grip, cap, pins).
"""
import os, time, json
import numpy as np
from scipy import ndimage as nd
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "r6-the-mountain-kukri", "The Mountain Kukri"
LENGTH_M = 0.40                 # chosen by the coordinator (Dec 8): point to the end of the cap, straight line
OVAL = 0.7                      # grip, rings, bolster, lip and cap: as wide as painted, 0.7 as deep front to back
ANG, CEN, PAD = -106.8, (900, 500), 500
SCR = "/home/claude/work/fw04/r6-the-mountain-kukri"
DRAFT = os.environ.get("SCULPT_LIN", "1") != "1"

# ---- the reading, in upright-picture pixels
TIP = np.array([1251.0, 165.0])
BOL_TOP, BOL_BOT = 1123.0, 1207.0       # bolster: top face (middle of its painted ellipse) to where the horn starts
CAP_TOP, CAP_END = 1688.0, 1762.0       # cap: where it covers the horn (at the sides) to its end
RINGS = [(1356.0, 1372.0), (1550.0, 1566.0)]   # the two beads of each ring, where the outline shows them
BLADE_END = 1150.0                      # the blade carries on hidden inside the bolster to here
SHOULDER = ([1378.0, 1436.0], [1068.0, 1050.0])   # the notch's shoulder line (x, row)
# the bevel line (where the bright bevel meets the dark flats), traced by hand from the picture, top to bottom
BEVEL = np.array([[1340, 165], [1292, 232], [1283, 260], [1278, 300], [1274, 360], [1276, 420], [1283, 480],
                  [1296, 540], [1313, 600], [1345, 660], [1375, 720], [1400, 780], [1420, 840], [1430, 900],
                  [1438, 960], [1441, 1000], [1440, 1040], [1438, 1100], [1438, 1260]], float)
# spine thickness (full, mm) along the blade
TS_ROWS = [165, 230, 300, 450, 700, 1000, 1150]
TS_MM = [0.9, 1.7, 2.4, 3.5, 5.4, 6.7, 7.0]
EDGE_MM = 0.3
# how far the tilted view moves the front of a turned part down the picture, per px out of the centre line
TILT_ROWS = [1100, 1123, 1365, 1558, 1700, 1800]
TILT_K = [0.22, 0.22, 0.21, 0.30, 0.37, 0.38]


def smooth_curve(P, n):
    """A smooth curve through hand-read points (Catmull-Rom), n points."""
    P = np.asarray(P, float); P2 = np.r_[[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]
    out = []
    for i in range(1, len(P2) - 2):
        p0, p1, p2, p3 = P2[i - 1], P2[i], P2[i + 1], P2[i + 2]
        t = np.linspace(0, 1, 40, endpoint=False)[:, None]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    C = np.concatenate(out + [P[-1:]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]
    k = np.interp(np.linspace(0, s[-1], n), s, np.arange(len(C)))
    return np.c_[np.interp(k, np.arange(len(C)), C[:, 0]), np.interp(k, np.arange(len(C)), C[:, 1])]


def turned_part(name, rows_s, rows_g, cen, rad, region, budget, relief, nt, nt_g, squeeze, ends=(3.0, 3.0), close=(True, True)):
    """A part turned round the grip's centre line. rad(row) -> radius (px); rows_s / rows_g: the sculpt's and the game
    model's rings (the game rings are placed by hand, dense at beads and edges). squeeze: where a point is painted."""
    r0, r1 = rows_s[0], rows_s[-1]
    def radius(S, T):
        row = -S
        r = rad(row)
        ea, eb = ends
        if ea:
            r = r - ea * (1 - np.sqrt(np.clip(1 - (np.clip((r0 + ea) - row, 0, ea) / ea) ** 2, 0, 1)))
        if eb:
            r = r - eb * (1 - np.sqrt(np.clip(1 - (np.clip(row - (r1 - eb), 0, eb) / eb) ** 2, 0, 1)))
        return np.maximum(r, 0.5)
    def make(rw, n):
        V, F = L.revolve(-np.asarray(rw, float), radius, np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=n, close=close)
        V[:, 0] += cen(-V[:, 1])
        return V, F
    V, F = make(rows_s, nt)
    p = L.Part(name, V, F, fill="rot", axis=(np.array([float(cen((r0 + r1) / 2)), 0, 0]), np.array([0, 1.0, 0])),
               region=region, budget=budget, relief=relief, game=lambda: make(rows_g, nt_g))
    p.squeeze = squeeze
    return p


def blade_game_mesh(geo, H, bevel_line, shoulder, out_step=9.0, crease_step=10.0, grid=30.0):
    """The game model's blade, built straight from the outline (thinning the million-triangle blade made long
    slivers fanning in from the edge, which spoiled its surface map): points round the outline, along the bevel
    line (so the crisp line is a real fold), both sides of the notch's shoulder, and a loose grid on the flats;
    joined into triangles; front and back as thick as the sculpt; and a straight wall round the outline whose
    corners are separate points, so the flat faces keep their own surface direction."""
    from skimage import measure
    from scipy.spatial import Delaunay
    sdf = L.sdf_of_mask(geo)
    gy, gx = np.gradient(sdf)
    cs = max(measure.find_contours(geo.astype(np.float32), 0.5), key=len)       # (row, col)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(cs, axis=0).T))]
    k = np.interp(np.arange(0, seg[-1], out_step), seg, np.arange(len(cs)))
    O = np.c_[np.interp(k, np.arange(len(cs)), cs[:, 1]), np.interp(k, np.arange(len(cs)), cs[:, 0])]   # (col, row)
    bl = np.asarray(bevel_line, float)
    sb = np.r_[0, np.cumsum(np.hypot(*np.diff(bl, axis=0).T))]
    kb = np.interp(np.arange(0, sb[-1], crease_step), sb, np.arange(len(bl)))
    C = np.c_[np.interp(kb, np.arange(len(bl)), bl[:, 0]), np.interp(kb, np.arange(len(bl)), bl[:, 1])]
    C = C[L.bilinear(sdf, C[:, 0], C[:, 1]) > 5]
    sx, sr = shoulder
    t = np.linspace(0, 1, 7)[1:-1]
    sh = np.c_[sx[0] + t * (sx[1] - sx[0]), sr[0] + t * (sr[1] - sr[0])]
    S = np.r_[sh + [0, -2.0], sh + [0, 2.0]]
    S = S[L.bilinear(sdf, S[:, 0], S[:, 1]) > 1.5]
    yy, xx = np.mgrid[0:geo.shape[0]:grid * 0.866, 0:geo.shape[1]:grid]
    xx = xx + (np.arange(xx.shape[0])[:, None] % 2) * grid / 2
    G = np.c_[xx.ravel(), yy.ravel()]
    G = G[L.bilinear(sdf, G[:, 0], G[:, 1]) > 8]
    from scipy.spatial import cKDTree
    G = G[cKDTree(np.r_[C, S]).query(G)[0] > 10]
    Pall = np.r_[O, C, S, G]
    tri = Delaunay(Pall).simplices
    cen = Pall[tri].mean(1)
    ok = L.bilinear(sdf, cen[:, 0], cen[:, 1]) > 0
    for a, b in ((0, 1), (1, 2), (2, 0)):
        m = (Pall[tri[:, a]] + Pall[tri[:, b]]) / 2
        ok &= L.bilinear(sdf, m[:, 0], m[:, 1]) > -0.8
    tri = tri[ok]
    nO = len(O)
    # thickness: inside points from the sculpt's map; outline points from 2 px inside
    gl = np.maximum(np.hypot(L.bilinear(gx, O[:, 0], O[:, 1]), L.bilinear(gy, O[:, 0], O[:, 1])), 1e-6)
    inx = O[:, 0] + 2 * L.bilinear(gx, O[:, 0], O[:, 1]) / gl; iny = O[:, 1] + 2 * L.bilinear(gy, O[:, 0], O[:, 1]) / gl
    hz = L.bilinear(H, Pall[:, 0], Pall[:, 1])
    hz[:nO] = L.bilinear(H, inx, iny)
    hz = np.maximum(hz, 0.25)
    n = len(Pall)
    Vf = np.c_[Pall[:, 0], -Pall[:, 1], hz]
    Vb = np.c_[Pall[:, 0], -Pall[:, 1], -hz]
    e1 = Vf[tri[:, 1]] - Vf[tri[:, 0]]; e2 = Vf[tri[:, 2]] - Vf[tri[:, 0]]
    tri = np.where((np.cross(e1, e2)[:, 2] < 0)[:, None], tri[:, [0, 2, 1]], tri)
    Ff = tri; Fb = tri[:, [0, 2, 1]] + n
    # the wall round the outline, with its own points
    i = np.arange(nO); j = (i + 1) % nO
    Wf = Vf[:nO].copy(); Wb = Vb[:nO].copy()
    base = 2 * n
    Fw = np.r_[np.c_[base + i, base + nO + i, base + j], np.c_[base + j, base + nO + i, base + nO + j]]
    V = np.r_[Vf, Vb, Wf, Wb]
    mid = (V[Fw[:, 0]] + V[Fw[:, 1]] + V[Fw[:, 2]]) / 3
    fn = np.cross(V[Fw[:, 1]] - V[Fw[:, 0]], V[Fw[:, 2]] - V[Fw[:, 0]])
    outward = np.c_[-L.bilinear(gx, mid[:, 0], -mid[:, 1]), L.bilinear(gy, mid[:, 0], -mid[:, 1]), np.zeros(len(mid))]
    if (np.einsum("ij,ij->i", fn, outward) < 0).mean() > 0.5:
        Fw = Fw[:, [0, 2, 1]]
    return V, np.r_[Ff, Fb, Fw]


def finish(parts, scale, origin, rot, groups, weights, extra, t0, pre_relief=None, reshape=None):
    """kit.finish_nodes with three changes (each from batch 2): pre_relief may move where points are painted from;
    colours are taken before the relief is raised and the bake looks the sculpt up at its un-raised place (so the
    thin blade and the raised rings keep their colour); the texture is shared out by weight (busy parts get more)."""
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    shape = parts[0].shape
    L.paint(parts, L.Camera(), shape, tol=3.0, log=lambda *a: None)
    if pre_relief:
        pre_relief(parts)
    if reshape:              # parts painted round are now flattened to their real (oval) section
        for p in parts:
            fn = reshape.get(p.name)
            if fn is not None:
                p.V = fn(p.V); p.N = L.vertex_normals(p.V, p.F)
                g0 = p.game
                p.game = (lambda g0=g0, fn=fn: (lambda V, F: (fn(np.asarray(V, float)), F))(*g0()))
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)
    L.colours(parts, parts[0].pic)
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
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="blades", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    json.dump({p.name: [int(p.ntri), int(p.game_tris)] for p in parts}, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    print(str(info))
    return info


def mask_fn(img):
    """The usual cut-out (the horn is nearly black, so a low threshold), but right of the cap a higher one: the
    painting has a soft blue glow round the cap's rim that is not part of the knife."""
    m = make_mask(img, thr=12)
    m2 = make_mask(img, thr=36)
    cc = np.arange(img.shape[1])[None, :]
    return np.where(cc > 1625, m2, m)


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = kit.Pic("r6-the-mountain-kukri.jpg", angle=ANG, center=CEN, pad=PAD, thr=12, name=NAME, mask_fn=mask_fn)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    brass = M & (h > 22) & (h < 60) & (s > 0.3) & (v > 0.28)
    brass = nd.binary_closing(brass, iterations=2) & M

    # ---------------- the grip's centre line (straight, fitted to the horn) and the tilted view
    rr = np.arange(1230, 1680)
    ext = np.array([(np.nonzero(M[r, 1300:1650])[0][[0, -1]] + 1300) for r in rr], float)
    cfit = np.polyfit(rr, (ext[:, 0] + ext[:, 1]) / 2, 1)
    cen = lambda row: np.polyval(cfit, row)
    print(f"  grip centre line leans {np.degrees(np.arctan(cfit[0])):.2f} deg in the turned picture, at col {cen(1460):.1f}")
    tilt = lambda row: np.interp(row, TILT_ROWS, TILT_K)
    # the painted cap sits a little left of the grip's line (the close camera); its centre, row by row
    cr = np.arange(1680, 1758)
    cext = np.array([(np.nonzero(M[r, 1300:1650])[0][[0, -1]] + 1300) for r in cr], float)
    capc = nd.uniform_filter1d((cext[:, 0] + cext[:, 1]) / 2, 9, mode="nearest")
    dx_cap = lambda row: np.interp(row, cr, capc - cen(cr), left=0.0, right=float(capc[-1] - cen(cr[-1])))

    def make_squeeze(rad, inset=4.0, right=0.6):
        """Where a point of a turned part is painted: moved down the picture by the tilt (front points show lower),
        sideways to the painted centre (the cap), and in from the outline: a few px on the left, and on the right,
        where his blue rim light lies on the horn and brass, from no further out than 0.6 of the radius."""
        def sq(V):
            row = -V[:, 1]
            rel = V[:, 0] - cen(row)
            R = np.maximum(rad(row), 10.0)
            k = np.where(rel > 0, right, np.clip((R - inset) / R, 0.5, 1.0))
            return np.c_[cen(row) + rel * k + dx_cap(row), V[:, 1] - tilt(row) * V[:, 2], V[:, 2]]
        return sq

    # ---------------- blade: outline, cutting edge, spine
    blade_geo = M & (rows <= 1100) & (cols > 1190) & (cols < 1600) & (rows >= P.top)
    blade_geo |= (rows > 1100) & (rows <= BLADE_END) & (cols >= 1381) & (cols <= 1544)
    blade_geo = kit.largest(nd.binary_opening(blade_geo, iterations=1))
    out_b = kit.outline(blade_geo)
    left = np.full(M.shape[0], 1e9); right = np.full(M.shape[0], -1e9)
    for r in range(int(P.top), int(BLADE_END) + 1):
        xs = np.nonzero(blade_geo[r])[0]
        if len(xs):
            left[r], right[r] = xs.min(), xs.max()
    mid = ((left + right) / 2)[:, None]
    sharp = out_b & (cols < mid) & (rows < 1062)
    sharp |= out_b & (rows < P.top + 6)
    spine = out_b & ~sharp & (rows < BLADE_END - 2)
    print(f"  cutting edge {sharp.sum()} px of outline, spine {spine.sum()} px")
    d_e = nd.distance_transform_edt(~sharp).astype(np.float32)
    d_sp = nd.distance_transform_edt(~spine).astype(np.float32)
    bl = smooth_curve(BEVEL, 600)
    zone = kit.poly(M.shape, np.r_[bl, [[1000, 1260], [1000, 100], [1500, 100]]])    # the bevel side of the line
    d_bl = (nd.distance_transform_edt(~zone) - nd.distance_transform_edt(zone)).astype(np.float32)
    px_mm = LENGTH_M * 1000 / np.hypot(*(np.array([cen(CAP_END), CAP_END]) - TIP))
    Ts = np.interp(rows, TS_ROWS, TS_MM) / px_mm / 2            # half thickness at the spine, px
    Tb = 0.5 * Ts
    e0 = EDGE_MM / px_mm / 2
    sh_row = np.interp(cols, *SHOULDER)
    ric = (rows >= sh_row) & (d_bl < 0)                           # below the notch's shoulder: unsharpened
    W = np.maximum(d_bl + d_sp, 1.0)
    flats = Tb + (Ts - Tb) * d_bl / W
    u = d_e / np.maximum(d_e - d_bl, 1e-3)
    bev = e0 + (Tb - e0) * (1 - (1 - np.clip(u, 0, 1)) ** 1.5)
    H = np.where(d_bl >= 0, flats, np.where(ric, np.maximum(flats, 0.22 * Ts), bev))
    fade = np.clip((700 - rows) / 80.0, 0, 1)                     # the worn chamfer along the slanting spine
    H = H * (1 - 0.4 * np.clip(1 - d_sp / 15.0, 0, 1) * fade)
    H = np.where(blade_geo, H, 0).astype(np.float32)
    H = nd.gaussian_filter(H, 0.7)
    print(f"  blade half thickness: spine {Ts[1100, 0] * 2 * px_mm:.1f} mm at the base; belly row 450: flats "
          f"{H[450, 1300] * 2 * px_mm:.1f}..{H[450, 1400] * 2 * px_mm:.1f} mm; px = {px_mm:.3f} mm")

    def blade_prof(sd, x, y, e):
        hh = L.bilinear(H, x, -y)
        R = np.clip(hh, 0.3, 4.0); p = 2.5
        rnd = hh * (1 - (1 - np.minimum(sd, R) / R) ** p) ** (1 / p)
        return np.maximum(np.minimum(hh, rnd), 0.0) * (sd > 0)

    flats_soft = nd.gaussian_filter((zone == 0).astype(np.float32), 2.0)
    bdet = P.det * (0.3 + 0.7 * flats_soft) * np.clip(H / 4.0, 0, 1)
    blade_paint = blade_geo & M & ~brass & ((rows < 1098) | ((rows < 1112) & (v < 0.42)))   # not the bolster's bright rim
    step_b = 0.8
    parts = []
    blade = kit.plate("blade", blade_geo, blade_prof, step_b, blade_paint, 2600, [(bdet, 0.55)])
    blade.game = lambda: blade_game_mesh(blade_geo, H, bl, SHOULDER)
    parts.append(blade)

    # ---------------- bolster and its lip
    bol_R = lambda row: np.interp(row, [1123, 1150, 1180, 1207], [90.0, 91.5, 91.0, 88.0])
    bol_reg = brass & (rows >= 1100) & (rows <= 1240)
    rows_s = np.arange(BOL_TOP, BOL_BOT + 0.01, 0.45)
    rows_g = np.r_[BOL_TOP, BOL_TOP + 1.5, BOL_TOP + 4, 1150, 1180, BOL_BOT - 4, BOL_BOT - 1.5, BOL_BOT]
    parts.append(turned_part("bolster", rows_s, rows_g, cen, bol_R, bol_reg, 480, [(P.det, 0.6)], 384, 24,
                             make_squeeze(bol_R), ends=(3.0, 2.5), close=(True, False)))
    # the lip: the bolster's top flange runs out on the cutting-edge side as a thick rounded tongue, its top level
    # with the bolster's top face, its underside sweeping back down into the collar. Outline traced by hand from the
    # picture (the colour alone loses its shaded underside); 1 cm deep at the tip, as deep as the collar at its root,
    # with rounded edges.
    LIP = [(1415, BOL_TOP), (1352, BOL_TOP), (1345, 1126), (1342, 1133), (1343, 1141), (1347, 1147), (1356, 1152),
           (1366, 1158), (1373, 1166), (1377, 1178), (1379, 1196), (1415, 1196)]
    lip = kit.poly(M.shape, LIP)
    LIP_TIP = 1342.0
    # seen from above, the bolster with its tongue is a teardrop: the collar's circle and a small round tip (1 cm
    # across), joined by straight sides; the tongue is as deep as that teardrop at each point
    from scipy.spatial import ConvexHull
    LC, LRr = float(cen(1150)), float(bol_R(1150))
    t_ = np.linspace(0, 2 * np.pi, 720)
    pts = np.r_[np.c_[LC + LRr * np.cos(t_), LRr * np.sin(t_)], np.c_[LIP_TIP + 18 + 18 * np.cos(t_), 18 * np.sin(t_)]]
    hv = pts[ConvexHull(pts).vertices]; hv = hv[hv[:, 1] > 0]; hv = hv[np.argsort(hv[:, 0])]
    def lip_prof(sd, x, y, e):
        hh = np.interp(x, hv[:, 0], hv[:, 1], left=0.0)
        coll = np.sqrt(np.clip(LRr ** 2 - (x - LC) ** 2, 0, None))        # the collar's own depth there
        # past the tongue it runs on just inside the collar, easing out of it (no step at the join)
        d = hh - coll
        hh = np.where(x > LC - LRr, coll - 5.0 + (d + 5.0) * np.clip(d / 8.0, 0, 1), hh)
        f = np.clip((-y - 1148.0) / 42.0, 0, 1)                            # lower down, the tongue sinks into the collar
        hh = hh * (1 - f) + np.minimum(hh, coll - 3.0) * f
        R = 7.0; p = 2.5
        return hh * (1 - (1 - np.minimum(sd, R) / R) ** p) ** (1 / p)
    lip_part = kit.plate("lip", lip, lip_prof, 0.4, M & brass & (rows >= 1110) & (rows <= 1205) & (cols < 1400),
                         300, [(P.det, 0.6)])
    lr_, lc_ = np.nonzero(lip)
    lip_part.game = lambda: L.simplify(*L.slab(lip[lr_.min() - 4:lr_.max() + 5, lc_.min() - 4:lc_.max() + 5],
                                               (lr_.min() - 4, lc_.min() - 4), 1.5, lip_prof), 420)
    # painted from where the tilted view shows it: the front of the tongue lower down the picture
    # (back and front alike, and a few px in from the outline, as the collar is: so lip and collar match at the join)
    def lip_sq(V):
        row = -V[:, 1]; Rb = bol_R(row)
        return np.c_[cen(row) + (V[:, 0] - cen(row)) * (Rb - 4) / Rb, V[:, 1] - tilt(row) * np.abs(V[:, 2]), V[:, 2]]
    lip_part.squeeze = lip_sq
    parts.append(lip_part)

    # ---------------- grip: base radius read row by row (the rings taken out), then the ring beads put back
    gr = np.arange(1200, 1700)
    gext = np.array([(np.nonzero(M[r, 1300:1650])[0][[0, -1]] + 1300) for r in gr], float)
    half = (gext[:, 1] - gext[:, 0]) / 2
    ringzone = np.zeros(len(gr), bool)
    for a, b in RINGS:
        ringzone |= (gr > a - 14) & (gr < b + 14)
    ringzone |= gr < 1214                                      # the bolster's lip widens the outline here
    ringzone |= gr > 1684                                      # the cap
    half[ringzone] = np.interp(gr[ringzone], gr[~ringzone], half[~ringzone])
    half = nd.uniform_filter1d(nd.median_filter(half, 15, mode="nearest"), 31, mode="nearest") - 0.5
    base_R = lambda row: np.interp(row, gr, half)
    BEAD_R, BEAD_H = 7.5, 4.5
    def grip_R(row):
        r = base_R(row)
        for a, b in RINGS:
            for c in (a, b):
                r = r + BEAD_H * np.sqrt(np.clip(1 - ((row - c) / BEAD_R) ** 2, 0, 1))
        return r
    grip_reg = M & (rows >= 1212) & (rows <= 1735) & ~brass
    rows_s = np.arange(1200.0, 1700.01, 0.6 if not DRAFT else 1.0)
    ring_g = []
    for a, b in RINGS:
        ring_g += list(np.r_[np.linspace(a - 8, a + 7.5, 5), np.linspace(b - 7.5, b + 8, 5)])
    rows_g = np.unique(np.r_[np.linspace(1200, 1700, 22), ring_g])
    parts.append(turned_part("grip", rows_s, rows_g, cen, grip_R, grip_reg, 1700, [(P.det, 0.8)], 352, 20,
                             make_squeeze(grip_R), ends=(0.0, 0.0), close=(False, False)))

    # ---------------- cap: flaring brass cup, closed at the end
    cap_half = (cext[:, 1] - cext[:, 0]) / 2
    cap_R0 = lambda row: np.interp(row, cr, nd.uniform_filter1d(cap_half, 7, mode="nearest"))
    cap_R = lambda row: np.where(row < 1750, cap_R0(np.minimum(row, 1750)), cap_R0(1750)) + 0.0
    cap_reg = brass & (rows >= 1680) & (rows <= 1805)
    rows_s = np.arange(CAP_TOP, CAP_END + 0.01, 0.4)
    rows_g = np.r_[CAP_TOP, CAP_TOP + 1.5, 1700, 1715, 1730, 1745, CAP_END - 6, CAP_END - 3, CAP_END - 1, CAP_END]
    cap_sq = make_squeeze(cap_R)
    pin_sq = make_squeeze(cap_R, inset=0.0, right=1.0)
    parts.append(turned_part("cap", rows_s, rows_g, cen, cap_R, cap_reg, 520, [(P.det, 0.6)], 384, 24,
                             cap_sq, ends=(1.5, 7.0), close=(False, True)))

    # ---------------- the pin on the cap, and its other end on the back
    PIN_PIC = np.array([1512.0, 1752.0]); PIN_R, PIN_H = 11.0, 4.5
    cR = float(cap_R0(1716.0))
    phi = np.arcsin((PIN_PIC[0] - (cen(1752) + dx_cap(1752))) / float(cap_R0(1750)))
    prow = PIN_PIC[1] - tilt(1752) * cR * np.cos(phi)
    print(f"  pin: {np.degrees(phi):.0f} deg right of the front, at row {prow:.0f} (painted at {PIN_PIC[1]:.0f})")
    slope = (cap_R0(prow + 4) - cap_R0(prow - 4)) / 8.0             # how fast the cap flares there
    pin_reg = cap_reg & (np.hypot(cols - PIN_PIC[0], rows - PIN_PIC[1]) < PIN_R - 1)
    pin_move = {}
    for side, ph in (("front", phi), ("back", phi + np.pi)):
        Rr = float(cap_R(prow))
        c = np.array([cen(prow) + Rr * np.sin(ph), -prow, Rr * np.cos(ph)])
        nrm = L.normalize(np.array([np.sin(ph), -slope, np.cos(ph)]))
        ax = L.normalize(np.cross([0, 1.0, 0], nrm)); ay = np.cross(nrm, ax)
        axes = np.array([ax, ay, nrm])
        Vp, Fp = L.ellipsoid(c, [PIN_R, PIN_R, PIN_H], n=128, axes=axes)
        pp = L.Part(f"pin_{side}", Vp, Fp, fill="map", region=pin_reg, budget=100, relief=[],
                    game=lambda c=c, axes=axes: L.ellipsoid(c, [PIN_R, PIN_R, PIN_H], n=12, axes=axes))
        cf = np.array([cen(prow) + Rr * np.sin(phi), -prow, Rr * np.cos(phi)])
        def pmap(Q, c=c, cf=cf, back=(side == "back")):
            if back:          # turn the back pin onto the front one (half turn round the grip's line)
                Q = np.c_[2 * cen(-Q[:, 1]) - Q[:, 0], Q[:, 1], -Q[:, 2]]
            return pin_sq(Q)
        pp.mapfn = pmap
        # after painting, the pin is moved (turned and shifted, not squashed) onto the flattened cap
        c1 = np.array([cen(prow) + Rr * np.sin(ph), -prow, OVAL * Rr * np.cos(ph)])
        e2 = np.array([OVAL * np.sin(ph), np.cos(ph)]); e2 /= np.linalg.norm(e2)
        n1 = L.normalize(np.array([e2[0], -slope, e2[1]]))
        vv = np.cross(nrm, n1); sn = np.linalg.norm(vv); cs_ = float(nrm @ n1)
        Rm = np.eye(3) if sn < 1e-9 else L.rot_axis(vv, np.arctan2(sn, cs_))
        pin_move[f"pin_{side}"] = (lambda V, c=c, c1=c1, Rm=Rm: (V - c) @ Rm.T + c1)
        if side == "front":
            pp.squeeze = pin_sq
        parts.append(pp)

    for p in parts:
        p.shape = M.shape; p.pic = P.pic

    # the cap's end face (hidden from the picture) is painted from the plain brass just above its lip
    def fix_src(parts):
        for p in parts:
            if p.name == "blade":     # the foot of the blade, where the bolster's rim is painted: steel mirrored from just above
                rw = -p.V[:, 1]; low = rw > 1098
                p.src[low, 1] = 2 * 1098 - rw[low]
                print(f"  blade foot: {low.sum()} points painted from the steel just above")
            if p.name == "cap":
                endf = (p.N[:, 1] < -0.75) & (-p.V[:, 1] > CAP_END - 4)
                x = cen(CAP_END) + dx_cap(CAP_END) + (p.V[:, 0] - cen(CAP_END)) * 0.55
                p.src[endf] = np.c_[x, np.full(len(x), 1768.0)][endf]
                print(f"  cap end face: {endf.sum()} points painted from the brass above the lip")

    # ---------------- blade points for the effects: the middle of the blade from the bolster to the point
    from skimage.morphology import skeletonize
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    core = blade_geo & (rows < BOL_TOP)
    sk = skeletonize(nd.binary_opening(core, iterations=3))
    sr, sc = np.nonzero(sk); idx = -np.ones(sk.shape, np.int64); idx[sr, sc] = np.arange(len(sr))
    E = []
    for drr in (-1, 0, 1):
        for dcc in (-1, 0, 1):
            if drr or dcc:
                r2, c2 = sr + drr, sc + dcc; ok = idx[r2, c2] >= 0
                E.append(np.c_[idx[sr[ok], sc[ok]], idx[r2[ok], c2[ok]], np.full(ok.sum(), np.hypot(drr, dcc))])
    E = np.concatenate(E); G = coo_matrix((E[:, 2], (E[:, 0].astype(int), E[:, 1].astype(int))), shape=(len(sr),) * 2)
    BASE = np.array([(left[int(BOL_TOP)] + right[int(BOL_TOP)]) / 2, BOL_TOP])
    i0 = np.argmin(np.hypot(sc - BASE[0], sr - (BASE[1] - 40))); i1 = np.argmin(np.hypot(sc - TIP[0], sr - TIP[1]))
    _, pred = dijkstra(G, indices=i0, return_predecessors=True)
    chain = [i1]
    while chain[-1] != i0 and pred[chain[-1]] >= 0:
        chain.append(pred[chain[-1]])
    curve = np.c_[sc[chain[::-1]], sr[chain[::-1]]].astype(float)
    # on the straight lower part the middle is simply halfway across each row (the skeleton is pulled by the notch)
    lo = curve[:, 1] > 760
    rw_ = curve[lo, 1].astype(int)
    midx = (left[rw_] + right[rw_]) / 2
    wgt = np.clip((curve[lo, 1] - 760) / 80.0, 0, 1)
    curve[lo, 0] = curve[lo, 0] * (1 - wgt) + midx * wgt
    curve = nd.uniform_filter1d(curve, 61, axis=0, mode="nearest")   # smooth past the notch's kink
    curve = np.r_[[BASE], curve, [TIP]]
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(curve, axis=0).T))]
    pick = np.interp(np.linspace(0, seg[-1], 16), seg, np.arange(len(curve)))
    curve16 = np.c_[np.interp(pick, np.arange(len(curve)), curve[:, 0]), np.interp(pick, np.arange(len(curve)), curve[:, 1])]
    np.save(os.path.join(SCR, "curve16.npy"), curve16)

    # ---------------- check: the blade sits inside the bolster's top face with brass all round it
    xs_ = np.arange(int(left[int(BOL_TOP)]), int(right[int(BOL_TOP)]) + 1)
    coll_d = OVAL * np.sqrt(np.clip(bol_R(BOL_TOP) ** 2 - (xs_ - cen(BOL_TOP)) ** 2, 0, None))
    lip_d = OVAL * np.interp(xs_, hv[:, 0], hv[:, 1], left=0.0)
    margin = np.maximum(coll_d, lip_d) - H[int(BOL_TOP), xs_]
    print(f"  brass round the blade at the bolster's top: at least {margin.min() * px_mm:.1f} mm each side")

    # ---------------- save
    scale = px_mm / 1000.0
    lean = -np.arctan(cfit[0])
    FLIP = np.diag([-1.0, 1.0, -1.0])            # half turn round Y: the cutting edge faces +X
    ROT = FLIP @ np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    GRIP_ROW = (RINGS[0][1] + RINGS[1][0]) / 2
    origin = np.array([float(cen(GRIP_ROW)), -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    base_b = np.array([BASE[0], -BASE[1], 0.0]); tip_b = np.array([TIP[0], -TIP[1], 0.0])
    cm = lambda px: round(float(px) * scale * 100, 1)
    bend_w = right[600] - left[600]
    extra = dict(pic_view=dict(roll=round(float(ANG + np.degrees(lean)), 3), back=1),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_curve_m=[w(np.array([c, -r, 0.0])) for c, r in curve16],
                 blade_curve_length_m=round(float(seg[-1] * scale), 4),
                 blade_half_width_base_m=round(float((right[int(BOL_TOP) - 3] - left[int(BOL_TOP) - 3]) / 2 * scale), 4),
                 blade_thickness_base_m=round(float(TS_MM[-1] / 1000), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 grip_length_m=round(float((CAP_TOP - BOL_BOT) * scale), 4),
                 catalog_id="R6", owner=None, kind="kukri", group_label="Knives",
                 origin=("The grip point: on the grip's centre line halfway between the two horn rings, the middle of "
                         "the hand. The grip is upright (+Y), blade at the top; the cutting edge faces +X; his painted "
                         "side faces -Z. The oval grip's wider way lies in the plane of the blade."),
                 size_note=(f"40 cm from the point to the end of the brass cap, in a straight line (proposal). Blade "
                            f"{cm(np.linalg.norm(tip_b - base_b))} cm from the bolster to the point, "
                            f"{cm(right[int(BOL_TOP) - 3] - left[int(BOL_TOP) - 3])} cm wide at the bolster and "
                            f"{cm(bend_w)} cm across the belly, 7 mm thick at the spine. Oval grip "
                            f"{cm(2 * base_R(1230))} to {cm(2 * base_R(1460))} cm wide (as painted), "
                            f"{cm(2 * OVAL * base_R(1230))} to {cm(2 * OVAL * base_R(1460))} cm deep."))
    flat = lambda V: V * np.array([1.0, 1.0, OVAL])
    reshape = dict(bolster=flat, lip=flat, grip=flat, cap=flat, **pin_move)
    finish(parts, scale, origin, ROT, {"blade": ["blade"], "hilt": None},
           {"blade": 1.6, "bolster": 1.4, "lip": 1.4, "cap": 1.5, "pin_front": 2.0, "pin_back": 1.0, "grip": 0.9},
           extra, t0, pre_relief=fix_src, reshape=reshape)


if __name__ == "__main__":
    main()
