"""R3 The Bladesmith's Messer: sculpt, paint, bake.

How his picture was read (the picture lies with the hilt at the upper right and the point at the lower left; it is
turned 121.8 degrees clockwise so the grip stands exactly upright, point at the top, and every number below is a
pixel of that upright picture. Laid out like that the knife is 1,665 px from the point to the far end of the hilt
cap, so 1 px is 0.57 mm at the proposed 95 cm):
  blade      one long piece of worn grey steel, read straight off the picture's outline (smoothed a little, the
             point kept as cut): 4.2 cm wide at the guard, 74 cm long, curving gently back toward the spine along
             its length (the point sits 5.8 cm to the spine side of the grip's line). The cutting edge is the long
             outward-curving edge (left in the upright picture, the lower edge in his). The spine is the other edge;
             13 cm from the point (row 398) it stops at a small corner and a short, slightly hollow clip runs to the
             point. The clip is a thin false edge (not sharp), ground as a narrow bevel.
             Fuller: a narrow round-bottomed groove 9 mm wide (15 to 17 px) and 1 mm deep each side, close to the
             spine (5 to 6 mm from it), from 1.4 cm above the guard (row 1438) to 50 cm above it (row 590), where it
             ends in a rounded end well short of the clip, as painted.
             Cross-section: a thin wedge. 5.5 mm thick at the spine by the guard, 5 mm at the middle, 3 mm at the
             clip's corner, under 1 mm at the point. The flats taper evenly from the spine to a crisp line 2 mm from
             the edge (the bright bevel line of his picture); a steeper edge bevel runs on down to a sharp edge. The
             spine's corners are rounded (his picture shows a bright band along the spine). The scratches and
             pitting are his paint, with a little relief raised from the picture's own light and dark.
  guard      a straight bar of dark iron, square in section (1.1 cm each way), 14.9 cm from end to end: 5.5 cm past
             the blade on the edge side and 5 cm on the spine side (a little longer toward the edge, as painted). His
             picture looks at it a little from the point's side and from the edge side: its front face shows 18 px
             tall under an 8 px strip of its top face, leaning 1.9 degrees, and its edge-side end shows as a narrow
             strip. The bar is built square, level and true, and each face is painted from where that view shows it.
  nail       THE PICTURE DIFFERS FROM THE BRIEF HERE. The brief read the nail as a peg standing square to the flat of
             the blade. In his picture the peg lies across the picture, parallel to the guard and just below it,
             coming out of the grip's edge side, and its round head is seen almost edge-on (a narrow ellipse): a peg
             pointing at the viewer would show its head as a near-circle. So it is built as painted: an iron peg
             set into the tang's edge just under the guard, sticking out 4.9 cm toward the cutting-edge side and
             tipped 12 degrees toward his painted side (that is how much of the head's face shows; the head stands
             1.2 cm out on his side). Its shaft is 9 mm thick at the root and 6.5 mm by the head, then flares like a
             trumpet into a round head 2.2 cm across. It guards the fingers, like a second, shorter quillon.
  grip       two slabs of dark walnut either side of a flat iron tang. The tang (5 mm thick) shows as a grey strip
             along both long edges of the grip, as it does on the edge side of his picture. The wood is 16.1 cm long
             between the guard and the cap and 4.0 cm across (4.3 cm with the tang's edges), as painted; its depth
             cannot be seen, so it is 3.0 cm deep (three quarters of its width, Christopher's rule). It is built as
             one block with well rounded corners (slabs with rounded corners, not a turned round). The wood is deeper
             than the 1.1 cm guard, so its top end rounds over in a short shoulder where it meets the bar. The grain
             is his paint, raised a little from the picture.
  rivets     three domed bright iron rivets in a row down the middle, 1.2 cm across; they go through, so the back has
             three too. In his picture they sit 5 mm toward the spine of the grip's middle: that is the viewpoint (the
             camera looks a little from the edge side, so the front of the grip shows shifted toward the spine). They
             are built on the middle of the grip, and the grip's front is painted from where his picture shows it.
  cap        an iron cap over the end of the grip, 3.7 cm long, that curves over into a beak bending toward the edge
             side and back up toward the blade, read straight off the outline; full depth over the grip (a 1 mm rim
             proud of the wood), thinning to 6 mm at the beak's tip, with rounded edges. Its sides are painted from
             the light band his picture shows along the cap's edge.
Nothing hangs and nothing glows.
Size (proposal): 95 cm from the point to the far end of the hilt cap, in a straight line.
Origin (proposal): the grip point is 0,0,0: on the grip's centre line halfway between the guard and the cap, by the
middle rivet (the middle of the hand).
The grip is upright (+Y up, point at the top). As painted the cutting edge faces -X, so, like the hook knife, the
kukri and the camp knife, the finished model is turned half round: the cutting edge faces +X, the flat faces +Z/-Z,
and his painted side faces -Z (the proof sheet looks at it from behind to match his picture). The nail is on his
painted side.
Nodes: "blade" (the steel only), "hilt" (guard, nail, tang, grip, rivets, cap).
Texture: the blade gets about half of the 1024 px picture, as four long strips (each face of the blade in two
halves), at 1.35 texture dots per picture pixel, so its scratches and fuller stay crisp along all 74 cm; the hilt
shares the rest.
"""
import os, time, json
import numpy as np
from scipy import ndimage as nd
from scipy.spatial import cKDTree, Delaunay
import kit, lib17 as L
from cutout import bleed

NAME, TITLE = "r3-the-bladesmiths-messer", "The Bladesmith's Messer"
LENGTH_M = 0.95                 # proposal: point to the far end of the hilt cap, straight line
ANG, CEN, PAD = -121.8, (766, 511), 500
SCR = "/home/claude/work/fw04/r3-the-bladesmiths-messer"
LIN = float(os.environ.get("SCULPT_LIN", "1"))

# ---- the reading, in upright-picture pixels
TIP = np.array([1316.5, 169.0])
CLIP_ROW = 398.0                # the small corner where the spine turns into the clip
BLADE_PAINT_END = 1447.0        # below this row the picture shows the guard's top face beside the blade
BLADE_END = 1476.0              # the blade carries on hidden inside the guard to here
GT, GB = 1462.0, 1482.0         # the guard as built (straight-on rows): top and bottom (a 20 px = 1.1 cm square bar)
GX0, GX1 = 1080.0, 1341.0       # the guard's ends as built
GHZ = 10.0                      # the guard's half depth (square section)
GKX = 0.4                       # the tilted view shows the guard's edge-side end: col + GKX * z
GFT = ([1090.0, 1330.0], [1458.0, 1466.0])   # painted top edge of the guard's front face (it leans 1.9 degrees)
CAP_TOP = 1765.0
FUL_TOP, FUL_BOT = 590.0, 1438.0
FUL_ROWS = [590, 600, 1000, 1400, 1438]
FUL_OFF = [16.5, 16.5, 18.0, 19.5, 19.5]       # fuller centre: this many px in from the spine outline
FUL_HW = [7.5, 7.5, 8.0, 8.5, 8.5]             # fuller half width (px)
FUL_D = [1.1, 1.2, 1.6, 1.75, 1.75]            # fuller depth each side (px)
TS_ROWS = [169, 260, 398, 600, 1000, 1476]
TS_MM = [0.8, 2.0, 3.0, 4.0, 5.0, 5.5]          # spine thickness (full, mm)
TB_MM, E0_MM = 0.9, 0.2                         # thickness at the bevel line, and at the edge
BEV = 3.5                                       # edge bevel width (px), the bright line
SPINE_STRIP = 6.0                               # full thickness this close to the spine
RIVETS = [1531.0, 1629.5, 1727.0]               # rows of the three rivets (painted at col 1224.5)
RIV_R, RIV_H = 10.5, 4.5
QZ = 0.75                                       # grip depth / width (his rule)
SE_N = 4.5                                      # how square the grip's rounded corners are
TANG_PROUD = 2.5                                # the tang's edge stands this far out of the wood (px)
TANG_HZ = 4.5                                   # tang half thickness (px): 5 mm
NAIL_ROOT = np.array([1192.0, 1497.0])          # the nail: axis root (inside the grip's edge) and its row
NAIL_LEN, NAIL_TIP_DEG = 97.0, 12.0
R_CUT = 822.0                                   # the blade's texture strips are split here


def rows_extent(M, r0, r1):
    rr = np.arange(int(r0), int(r1) + 1)
    lo = np.full(len(rr), np.nan); hi = np.full(len(rr), np.nan)
    for i, r in enumerate(rr):
        xs = np.nonzero(M[r])[0]
        if len(xs):
            lo[i], hi[i] = xs.min(), xs.max()
    return rr, lo, hi


def blade_game_mesh(geo, H, creases, cut_row, out_step=8.0, crease_step=10.0, grid=28.0):
    """The game model's blade, built straight from the outline (as the kukri's): points round the outline, along
    each crease line (the edge bevel line, the clip bevel, both walls and the bottom of the fuller), a row of points
    across the blade where the texture strips are split, and a loose grid on the flats; joined into triangles; front
    and back as thick as the sculpt; and a wall round the outline with its own points. Returns V, F and the number
    of front faces (the back faces follow, then the wall)."""
    from skimage import measure
    sdf = L.sdf_of_mask(geo)
    gy, gx = np.gradient(sdf)
    # the outline traced between pixels on a lightly blurred copy (a whole-pixel outline made the edge wobble)
    cs = max(measure.find_contours(nd.gaussian_filter(geo.astype(np.float32), 1.0), 0.5), key=len)   # (row, col)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(cs, axis=0).T))]
    k = np.interp(np.arange(0, seg[-1], out_step), seg, np.arange(len(cs)))
    O = np.c_[np.interp(k, np.arange(len(cs)), cs[:, 1]), np.interp(k, np.arange(len(cs)), cs[:, 0])]   # (col, row)
    # keep the very point and the clip's corner as outline points
    for pnt in (TIP, ):
        O = np.r_[O, [pnt]]
    C = []
    for bl in creases:
        bl = np.asarray(bl, float)
        sb = np.r_[0, np.cumsum(np.hypot(*np.diff(bl, axis=0).T))]
        kb = np.interp(np.arange(0, sb[-1], crease_step), sb, np.arange(len(bl)))
        C.append(np.c_[np.interp(kb, np.arange(len(bl)), bl[:, 0]), np.interp(kb, np.arange(len(bl)), bl[:, 1])])
    C = np.concatenate(C)
    C = C[L.bilinear(sdf, C[:, 0], C[:, 1]) > 1.2]
    # across the blade at the cut row
    xs = np.nonzero(geo[int(cut_row)])[0]
    Ccut = np.c_[np.arange(xs.min() + 2.0, xs.max() - 1.0, 4.0), np.full(len(np.arange(xs.min() + 2.0, xs.max() - 1.0, 4.0)), cut_row)]
    C = C[np.abs(C[:, 1] - cut_row) > 2.5]
    C = np.r_[C, Ccut]
    yy, xx = np.mgrid[0:geo.shape[0]:grid * 0.866, 0:geo.shape[1]:grid]
    xx = xx + (np.arange(xx.shape[0])[:, None] % 2) * grid / 2
    G = np.c_[xx.ravel(), yy.ravel()]
    G = G[L.bilinear(sdf, G[:, 0], G[:, 1]) > 6]
    G = G[cKDTree(C).query(G)[0] > 8]
    O = O[cKDTree(C).query(O)[0] > 1.0] if len(C) else O
    Pall = np.r_[O, C, G]
    tri = Delaunay(Pall).simplices
    cen = Pall[tri].mean(1)
    ok = L.bilinear(sdf, cen[:, 0], cen[:, 1]) > 0
    for a, b in ((0, 1), (1, 2), (2, 0)):
        m = (Pall[tri[:, a]] + Pall[tri[:, b]]) / 2
        ok &= L.bilinear(sdf, m[:, 0], m[:, 1]) > -0.8
    tri = tri[ok]
    nO = len(O)
    gl = np.maximum(np.hypot(L.bilinear(gx, O[:, 0], O[:, 1]), L.bilinear(gy, O[:, 0], O[:, 1])), 1e-6)
    inx = O[:, 0] + 1.5 * L.bilinear(gx, O[:, 0], O[:, 1]) / gl; iny = O[:, 1] + 1.5 * L.bilinear(gy, O[:, 0], O[:, 1]) / gl
    hz = L.bilinear(H, Pall[:, 0], Pall[:, 1])
    hz[:nO] = L.bilinear(H, inx, iny)
    hz = np.maximum(hz, 0.2)
    n = len(Pall)
    Vf = np.c_[Pall[:, 0], -Pall[:, 1], hz]
    Vb = np.c_[Pall[:, 0], -Pall[:, 1], -hz]
    e1 = Vf[tri[:, 1]] - Vf[tri[:, 0]]; e2 = Vf[tri[:, 2]] - Vf[tri[:, 0]]
    tri = np.where((np.cross(e1, e2)[:, 2] < 0)[:, None], tri[:, [0, 2, 1]], tri)
    Ff = tri; Fb = tri[:, [0, 2, 1]] + n
    # the wall: the boundary edges of the front triangles, joined to the back with their own points
    E = np.r_[Ff[:, [0, 1]], Ff[:, [1, 2]], Ff[:, [2, 0]]]
    key = np.sort(E, 1); _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    bd = E[cnt[inv.ravel()] == 1]
    ub = np.unique(bd); wid = -np.ones(n, np.int64); wid[ub] = np.arange(len(ub))
    base = 2 * n; nb = len(ub)
    Wf = Vf[ub]; Wb = Vb[ub]
    a, b = wid[bd[:, 0]], wid[bd[:, 1]]
    Fw = np.r_[np.c_[base + b, base + a, base + nb + a], np.c_[base + b, base + nb + a, base + nb + b]]
    V = np.r_[Vf, Vb, Wf, Wb]
    return V, np.r_[Ff, Fb, Fw], len(Ff)


def plate_game(x0, x1, hz, rl, rr_, y_top, y_bot, ch, nseg):
    """The guard's game mesh (from the camp knife's script): a bar with rounded corners and chamfered edges, built
    straight from its outline."""
    def outline(off):
        pts = []
        for (cx, cz, a0, rad) in [(x1 - rr_, hz - rr_, 0, rr_), (x0 + rl, hz - rl, 90, rl),
                                  (x0 + rl, -hz + rl, 180, rl), (x1 - rr_, -hz + rr_, 270, rr_)]:
            for t in np.linspace(a0, a0 + 90, nseg):
                pts.append((cx + (rad - off) * np.cos(np.radians(t)), cz + (rad - off) * np.sin(np.radians(t))))
        return np.array(pts)
    rings = [(outline(ch), y_top), (outline(0), y_top - ch), (outline(0), y_bot + ch), (outline(ch), y_bot)]
    n = len(rings[0][0])
    V = np.concatenate([np.c_[o[:, 0], np.full(n, y), o[:, 1]] for o, y in rings])
    ctop, cbot = len(V), len(V) + 1
    V = np.r_[V, [[(x0 + x1) / 2, y_top, 0.0], [(x0 + x1) / 2, y_bot, 0.0]]]
    F = []
    j = np.arange(n); k = (j + 1) % n
    for r in range(3):
        a, b = r * n + j, r * n + k; c, d = (r + 1) * n + j, (r + 1) * n + k
        F += [np.c_[a, c, b], np.c_[b, c, d]]
    F += [np.c_[np.full(n, ctop), k, j], np.c_[np.full(n, cbot), 3 * n + j, 3 * n + k]]
    F = np.concatenate(F)
    cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    flip = np.einsum("ij,ij->i", fn, cen - V[-2:].mean(0)) < 0
    F[flip] = F[flip][:, [0, 2, 1]]
    return V, F


def dense_walls(V, F, max_edge):
    """Split the long triangles (a flat piece's edge walls) so the walls get points of their own to paint."""
    import trimesh
    V2, F2 = trimesh.remesh.subdivide_to_size(V, F, max_edge=max_edge, max_iter=8)
    return np.asarray(V2, float), np.asarray(F2, np.int64)


def box_game(x_lo, x_hi, rows, hz):
    """A flat bar (the tang) for the game model: four long faces and two ends, each face with its own points."""
    rows = np.asarray(rows, float)
    V, F = [], []
    def strip(P0, P1):           # two rails of points -> a band of triangles
        o = sum(len(v) for v in V); m = len(P0)
        V.append(np.r_[P0, P1])
        i = np.arange(m - 1)
        F.append(np.r_[np.c_[o + i, o + m + i, o + i + 1], np.c_[o + i + 1, o + m + i, o + m + i + 1]])
    xl, xh, y = x_lo(rows), x_hi(rows), -rows
    strip(np.c_[xl, y, np.full_like(y, hz)], np.c_[xh, y, np.full_like(y, hz)])      # front
    strip(np.c_[xh, y, np.full_like(y, -hz)], np.c_[xl, y, np.full_like(y, -hz)])    # back
    strip(np.c_[xl, y, np.full_like(y, -hz)], np.c_[xl, y, np.full_like(y, hz)])     # edge side
    strip(np.c_[xh, y, np.full_like(y, hz)], np.c_[xh, y, np.full_like(y, -hz)])     # spine side
    for r in (rows[0], rows[-1]):
        xa, xb = float(x_lo(r)), float(x_hi(r))
        strip(np.array([[xa, -r, -hz], [xb, -r, -hz]]), np.array([[xa, -r, hz], [xb, -r, hz]]))
    V = np.concatenate(V); F = np.concatenate(F)
    c = V.mean(0); cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    # each face points away from the bar's middle line
    rel = cen - np.c_[np.full(len(cen), c[0]), cen[:, 1], np.zeros(len(cen))]
    rel[:, 0] *= 0.2
    flip = np.einsum("ij,ij->i", fn, rel) < 0
    F[flip] = F[flip][:, [0, 2, 1]]
    return V, F


def custom_layout(parts, GV, GF, GL, mid, sc, Tmax, group_a, group_b):
    """The texture layout. The blade's two faces are laid out by hand as four long strips (each face in two halves,
    split at R_CUT) at sc texture dots per picture pixel, with its edge walls as four thin strips below them; the
    rest of the 1024 px picture is two squares packed by xatlas: grip, tang and rivets in one, guard, cap and nail in
    the other. Returns (vmap, idx, uv) for lib17.bake, faces in the same order as GF."""
    S = 1024
    nb = parts[0].game_tris; nf = parts[0].n_front
    bF = np.arange(nb)                              # the blade is the first part
    kind = np.zeros(nb, int); kind[nf:2 * nf] = 1; kind[2 * nf:] = 2
    cen = GV[GF[bF]].mean(1)
    half = (-cen[:, 1] > R_CUT).astype(int)          # 0: the point's half, 1: the guard's half
    side = (cen[:, 0] > mid(-cen[:, 1])).astype(int)    # walls: 0 edge side, 1 spine side
    hf = int(np.ceil(84 * sc)) + 8
    hw = int(np.ceil(2 * Tmax * sc)) + 9
    vm, uvp, idx = [], [], np.zeros((len(GF), 3), np.int64)
    def chart(fids, fn_uv):
        vs = np.unique(GF[fids]); loc = -np.ones(len(GV), np.int64); loc[vs] = np.arange(len(vs)) + sum(len(x) for x in vm)
        vm.append(vs); uvp.append(fn_uv(GV[vs]))
        idx[fids] = loc[GF[fids]]
    y0 = 0
    for h in (0, 1):
        r0 = 165.0 if h == 0 else R_CUT
        for kd in (0, 1):
            sel = bF[(kind == kd) & (half == h)]
            top = y0
            chart(sel, lambda P, top=top, r0=r0: np.c_[14 + (-P[:, 1] - r0) * sc, top + 4 + (P[:, 0] - mid(-P[:, 1]) + 42) * sc])
            y0 += hf
    for h in (0, 1):
        r0 = 165.0 if h == 0 else R_CUT
        for sd in (0, 1):
            sel = bF[(kind == 2) & (half == h) & (side == sd)]
            if len(sel):
                top = y0
                chart(sel, lambda P, top=top, r0=r0: np.c_[14 + (-P[:, 1] - r0) * sc, top + 4.5 + (P[:, 2] + Tmax) * sc])
            y0 += hw
    Q = min(S - y0, 512)
    print(f"  texture: blade strips {y0} px tall at {sc:.2f} dots per picture px; hilt squares {Q} px")
    for gi, (grp, x0) in enumerate(((group_a, 0), (group_b, S - Q))):
        fids = np.nonzero(np.isin(GL, grp))[0]
        vs = np.unique(GF[fids]); loc = -np.ones(len(GV), np.int64); loc[vs] = np.arange(len(vs))
        vmap_s, idx_s, uv_s = L.uv_layout(GV[vs], loc[GF[fids]], Q)
        off = sum(len(x) for x in vm)
        vm.append(vs[vmap_s]); uvp.append(np.c_[x0 + uv_s[:, 0] * Q, y0 + (1 - uv_s[:, 1]) * Q])
        idx[fids] = idx_s + off
    vmap = np.concatenate(vm); pxy = np.concatenate(uvp)
    uv = np.c_[pxy[:, 0] / S, 1 - pxy[:, 1] / S]
    return vmap, idx, uv


def finish(parts, scale, origin, rot, groups, layout_fn, extra, t0, pre_relief=None):
    """kit.finish_nodes with the batch 2 and 4 changes: colours are taken before the relief is raised and the bake
    looks the sculpt up at its un-raised place; each part may paint from its own copy of the picture; the texture
    layout is made by hand (layout_fn)."""
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    shape = parts[0].shape
    L.paint(parts, L.Camera(), shape, tol=3.0, log=lambda *a: None)
    if pre_relief:
        pre_relief(parts)
    V0 = [p.V.copy() for p in parts]
    L.apply_relief(parts)
    for p in parts:
        p.C = L.bilinear(p.pic.astype(np.float32), p.src[:, 0], p.src[:, 1])
        if getattr(p, "smoother", None) is not None:
            p.C = p.smoother(p.C, 8)
    for p, v0 in zip(parts, V0):
        p.V = v0
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    layout = layout_fn(GV, GF, GL)
    # the blade is so thin at its edge that its front and back sculpt points lie a fraction of a pixel apart, and the
    # bake mixed their surface directions (a bright fuzz along the edge): its front faces are baked from the sculpt's
    # front half only, its back faces from the back half
    class Half:
        def __init__(self, p, sel):
            self.V, self.C, self.N, self.emissive = p.V[sel], p.C[sel], p.N[sel], False
    b = parts[0]; nf = b.n_front
    bparts = list(parts) + [Half(b, b.V[:, 2] >= -1e-6), Half(b, b.V[:, 2] <= 1e-6)]
    GLb = GL.copy(); GLb[:nf] = len(parts); GLb[nf:2 * nf] = len(parts) + 1
    g = L.bake(bparts, GV, GF, GLb, 1024, layout=layout)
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
    from PIL import Image
    Image.fromarray(g["color"]).save(os.path.join(SCR, "texture.jpg"), quality=90)
    print(str(info))
    return info


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = kit.Pic("r3-the-bladesmiths-messer.png", angle=ANG, center=CEN, pad=PAD, thr=8, name=NAME)
    M, rows, cols = P.M, P.rows, P.cols
    print(f"  picture turned upright: rows {P.top}..{P.bottom}")
    pic1 = bleed(P.R, M, 1)

    # ---------------- scale: point to the far end of the cap
    cr_, cc_ = np.nonzero(M & (rows > 1790))
    far = np.argmax(np.hypot(cc_ - TIP[0], cr_ - TIP[1]))
    CAP_FAR = np.array([cc_[far], cr_[far]], float)
    length_px = float(np.hypot(*(CAP_FAR - TIP)))
    px_mm = LENGTH_M * 1000 / length_px
    scale = px_mm / 1000.0
    print(f"  point to far end of cap {length_px:.0f} px; 1 px = {px_mm:.3f} mm; cap's far point {CAP_FAR}")

    # ---------------- blade outline
    blade_geo = M & (rows <= BLADE_PAINT_END) & (cols > 1150) & (cols < 1330) & (rows >= P.top)
    rr, lo, hi = rows_extent(blade_geo, 1430, BLADE_PAINT_END)
    bl0, bh0 = np.nanmedian(lo[-10:]), np.nanmedian(hi[-10:])
    blade_geo |= (rows > BLADE_PAINT_END - 1) & (rows <= BLADE_END) & (cols >= bl0) & (cols <= bh0)
    blade_geo = kit.largest(nd.binary_opening(blade_geo, iterations=1) | (blade_geo & (rows < 200)))
    # the outline is in whole pixels: smoothed (the very point kept as cut)
    sm = nd.gaussian_filter(blade_geo.astype(np.float32), 1.4) > 0.5
    blade_geo = kit.largest((sm & (rows >= P.top + 14)) | (blade_geo & (rows < P.top + 14)))
    rr, lo, hi = rows_extent(blade_geo, P.top, BLADE_END)
    lo_s = nd.uniform_filter1d(np.nan_to_num(lo, nan=TIP[0]), 9, mode="nearest")
    hi_s = nd.uniform_filter1d(np.nan_to_num(hi, nan=TIP[0]), 9, mode="nearest")
    midc = (lo_s + hi_s) / 2
    mid = lambda row: np.interp(row, rr, midc)
    spine_x = lambda row: np.interp(row, rr, hi_s)
    print(f"  blade {bh0 - bl0 + 1:.0f} px wide at the guard; point {TIP}, clip corner at row {CLIP_ROW}")

    ol = kit.outline(blade_geo)
    right = cols > mid(rows)
    edge_ol = ol & ~right & (rows <= GT - 2)
    edge_ol |= ol & (rows < P.top + 4)
    clip_ol = ol & right & (rows < CLIP_ROW) & ~edge_ol
    spine_ol = ol & ~edge_ol & ~clip_ol
    d_e = nd.distance_transform_edt(~edge_ol).astype(np.float32)
    d_c = nd.distance_transform_edt(~clip_ol).astype(np.float32)
    d_sp = nd.distance_transform_edt(~spine_ol).astype(np.float32)
    half_px = lambda mm: mm / px_mm / 2
    Ts = half_px(np.interp(rows, TS_ROWS, TS_MM)).astype(np.float32)
    Tb, e0 = half_px(TB_MM), half_px(E0_MM)
    W = np.maximum(d_e + d_sp - BEV - SPINE_STRIP, 1.0)
    u = np.clip((d_e - BEV) / W, 0, 1)
    flats = Tb + (Ts - Tb) * u
    bev = e0 + (Tb - e0) * np.clip(d_e / BEV, 0, 1)
    H = np.where(d_e < BEV, bev, flats)
    H = np.minimum(H, half_px(0.5) + 0.22 * d_c)                   # the clip's narrow bevel (a false edge)
    # the fuller: a round-bottomed groove along the spine
    frows = np.arange(FUL_TOP, FUL_BOT + 1)
    fcx = spine_x(frows) - np.interp(frows, FUL_ROWS, FUL_OFF)
    fcx = nd.uniform_filter1d(fcx, 31, mode="nearest")
    fhw = lambda row: np.interp(row, FUL_ROWS, FUL_HW)
    line = np.zeros(M.shape, bool)
    hw0, hw1 = fhw(FUL_TOP), fhw(FUL_BOT)
    for r, c in zip(frows, fcx):
        if FUL_TOP + hw0 <= r <= FUL_BOT - hw1:
            line[int(r), int(round(c))] = True
    d_f = nd.distance_transform_edt(~line).astype(np.float32)
    fw = fhw(rows).astype(np.float32)
    groove = np.interp(rows, FUL_ROWS, FUL_D) * np.sqrt(np.clip(1 - (d_f / fw) ** 2, 0, 1))
    H = np.maximum(H - groove, 0.6 * H)
    H = np.where(blade_geo, H, 0).astype(np.float32)
    H = nd.gaussian_filter(H, 0.6)
    Tmax = float(half_px(TS_MM[-1]))
    print(f"  blade thickness: spine {TS_MM[-1]} mm at the guard ({2 * Tmax:.1f} px); row 1000: "
          f"{2 * H[1000, int(mid(1000))] * px_mm:.2f} mm across the middle, "
          f"fuller bottom {2 * H[1000, int(round(np.interp(1000, frows, fcx)))] * px_mm:.2f} mm")

    def blade_prof(sd, x, y, e):
        hh = L.bilinear(H, x, -y)
        R = np.clip(hh * 0.7, 0.3, 3.5); p = 2.5
        rnd = hh * (1 - (1 - np.minimum(sd, R) / R) ** p) ** (1 / p)
        return np.maximum(np.minimum(hh, rnd), 0.0) * (sd > 0)

    blade_reg = blade_geo & M & (rows <= BLADE_PAINT_END)
    bdet = P.det * np.clip(H / 2.5, 0.25, 1.0)
    parts = []
    blade = kit.plate("blade", blade_geo, blade_prof, 0.6, blade_reg, 3000, [(bdet, 0.35)])
    # the last px above the guard copy the steel just above them, mirrored (a plain copy made streaks)
    blade.squeeze = lambda Q: np.c_[Q[:, 0], np.maximum(Q[:, 1], -2 * (BLADE_PAINT_END - 1) - Q[:, 1]), Q[:, 2]]
    blade.pic = pic1
    # crease lines for the game blade: the edge bevel line, the clip's bevel, the fuller's two walls and bottom
    ebr = np.arange(P.top + 6, GT - 2, 6.0)
    edge_line = np.c_[lo_s[(ebr - rr[0]).astype(int)] + BEV, ebr]
    cbr = np.arange(P.top + 12, CLIP_ROW - 4, 6.0)
    clip_line = np.c_[hi_s[(cbr - rr[0]).astype(int)] - 9.0, cbr]
    fr = np.arange(FUL_TOP + 4, FUL_BOT - 3, 6.0)
    fc_ = np.interp(fr, frows, fcx)
    ful_l = np.c_[fc_ - fhw(fr), fr]; ful_r = np.c_[fc_ + fhw(fr), fr]; ful_c = np.c_[fc_, fr]
    def blade_game():
        V, F, nfront = blade_game_mesh(blade_geo, H, [edge_line, clip_line, ful_l, ful_r, ful_c], R_CUT)
        blade.n_front = nfront
        return V, F
    blade.game = blade_game
    parts.append(blade)

    # ---------------- guard: a square iron bar
    gmask = (cols >= GX0) & (cols <= GX1) & (rows >= GT) & (rows <= GB)
    def gprof(sd, x, y, e):
        R = 2.0
        return (GHZ - R) + R * np.sqrt(np.clip(1 - (1 - np.minimum(sd, R) / R) ** 2, 0, 1))
    gpart = kit.plate("guard", gmask, gprof, 0.6, None, 400, [(P.det, 0.5)])
    gpart.V, gpart.F = dense_walls(gpart.V, gpart.F, 1.6 / LIN)
    ft = lambda x: np.interp(x, *GFT)
    gpart.region = M & (rows >= ft(cols) - 9) & (rows <= ft(cols) + 19) & (cols >= 1070) & (cols <= 1350) \
        & ~((rows < ft(cols) - 1) & (cols > bl0 - 2) & (cols < bh0 + 2)) & ~((rows > 1485) & (cols < 1190))
    def guard_sq(Q):
        """Where the guard is painted. His picture sees the bar a little from the point's side and from the edge
        side: its front face shows 18 px tall under an 8 px strip of its top face, leaning 1.9 degrees, with its
        edge-side end as a narrow strip. The bar is built square and level; each point is painted from where that
        view shows it (row = front edge + 0.9 x depth below the top + 0.4 x (z - front)); the hidden back and
        bottom copy the front."""
        x = Q[:, 0]; row = -Q[:, 1]
        z = np.where(row < GT + 2.0, Q[:, 2], np.abs(Q[:, 2]))     # the top face shows both halves; the rest mirrors
        xs = np.minimum(x, GX1 - 8.0)              # the spine-side end is not seen: painted from just inside it
        return np.c_[xs + GKX * z, -(ft(x) + 0.9 * (row - GT) + 0.4 * (z - GHZ)), Q[:, 2]]
    gpart.squeeze = guard_sq
    gpart.game = lambda: plate_game(GX0, GX1, GHZ, 2.0, 2.0, -GT, -GB, 2.0, 4)
    parts.append(gpart)

    # ---------------- grip: tang and wood
    g_rr, g_lo, g_hi = rows_extent(M & (cols > 1165), 1515, 1760)
    gl_f = np.polyfit(g_rr, g_lo, 1); gh_f = np.polyfit(g_rr, g_hi, 1)
    g_left = lambda row: np.polyval(gl_f, np.clip(row, 1460, 1765))
    g_right = lambda row: np.polyval(gh_f, np.clip(row, 1460, 1765)) + 0.5
    xc = lambda row: (g_left(row) + g_right(row)) / 2
    A_ = lambda row: (g_right(row) - g_left(row)) / 2 - TANG_PROUD
    def B_(row):
        """The wood's half depth: three quarters of its half width; at its top end it rounds over in a short
        shoulder down to the guard's depth (the wood is deeper than the 1.1 cm bar it butts against)."""
        b = QZ * A_(row)
        t = np.clip((np.asarray(row, float) - (GB - 4.0)) / 14.0, 0, 1)
        return GHZ - 1.0 + (b - GHZ + 1.0) * np.sqrt(1 - (1 - t) ** 2)
    print(f"  grip: {2 * (A_(1626) + TANG_PROUD) * px_mm / 10:.2f} cm across with the tang, wood "
          f"{2 * A_(1626) * px_mm / 10:.2f} x {2 * B_(1626) * px_mm / 10:.2f} cm; centre col {xc(1626):.1f}")
    KX = 9.0 / float(B_(1626.0))      # the grip's front shows 9 px toward the spine in his picture
    def grip_sq(Q):
        """Where a point of the wood is painted: its front shifted 9 px toward the spine (the viewpoint), and the
        spine-side third pressed in so the shifted front still fits inside his outline."""
        row = -Q[:, 1]; c = xc(row); u_ = Q[:, 0] - c
        f = np.where(u_ < 16.0, u_, 16.0 + (u_ - 16.0) * 0.63)
        prow = np.maximum(row, 2 * 1492.0 - row)    # the shoulder under the guard copies the wood just below, mirrored
        return np.c_[c + f + KX * np.abs(Q[:, 2]) / np.maximum(B_(row) / B_(1626.0), 0.3), -prow, Q[:, 2]]
    T_END = CAP_TOP + 1.0                       # the tang stops at the cap's rim (it would poke through its side)
    tang_geo = kit.poly(M.shape, [(g_left(1462), 1462), (g_right(1462), 1462), (g_right(T_END), T_END), (g_left(T_END), T_END)])
    def tprof(sd, x, y, e):
        R = 1.2
        return (TANG_HZ - R) + R * np.sqrt(np.clip(1 - (1 - np.minimum(sd, R) / R) ** 2, 0, 1))
    tang = kit.plate("tang", tang_geo, tprof, 0.6, None, 60, [(P.det, 0.3)])
    tang.V, tang.F = dense_walls(tang.V, tang.F, 1.6 / LIN)
    tang.region = M & (rows >= 1492) & (rows <= 1762) & (cols <= 1183)
    tang.squeeze = lambda Q: np.c_[np.full(len(Q), g_left(1600) + 2.5), np.clip(Q[:, 1], -1760.0, -1492.0), Q[:, 2]]
    tang.game = lambda: box_game(g_left, g_right, np.linspace(1462, T_END, 8), TANG_HZ)
    parts.append(tang)

    def se_radius(S, T):
        row = -S
        A, B = A_(row), B_(row)
        return (np.abs(np.sin(T) / A) ** SE_N + np.abs(np.cos(T) / B) ** SE_N) ** (-1 / SE_N)
    def loft(rw, nt):
        V, F = L.revolve(-np.asarray(rw, float), se_radius, np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=nt)
        V[:, 0] += xc(-V[:, 1])
        return V, F
    wood_rows = np.arange(GB - 4, 1786.0, 0.6)
    Vw, Fw_ = loft(wood_rows, 384)
    riv_reg = np.zeros(M.shape, bool)
    for r in RIVETS:
        riv_reg |= np.hypot(cols - 1224.5, rows - r) < RIV_R + 1.5
    wood = L.Part("grip", Vw, Fw_, fill="through", region=M & (rows >= 1491) & (rows <= CAP_TOP - 3) & (cols >= 1184)
                  & (cols <= 1251) & ~riv_reg, budget=900, relief=[(P.det, 0.7)],
                  game=lambda: loft(np.r_[GB - 4, np.linspace(GB + 2, 1780, 13), 1786.0], 28))
    wood.squeeze = grip_sq
    parts.append(wood)

    # ---------------- rivets: domed heads, front and back
    for i, r in enumerate(RIVETS):
        for side, s in (("f", 1.0), ("b", -1.0)):
            c = np.array([xc(r), -r, s * (B_(r) - 1.0)])
            ax = np.eye(3)
            Vr, Fr = L.ellipsoid(c, [RIV_R, RIV_R, RIV_H + 1.0], n=96, axes=ax)
            pr = L.Part(f"rivet{i + 1}{side}", Vr, Fr, fill="through",
                        region=M & (np.hypot(cols - 1224.5, rows - r) < RIV_R - 0.5), budget=80, relief=[],
                        game=lambda c=c, ax=ax: L.ellipsoid(c, [RIV_R, RIV_R, RIV_H + 1.0], n=10, axes=ax))
            pr.squeeze = lambda Q, r=r: np.c_[Q[:, 0] + (1224.5 - xc(r)), Q[:, 1], Q[:, 2]]
            parts.append(pr)

    # ---------------- cap: iron, over the end of the grip, curling into a beak toward the edge side
    cap_geo = M & (rows >= CAP_TOP) & (rows <= P.bottom + 2) & (cols >= 1100) & (cols <= 1262)
    cap_geo = kit.largest(cap_geo)
    Bc = float(B_(1760)) + 1.8
    def cap_prof(sd, x, y, e):
        row = -y
        hh = np.interp(x, [1126, 1140, 1160, 1182], [5.5, 10.0, 19.0, Bc])
        R = np.where((row < CAP_TOP + 6) & (x > 1172), 2.0, 7.0)
        R = np.minimum(R, hh)
        return (hh - R) + R * np.sqrt(np.clip(1 - (1 - np.minimum(sd, R) / R) ** 2, 0, 1))
    cap = kit.plate("cap", cap_geo, cap_prof, 0.5, None, 700, [(P.det, 0.5)])
    cap.V, cap.F = dense_walls(cap.V, cap.F, 1.6 / LIN)
    cap.region = M & (rows >= CAP_TOP + 2) & (cols >= 1100)
    csdf = L.sdf_of_mask(cap_geo); cgy, cgx = np.gradient(csdf)
    def inset_sq(Q):
        """Painted from a little inside the outline: the cap's side wall is spread over the light band his picture
        shows along the cap's edge (the wall's middle from 9 px in, its front and back corners from 2 px in)."""
        x, row = Q[:, 0], -Q[:, 1]
        sd = L.bilinear(csdf, x, row); gx_, gy_ = L.bilinear(cgx, x, row), L.bilinear(cgy, x, row)
        hh = np.maximum(cap_prof(np.full(len(x), 50.0), x, Q[:, 1], None), 1.0)
        inset = 2.0 + 7.0 * (1 - np.clip(np.abs(Q[:, 2]) / hh, 0, 1))
        gn = np.maximum(np.hypot(gx_, gy_), 1e-6); mv = np.clip(inset - sd, 0, inset)
        return np.c_[x + mv * gx_ / gn, -(row + mv * gy_ / gn), Q[:, 2]]
    cap.squeeze = inset_sq
    cr0, cc0 = np.nonzero(cap_geo)
    cap.game = lambda: L.simplify(*L.slab(cap_geo[cr0.min() - 4:cr0.max() + 5, cc0.min() - 4:cc0.max() + 5],
                                          (cr0.min() - 4, cc0.min() - 4), 2.0, cap_prof), 700)
    parts.append(cap)

    # ---------------- the nail: a peg under the guard, pointing toward the edge side, tipped toward the viewer
    tip_r = np.radians(NAIL_TIP_DEG)
    nax = np.array([-np.cos(tip_r), 0.0, np.sin(tip_r)])
    norg = np.array([NAIL_ROOT[0], -NAIL_ROOT[1], 0.0])
    def nail_r(S, T):
        x = NAIL_ROOT[0] - S * np.cos(tip_r)            # picture column along the peg
        r = np.interp(x, [1094.0, 1094.3, 1094.8, 1095.6, 1096.4, 1098.5, 1101.0, 1104.0, 1108.0, 1113.0, 1120.0, 1127.0, 1184.0, 1192.0],
                      [0.0, 6.0, 11.0, 15.0, 17.8, 19.0, 18.0, 13.0, 9.6, 7.6, 6.4, 5.8, 8.0, 8.0])
        return np.maximum(r, 0.05)
    s_n = np.r_[np.arange(0.0, NAIL_LEN - 5.0, 0.4), np.linspace(NAIL_LEN - 5.0, (NAIL_ROOT[0] - 1095.6) / np.cos(tip_r), 40)]
    s_n = np.unique(np.r_[s_n, np.linspace((NAIL_ROOT[0] - 1095.6) / np.cos(tip_r), (NAIL_ROOT[0] - 1094.0) / np.cos(tip_r), 14)])
    Vn, Fn = L.revolve(s_n, nail_r, norg, nax, [0, 0, 1], n_theta=256, close=(True, True))
    s_g = np.r_[0.0, 8.0, 30.0, 60.0, 70.0, 78.0, 84.0, 88.0, 91.0, (NAIL_ROOT[0] - 1098.5) / np.cos(tip_r),
                (NAIL_ROOT[0] - 1096.4) / np.cos(tip_r), (NAIL_ROOT[0] - 1095.6) / np.cos(tip_r)]
    nail = L.Part("nail", Vn, Fn, fill="through", region=M & (rows >= 1474) & (rows <= 1520) & (cols >= 1088)
                  & (cols <= 1185) & ~((rows < 1489) & (cols > 1112)), budget=300, relief=[(P.det, 0.4)],
                  game=lambda: L.revolve(s_g, nail_r, norg, nax, [0, 0, 1], n_theta=12, close=(True, True)))
    # painted where the picture shows each point: the peg's axis sits at row 1497 in his picture
    # (and from a little inside its outline, so the dark rim is not smeared round the peg)
    nail.squeeze = lambda Q: np.c_[Q[:, 0], -(NAIL_ROOT[1] + (-Q[:, 1] - NAIL_ROOT[1]) * 0.8), Q[:, 2]]
    parts.append(nail)

    for p in parts:
        p.shape = M.shape
        if not hasattr(p, "pic"):
            p.pic = P.pic

    # ---------------- blade points for the effects: the middle of the blade from the guard to the point
    crow = np.r_[np.arange(GT, P.top + 8, -4.0), TIP[1]]
    curve = np.c_[mid(crow), crow]
    curve[-1] = TIP
    curve = np.c_[nd.uniform_filter1d(curve[:, 0], 9, mode="nearest"), curve[:, 1]]
    curve[0] = [mid(GT), GT]; curve[-1] = TIP
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(curve, axis=0).T))]
    pick = np.interp(np.linspace(0, seg[-1], 16), seg, np.arange(len(curve)))
    curve16 = np.c_[np.interp(pick, np.arange(len(curve)), curve[:, 0]), np.interp(pick, np.arange(len(curve)), curve[:, 1])]
    np.save(os.path.join(SCR, "curve16.npy"), curve16)

    # ---------------- save
    ROT = np.diag([-1.0, 1.0, -1.0])            # half turn round Y: the cutting edge faces +X
    GRIP_ROW = (GB + CAP_TOP) / 2
    origin = np.array([float(xc(GRIP_ROW)), -GRIP_ROW, 0.0])
    w = lambda p: [round(float(x), 4) for x in kit.to_world(p, origin, scale, ROT)]
    BASE = np.array([float(mid(GT)), GT])
    base_b = np.array([BASE[0], -BASE[1], 0.0]); tip_b = np.array([TIP[0], -TIP[1], 0.0])
    cm = lambda px: round(float(px) * scale * 100, 1)
    half_w = float((np.interp(GT - 14, rr, hi_s) - np.interp(GT - 14, rr, lo_s)) / 2)
    grip_w = 2 * (float(A_(GRIP_ROW)) + TANG_PROUD); grip_d = 2 * float(B_(GRIP_ROW))
    fit_len = LENGTH_M * 100 * 3.2 / (grip_w * px_mm / 10)
    extra = dict(pic_view=dict(roll=round(float(ANG), 3), back=1),
                 blade_base=w(base_b), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - base_b) * scale), 4),
                 blade_curve_m=[w(np.array([c, -r, 0.0])) for c, r in curve16],
                 blade_curve_length_m=round(float(seg[-1] * scale), 4),
                 blade_half_width_base_m=round(half_w * scale, 4),
                 blade_thickness_base_m=round(float(TS_MM[-1] / 1000), 4),
                 grip_point=[0.0, 0.0, 0.0],
                 grip_length_m=round(float((CAP_TOP - GB) * scale), 4),
                 grip_width_m=round(grip_w * scale, 4), grip_depth_m=round(grip_d * scale, 4),
                 catalog_id="R3", owner="anyone", kind="long knife (messer)", group_label="Knives",
                 origin=("The grip point: on the grip's centre line halfway between the guard and the hilt cap, by the "
                         "middle rivet (the middle of the hand). The grip is upright (+Y), point at the top; the cutting "
                         "edge faces +X; his painted side (with the nail) faces -Z."),
                 size_note=(f"95 cm from the point to the far end of the hilt cap (proposal). Blade "
                            f"{cm(np.linalg.norm(tip_b - base_b))} cm from the guard to the point, {cm(2 * half_w)} cm "
                            f"wide, 5.5 mm thick at the spine. Guard {cm(GX1 - GX0)} cm. Grip {cm(CAP_TOP - GB)} cm "
                            f"long, {cm(grip_w)} x {cm(grip_d)} cm, as painted; about 3.2 cm wide at "
                            f"{fit_len:.0f} cm overall."))
    print(f"  blade base {BASE}, tip {TIP}; blade {cm(np.linalg.norm(tip_b - base_b))} cm straight, "
          f"{cm(seg[-1])} cm along its middle; grip fits a 3.2 cm hand-width at {fit_len:.1f} cm overall")
    names = [p.name for p in parts]
    ga = [names.index(n) for n in names if n == "grip" or n == "tang" or n.startswith("rivet")]
    gb = [names.index(n) for n in names if n in ("guard", "cap", "nail")]
    SC = 1.35
    finish(parts, scale, origin, ROT, {"blade": ["blade"], "hilt": None},
           lambda GV, GF, GL: custom_layout(parts, GV, GF, GL, mid, SC, Tmax, ga, gb), extra, t0)


if __name__ == "__main__":
    main()
