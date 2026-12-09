"""R5 The Ironwood Camp Knife: sculpt, paint, bake.

How his picture was read (the picture is turned 112.56 degrees clockwise so the grip stands exactly upright,
point at the top; all numbers below are pixels of that upright picture, where the knife is 1,641 px long):
  blade      a wide single-edged clip-point blade of grey stone-washed steel. The cutting edge is the left
             outline: straight from the guard, then a belly curving up to the point. The spine is the right
             outline: straight from the guard to row 617, then the clip runs in a long straight line to the
             point. Four flat surfaces, each with its own crisp line, as painted:
               - the main flat: a flat grind from a line 4 cm in from the edge (the "grind line", the bright
                 line in the picture, row 97 to 1000) down to a narrow edge bevel 1.5 mm wide;
               - the dark band along the spine (rows 528 to 958): a bevel that takes the spine down from
                 5 mm to under 3 mm; it starts with an angled step near the guard and ends in a diagonal;
               - the clip's bevel from that diagonal to the point: a false edge about 1 mm thick, not sharp;
               - the ricasso, the unground block by the guard (rows 1003 to the guard) with a clear step
                 where the grind starts, and the strip of full-thickness spine above it.
             5 mm thick at the spine by the guard, thinning toward the point, sharp at the edge. The fine
             pitting is raised from the picture's own light and dark.
  guard      a solid brass plate across the blade, 5.6 mm thick. The picture sees it a little from the
             point's side, so its top face shows as a band (rows 1057 to 1084) above its front edge (rows
             1084 to 1104). Both are built as real faces and painted from their own strips; the plate is
             8.5 cm from end to end (the spine-side arm 2.4 cm past the blade, squarer; the edge-side arm
             2.2 cm, rounder) and 3.0 cm across (front to back), just covering the collar. The painted guard leans 1.9 degrees; it is built square to
             the blade and painted along the painted lean.
  collar     the short brass collar under the guard, flaring into the plate's underside, oval like the grip.
  spacers    a black ring, a thin brass ring and a black ring between the collar and the leather; a black
             ring, a brass ring and a black ring between the leather and the pommel.
  grip       stacked leather washers, warm brown, with four deep grooves that leave FIVE broad ribs (the
             brief said about six; the upright picture shows five). As painted it is 4.4 cm wide; front to back
             it is made 3.0 cm deep, a flat oval (the coordinator's choice: Christopher left grips to the
             coordinator). The collar, spacers and pommel follow the same oval. The washer lines are raised
             from the picture.
  pommel     a brass butt cap with a rounded end, slightly flared, with a real lanyard hole 8 mm across
             going straight through it front to back, 0.8 cm toward the edge side of the centre (as painted).
  lanyard    a braided brown leather cord, 6 mm thick as painted (the brief guessed 4 mm), in one closed
             loop: out of the front of the hole, along the lower strand to the knot, back along the upper
             strand, round behind the pommel and in at the back of the hole. The two strands are apart, so
             the loop is open from the front and from the side. The braid is a real four-strand pattern on
             the cord, and the picture's own light and dark on top. The knot is one rounded piece cut from
             the picture's outline, 1 cm thick. It hangs: it is the "charm" part, its origin at the hole.
  viewpoint  the picture looks at the knife from a little toward the point: the guard's top face shows, and
             the rings and grooves on the grip are painted as arcs that sag in the middle (by about 9 px at
             the guard, up to 40 px on the grip). The knife is built straight-on, as every item so far, and
             each round part is painted along those sagging arcs, so its grooves and rings get their own
             colours all the way round.
Nothing glows.
Size (proposal): 38 cm from the point to the end of the pommel; the lanyard is extra.
Origin (proposal): the grip point is 0,0,0: on the grip's centre line halfway along the leather (the middle of
the third rib), where the middle of the hand sits. The point is up (+Y). As painted the cutting edge faces -X,
so, like the hook knife and the axe, the model is turned half round: the cutting edge faces +X, the flat faces
+Z/-Z, and his painted side faces -Z (the proof sheet looks at it from behind to match his picture).
Nodes: "blade" (the steel only), "hilt" (guard, collar, spacers, grip, pommel), "charm" (cord and knot, origin
at the lanyard hole).
"""
import os, time, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
import kit, lib17 as L
from cutout import make_mask

NAME, TITLE = "r5-the-ironwood-camp-knife", "The Ironwood Camp Knife"
LENGTH_M = 0.38                     # proposal: point to the end of the pommel
ANG, CEN, PAD = -112.56, (896, 504), 420
SCR = "/home/claude/work/fw04/r5-the-ironwood-camp-knife"

TIP = np.array([1321.0, 95.0])      # the point
BUTT = 1736.0                       # end of the pommel
QZ = 0.69                           # grip, spacers, collar and pommel: depth / width (grip 4.4 x 3.0 cm)
GC = 1314.5                         # grip centre line (column)
# the grind line (bright line on the blade): from the point down the clip, then straight to the ricasso
G_PTS = np.array([[1321, 97], [1338, 310], [1355, 525], [1353, 600], [1352, 985], [1352, 1003]], float)
CLIP_START = 617.0                  # where the straight spine turns into the clip
DIAG = ((1357.0, 528.0), (1395.0, 617.0))     # top end of the dark spine band (a diagonal)
SW_END = ((1353.0, 952.0), (1393.0, 958.0))   # bottom end of the dark band (an angled step)
PLUNGE_X = [1200, 1228, 1335, 1345, 1352]     # the plunge line where the grind starts (ricasso top)
PLUNGE_R = [1007, 1007, 1003, 997, 985]
EDGE_END = 996.0                    # the cutting edge ends here (a small notch, then the ricasso)
RIC_L, RIC_R = 1228.0, 1393.0       # ricasso sides
GUARD_TOP, GUARD_BOT = 1080.0, 1104.0          # the plate (straight-on rows)
GUARD_FACE = (1060.0, 1084.0)       # painted top-face band (back edge, front edge) at the centre
GUARD_EDGE = (1084.0, 1104.0)       # painted front edge strip
GUARD_SLOPE = -0.033                # painted lean of the guard (rows per column)
GUARD_X = (1128.0, 1495.0)
GUARD_HZ = 65.0                     # half the plate's depth (px): 3.0 cm across, covering the collar
COLLAR = (1098.0, 1140.0)
RINGS_G = [("ring_g1", 1140.0, 1158.0, "black"), ("ring_g2", 1158.0, 1163.5, "brass"), ("ring_g3", 1163.5, 1169.0, "black")]
GRIP = (1169.0, 1584.0)
GROOVES = [1233.0, 1319.0, 1403.0, 1490.0]
RINGS_P = [("ring_p1", 1584.0, 1610.0, "black"), ("ring_p2", 1610.0, 1622.0, "brass"), ("ring_p3", 1622.0, 1638.0, "black")]
POMMEL = (1638.0, BUTT)
DOME = 1690.0                       # the pommel's rounded end starts here
HOLE = np.array([1279.0, 1681.0])   # lanyard hole centre (its painted ellipse is centred 5 px lower: the sag)
HOLE_R = 17.0
CORD_R = 13.0
# sag of painted rings and grooves in the middle of the front (px), by row
SAG_R = [1090, 1165, 1185, 1236, 1490, 1560, 1590, 1615, 1630, 1640, 1700, 1740]
SAG_D = [7.0, 9.0, 16.0, 34.0, 40.0, 24.0, 14.0, 14.0, 12.0, 6.0, 4.0, 4.0]


def sag(row):
    return np.interp(row, SAG_R, SAG_D)


def const(v):
    return lambda row: np.full_like(np.asarray(row, float), float(v))


a_ = np.radians(ANG); CA, SA = np.cos(a_), np.sin(a_); CX, CY = CEN[0] + PAD, CEN[1] + PAD


def o2u(x, y):           # original picture (col, row) -> upright picture (col, row)
    dx, dy = np.asarray(x, float) + PAD - CX, np.asarray(y, float) + PAD - CY
    return CX + dx * CA + dy * SA, CY - dx * SA + dy * CA


def mask_fn(img):
    """The cut-out. The background is near-black but the brass and steel have a soft glow round them, while the
    grip's shadowed underside is nearly as dark as that glow. So: a low threshold (9), then the outer pixels are
    peeled away only where they fade smoothly into the dark (a glow), never where the edge is a sharp step (the
    leather). The lanyard is left alone. The black spacer rings, where they meet the outline in shadow, are
    closed along the knife's length."""
    mx = img.max(-1).astype(np.float32)
    m = make_mask(img, thr=9)
    yy, xx = np.mgrid[0:mx.shape[0], 0:mx.shape[1]]
    peel = (mx < 60) & (nd.minimum_filter(mx, 5) > 0.3 * mx) & ~((xx > 1525) & (yy > 262))
    for _ in range(16):
        rm = m & ~nd.binary_erosion(m) & peel
        if not rm.any():
            break
        m &= ~rm
    m = make_mask(np.where(m[..., None], img, 0).astype(np.uint8), thr=1)
    _, ur = o2u(xx, yy)
    zone = ((ur > 1132) & (ur < 1178)) | ((ur > 1576) & (ur < 1650))
    p0 = np.array(o2u(1315.0, 1700.0)); p1 = np.array(o2u(1315.0, 1600.0)); d = (p1 - p0) / 100.0
    se = np.zeros((31, 31), bool)
    for t in np.linspace(-15, 15, 61):
        se[int(round(15 + t * d[1])), int(round(15 + t * d[0]))] = True
    closed = nd.binary_closing(np.pad(m, 20), structure=se)[20:-20, 20:-20]
    return m | (closed & zone)


def turned_e(name, r0, r1, cen, a_fn, region, budget, relief, ends=(0.0, 0.0), q=QZ, bcap=None, n_theta=384,
             step=0.5, game_rows=None, game_theta=20, inset=2.0):
    """A round part turned round the grip's centre line, oval (depth = q x width, never more than bcap), as wide
    as a_fn(row) says. Painted along the picture's sagging arcs and from a little inside the outline."""
    rws = np.arange(r0, r1 + step * 0.5, step)
    def half_a(row):
        r = a_fn(row)
        ea, eb = ends
        if ea:
            r = r - ea * (1 - np.sqrt(np.clip(1 - (np.clip((r0 + ea) - row, 0, ea) / ea) ** 2, 0, 1)))
        if eb:
            r = r - eb * (1 - np.sqrt(np.clip(1 - (np.clip(row - (r1 - eb), 0, eb) / eb) ** 2, 0, 1)))
        return np.maximum(r, 0.5)
    def half_b(row):
        b = q * half_a(row)
        return np.minimum(b, bcap) if bcap else b
    def radius(S, T):
        row = -S
        A, B = half_a(row), half_b(row)
        return 1.0 / np.sqrt((np.sin(T) / A) ** 2 + (np.cos(T) / B) ** 2)
    def make(rw, nt):
        V, F = L.revolve(-rw, radius, np.zeros(3), [0, 1, 0], [0, 0, 1], n_theta=nt)
        V[:, 0] += cen(-V[:, 1])
        return V, F
    V, F = make(rws, n_theta)
    gr = np.linspace(r0, r1, game_rows or int(np.clip(budget / (2 * game_theta), 3, 80)))
    p = L.Part(name, V, F, fill="rot", axis=(np.array([float(cen((r0 + r1) / 2)), 0, 0]), np.array([0, 1.0, 0])),
               region=region, budget=budget, relief=relief, game=lambda: make(gr, game_theta))
    p.squeeze = sag_squeeze(cen, half_a, half_b, inset)
    p.half_a, p.half_b = half_a, half_b
    return p


def sag_squeeze(cen, half_a, half_b, inset):
    def sq(Q):
        row = -Q[:, 1]; c = cen(row); A = np.maximum(half_a(row), 1.0); B = np.maximum(half_b(row), 1.0)
        k = np.clip((A - inset) / A, 0.4, 1.0)
        zf = np.clip(Q[:, 2] / B, 0, 1)
        return np.c_[c + k * (Q[:, 0] - c), Q[:, 1] - sag(row) * zf, Q[:, 2]]
    return sq


def polyline_mask(shape, pts, width=1):
    im = Image.new("L", (shape[1], shape[0]), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(im).line([tuple(p) for p in pts], fill=255, width=width)
    return np.asarray(im) > 0


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def slab_walled(mask, origin_rc, step, profile):
    """A light blade for the game model: the same outline, built every few px with straight walls round the
    outline (thinning the million-triangle blade can swallow it). profile(sd, x, y, e) -> half thickness."""
    sdf = L.sdf_of_mask(mask)
    gy, gx = np.gradient(sdf)
    H, W = mask.shape
    R, C = np.meshgrid(np.arange(0, H - 1, step), np.arange(0, W - 1, step), indexing="ij")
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
    hh = np.maximum(profile(np.maximum(ps, 0) + 0.8, x, y, None), 0.25)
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


def dense_walls(V, F, max_edge):
    """Split the long triangles (a flat piece's edge walls) so the walls get points of their own to paint."""
    import trimesh
    V2, F2 = trimesh.remesh.subdivide_to_size(V, F, max_edge=max_edge, max_iter=6)
    return np.asarray(V2, float), np.asarray(F2, np.int64)


def to_manifold(V, F):
    import manifold3d as m3
    return m3.Manifold(m3.Mesh(vert_properties=np.ascontiguousarray(V, np.float32),
                               tri_verts=np.ascontiguousarray(F, np.uint32)))


def from_manifold(M):
    m = M.to_mesh()
    return np.asarray(m.vert_properties)[:, :3].astype(np.float64), np.asarray(m.tri_verts).astype(np.int64)


def drill(V, F, cx, cy, r, segs, refine=False):
    """A straight round hole along Z through a closed mesh (the lanyard hole). refine: split the long
    triangles of the hole's wall so it can be painted (dark) point by point."""
    import manifold3d as m3
    body = to_manifold(V, F)
    cyl = m3.Manifold.cylinder(400.0, r, r, segs, True).translate([cx, cy, 0.0])
    out = body - cyl
    if out.is_empty():
        raise RuntimeError("drilling the lanyard hole failed (status %s)" % body.status())
    if refine:
        out = out.refine_to_length(2.0)
    return from_manifold(out)


def plate_game(x0, x1, hz, rl, rr_, y_top, y_bot, ch, nseg):
    """The guard's game mesh: a rounded plate (edge-side end rounder) with chamfered edges, built
    straight from its outline (thinning the sculpt left saw-teeth along its edge)."""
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
    flip = np.einsum("ij,ij->i", fn, cen - V[-2:].mean(0)) < 0      # a convex plate: each face points away from its middle
    F[flip] = F[flip][:, [0, 2, 1]]
    return V, F


def main():
    t0 = time.time()
    P = kit.Pic("r5-the-ironwood-camp-knife.jpg", angle=ANG, center=CEN, pad=PAD, name=NAME, mask_fn=mask_fn)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    print(f"  picture turned upright: top row {P.top}, bottom row {P.bottom} (length {P.bottom - P.top} px)")
    brass = M & (h > 24) & (h < 65) & (s > 0.22) & (v > 0.3)
    blackc = M & ((s < 0.35) | (v < 0.1)) & (v < 0.45) & ~brass
    leather = M & ((h < 32) | (h > 330)) & (s > 0.3) & ~brass
    steel = M & (s < 0.3)
    parts = []
    lin = 1.0              # drafts: run with SCULPT_LIN=0.45 (every part built coarser)

    # ---------------- grip centre line (straight, fitted)
    ext = []
    rr = np.arange(1180, 1580)
    for r in rr:
        xs = np.nonzero(M[r, 1150:1480])[0] + 1150
        ext.append((xs.min(), xs.max()))
    ext = np.array(ext, float)
    gfit = np.polyfit(rr, ext.mean(1), 1)
    cen = lambda row: np.polyval(gfit, row)
    hw_pic = nd.uniform_filter1d((ext[:, 1] - ext[:, 0]) / 2, 5)
    print(f"  grip centre line leans {np.degrees(np.arctan(gfit[0])):.3f} deg; grip {2 * hw_pic.max():.0f} px wide at most")

    # ================= BLADE =================
    blade_geo = (M & (rows < 1046) & (cols > 1180) & (cols < 1420))
    blade_geo |= (cols >= RIC_L) & (cols <= RIC_R) & (rows >= 1040) & (rows <= 1096)
    blade_geo &= ~((rows > 1004) & ((cols < RIC_L - 0.5) | (cols > RIC_R + 0.5)))   # a shadow strip, not steel
    blade_geo = kit.largest(nd.binary_opening(blade_geo, iterations=1))
    blade_reg = M & steel & (rows < 1079) & (cols > 1180) & (cols < 1420)
    ol = kit.outline(blade_geo)
    cline = np.interp(rows, [95, 1000], [1321, 1310])
    gx = lambda row: np.interp(row, G_PTS[:, 1], G_PTS[:, 0])
    sharp = ol & (cols < cline) & (rows >= 97) & (rows <= EDGE_END)
    clip_ol = ol & (cols > gx(rows)) & (rows < CLIP_START + 4)
    spine_ol = ol & (cols > cline) & (rows >= CLIP_START - 4) & (rows < 1100)
    gline = polyline_mask(M.shape, G_PTS, 1)
    d_e = nd.distance_transform_edt(~sharp).astype(np.float32)
    d_c = nd.distance_transform_edt(~clip_ol).astype(np.float32)
    d_s = nd.distance_transform_edt(~spine_ol).astype(np.float32)
    d_g = nd.distance_transform_edt(~gline).astype(np.float32)
    T_fn = lambda row: np.interp(row, [95, 400, 1000], [3.0, 8.0, 10.8])     # half thickness at the grind line
    (dx0, dy0), (dx1, dy1) = DIAG; (sx0, sy0), (sx1, sy1) = SW_END
    diag_row = lambda x: dy0 + (x - dx0) * (dy1 - dy0) / (dx1 - dx0)
    swend_row = lambda x: sy0 + (x - sx0) * (sy1 - sy0) / (sx1 - sx0)

    def blade_h(x, row, sd):
        """Half thickness (px) of the blade at a picture point: the four flats meet in crisp lines."""
        T = T_fn(row)
        de, dc, ds, dg = (L.bilinear(f, x, row) for f in (d_e, d_c, d_s, d_g))
        right = x >= gx(row)
        # main flat: grind line (T) down to 2.2 px at the edge; then the 1.5 mm edge bevel
        u = de / np.maximum(de + dg, 1e-3)
        main = 2.2 + (T - 2.2) * u
        main = np.minimum(main, 0.35 + 0.30 * de)
        ric = smoothstep((row - np.interp(x, PLUNGE_X, PLUNGE_R)) / 2.5 + 0.5)       # the ricasso step
        main = main + (T - main) * ric
        # right of the grind line: clip bevel (false edge), dark spine bevel, full-thickness spine strip
        uc = dc / np.maximum(dc + dg, 1e-3)
        clip = 2.0 + (T - 2.0) * uc
        us = ds / np.maximum(ds + dg, 1e-3)
        sw = 0.55 * T + 0.45 * T * us
        w_sw = smoothstep((row - diag_row(x)) / 2.0 + 0.5)          # below the diagonal: the spine band
        w_flat = smoothstep((row - swend_row(x)) / 2.0 + 0.5)       # below the angled step: full thickness
        rside = clip + (sw - clip) * w_sw
        rside = rside + (T - rside) * w_flat
        hz = np.where(right, rside, main)
        Rr = 2.0; p = 2.5
        rnd = T * (1 - (1 - np.minimum(sd, Rr) / Rr) ** p) ** (1 / p)
        return np.minimum(hz, np.maximum(rnd, np.minimum(hz, 0.35 + 0.3 * sd)))

    def blade_prof(sd, x, y, e):
        return blade_h(x, -y, sd) * (sd > 0)
    bpart = kit.plate("blade", blade_geo, blade_prof, 0.76 / lin, blade_reg, 2000, [(P.det, 0.3)])
    bpart.V, bpart.F = dense_walls(bpart.V, bpart.F, 2.0)
    # the last few px above the guard are the guard's top face and its shadow in the picture: the ricasso
    # there copies the steel just above
    bpart.squeeze = lambda Q: np.c_[Q[:, 0], np.maximum(Q[:, 1], -1066.0), Q[:, 2]]
    r_, c_ = np.nonzero(blade_geo); br0, bc0 = r_.min() - 4, c_.min() - 4
    def blade_game():
        Vg, Fg = slab_walled(blade_geo[br0:r_.max() + 5, bc0:c_.max() + 5], (br0, bc0), 4.0,
                             lambda sd, x, y, e: blade_h(x, -y, sd))
        return L.simplify(Vg, Fg, 2000)
    bpart.game = blade_game
    parts.append(bpart)

    # ================= GUARD PLATE =================
    # outline seen from above (X across, Z depth): the edge-side end rounder, the spine-side end squarer
    xg0, xg1 = GUARD_X
    gz = np.arange(-GUARD_HZ - 4, GUARD_HZ + 5, 1.0); gxx = np.arange(xg0 - 4, xg1 + 5, 1.0)
    ZZ, XX = np.meshgrid(gz, gxx, indexing="ij")
    def rrect(X, Z, x0, x1, hz, rl, rr_):
        rad = np.where(X < (x0 + x1) / 2, rl, rr_)
        cxp = np.clip(X, x0 + rad, x1 - rad); czp = np.clip(Z, -hz + rad, hz - rad)
        return np.hypot(X - cxp, Z - czp) <= rad
    gmask = rrect(XX, ZZ, xg0, xg1, GUARD_HZ, 52.0, 24.0)
    GHT = (GUARD_BOT - GUARD_TOP) / 2; GYC = -(GUARD_TOP + GUARD_BOT) / 2
    def gprof(sd, x, y, e):
        Rr = 5.0; p = 2.5
        return GHT * (1 - (1 - np.minimum(sd, Rr) / Rr) ** p) ** (1 / p)
    def guard_mesh(step):
        V, F = L.slab(gmask, (0, 0), step, gprof)
        X = V[:, 0] + gxx[0]; Z = (-V[:, 1]) + gz[0]
        return np.c_[X, GYC + V[:, 2], Z], F
    Vgd, Fgd = dense_walls(*guard_mesh(1.1 / lin), 2.0)
    guard_reg = brass & (rows >= 1045) & (rows <= 1112) & ~((cols > RIC_L - 3) & (cols < RIC_R + 3) & (rows < 1080))
    gpart = L.Part("guard", Vgd, Fgd, fill="nearest", region=guard_reg, budget=500, relief=[(P.det, 0.5)],
                   game=lambda: plate_game(xg0, xg1, GUARD_HZ, 52.0, 24.0, -GUARD_TOP, -GUARD_BOT, 3.0, 18))
    parts.append(gpart)

    # ================= COLLAR, SPACERS =================
    def right_half(r0, r1):
        rws = np.arange(int(r0), int(r1) + 1)
        a = np.array([(np.nonzero(M[r, 1300:1520])[0].max() + 1300 - cen(r)) if M[r, 1300:1520].any() else 0 for r in rws], float)
        return rws, a
    crw, ca = right_half(1096, 1145)
    ca = np.maximum.accumulate(ca[::-1])[::-1]          # never narrower toward the guard
    ca = nd.uniform_filter1d(ca, 3)
    c_a = lambda row: np.interp(row, crw, np.minimum(ca, 128.0))
    col_reg = brass & (rows >= 1098) & (rows <= 1150) & (np.abs(cols - GC) < 100)
    parts.append(turned_e("collar", COLLAR[0], COLLAR[1], cen, c_a, col_reg, 380, [(P.det, 0.6)],
                          ends=(0.0, 1.5), bcap=GUARD_HZ - 3, step=0.4, game_theta=20))
    def ring(name, r0, r1, kind, rad):
        band = (rows >= r0 - 2) & (rows <= r1 + sag(r1) + 3) & (np.abs(cols - GC) < rad + 2)
        reg = M & band & (brass if kind == "brass" else blackc)
        if reg.sum() < 50:
            reg = M & band
        return turned_e(name, r0, r1, cen, const(rad), reg, 160, [(P.det, 0.3)], ends=(1.2, 1.2), step=0.3,
                        game_theta=20, game_rows=3, inset=1.5)
    for nm, r0, r1, kind in RINGS_G:
        parts.append(ring(nm, r0, r1, kind, 88.0 if kind == "black" else 86.5))

    # ================= GRIP: five ribs of stacked leather =================
    grw = np.arange(int(GRIP[0]) - 5, int(GRIP[1]) + 6)
    _, ga = right_half(grw[0], grw[-1])
    _, la = (lambda rws: (rws, np.array([cen(r) - (np.nonzero(M[r, 1150:1320])[0].min() + 1150) if M[r, 1150:1320].any() else 0 for r in rws], float)))(grw)
    env = nd.uniform_filter1d(nd.maximum_filter1d((ga + la) / 2, 61), 41)       # the ribs' outer envelope
    def grip_a(row):
        e = np.interp(row, grw, env)
        dip = np.zeros_like(np.asarray(row, float))
        for g in GROOVES:
            t = (np.asarray(row, float) - g) / 13.0
            dip = np.maximum(dip, 9.0 * np.clip(1 - t ** 2, 0, 1) ** 1.5)
        # the washer stack's rounded ends against the spacers
        t0 = np.clip((np.asarray(row, float) - GRIP[0]) / 10.0, 0, 1); t1 = np.clip((GRIP[1] - np.asarray(row, float)) / 10.0, 0, 1)
        end = 3.0 * (1 - np.sqrt(1 - (1 - np.minimum(t0, t1)) ** 2))
        return e - dip - end
    grip_reg = leather & (rows >= GRIP[0] - 2) & (rows <= GRIP[1] + 14) & (np.abs(cols - GC) < 100)
    lv = nd.gaussian_filter(v, 0.8) - nd.gaussian_filter(v, 3.0)
    washer = nd.gaussian_filter((grip_reg & (lv < -0.035)).astype(np.float32), 0.8)
    gpt = turned_e("grip", GRIP[0], GRIP[1], cen, grip_a, grip_reg, 1500, [(P.det, 0.8), (washer, -0.8)],
                   step=0.6, n_theta=400, game_theta=20, game_rows=60, inset=2.5)
    parts.append(gpt)
    print(f"  grip: {2 * grip_a(np.array([1280.0]))[0]:.0f} px wide on a rib, grooves {9.0:.0f} px deep")
    for nm, r0, r1, kind in RINGS_P:
        parts.append(ring(nm, r0, r1, kind, 86.0 if kind == "black" else 84.5))

    # ================= POMMEL with the lanyard hole =================
    prw, pa = right_half(POMMEL[0], BUTT)
    pa = nd.uniform_filter1d(pa, 5)
    a_d = float(pa[prw == int(DOME)][0])
    dome = prw > DOME
    pa[dome] = a_d * np.sqrt(np.clip(1 - ((prw[dome] - DOME) / (BUTT - DOME)) ** 2, 0, 1))
    p_a = lambda row: np.interp(row, prw, pa)
    def pommel_mesh(step, nt):
        yt = np.r_[POMMEL[0], np.arange(POMMEL[0], BUTT - 2, step), np.linspace(BUTT - 2, BUTT, 4)]
        rt = np.r_[0.0, p_a(yt[1:])]
        rt[-1] = 0.0
        rt[1:-1] = np.maximum(rt[1:-1], 1.0)
        V, F = L.lathe(rt, -yt, None, np.zeros(3), axis=(0, 1, 0), ref=(1, 0, 0), n_theta=nt)
        V[:, 0] += cen(-V[:, 1]); V[:, 2] *= QZ
        return drill(V, F, HOLE[0], -HOLE[1], HOLE_R, max(16, nt // 6), refine=(step < 2))
    Vp, Fp = pommel_mesh(0.5 / lin, int(384 * lin))
    pom_reg = brass & (rows >= POMMEL[0] - 4) & (cols > 1236) & ~(np.hypot(cols - HOLE[0], rows - HOLE[1] - 4) < HOLE_R + 4)
    ppart = L.Part("pommel", Vp, Fp, fill="rot", axis=(np.array([float(cen(1680.0)), 0, 0]), np.array([0, 1.0, 0])),
                   region=pom_reg, budget=800, relief=[(P.det, 0.6)], game=lambda: pommel_mesh(9.0, 24))
    psq = sag_squeeze(cen, p_a, lambda row: QZ * p_a(row), 2.5)
    def pom_sq(Q):          # the rounded end paints from above the bright rim light along its bottom edge
        q = psq(Q); q[:, 1] = np.maximum(q[:, 1], -(BUTT - 12.0)); return q
    ppart.squeeze = pom_sq
    parts.append(ppart)

    # ================= LANYARD (charm): one closed loop of braided cord, and the knot =================
    zf = QZ * float(p_a(HOLE[1])) * np.sqrt(1 - ((HOLE[0] - cen(HOLE[1])) / float(p_a(HOLE[1]))) ** 2)
    hx, hr = HOLE
    ctrl = np.array([                       # (col, row, z): out of the front of the hole ...
        [hx, hr, zf - 4], [hx - 1, hr + 2, zf + 12], [1240, 1687, zf * 0.92], [1200, 1686, zf * 0.72],
        [1150, 1674, zf * 0.5], [1100, 1656, zf * 0.3], [1070, 1647, zf * 0.15],
        [1046, 1640, 6.0], [1030, 1626, 0.0], [1046, 1613, -6.0],      # ... through the knot ...
        [1070, 1617, -zf * 0.15], [1100, 1619.5, -zf * 0.28], [1150, 1620, -zf * 0.45], [1200, 1627, -zf * 0.62],
        [1228, 1633, -zf * 0.8], [1250, 1652, -zf - 12], [hx - 1, hr - 2, -zf - 12],   # ... back round the pommel
        [hx, hr, -zf + 4], [hx, hr, -zf * 0.4], [hx, hr, zf * 0.4]])                  # ... and through the hole
    # a smooth closed curve through the control points
    from scipy.interpolate import splprep, splev
    pts = np.c_[ctrl[:, 0], -ctrl[:, 1], ctrl[:, 2]]
    tck, _ = splprep(pts.T, s=0, per=1, k=3)
    path = np.array(splev(np.linspace(0, 1, int(3200 * lin), endpoint=False), tck)).T
    seg = np.linalg.norm(np.roll(path, -1, 0) - path, axis=1); Lp = float(seg.sum())
    PITCH = 22.0                            # one braid crossing every 5 mm
    def cord_r(t, q):
        sp = 2 * np.pi * t * Lp / PITCH
        b1 = np.cos(sp + 2 * q); b2 = np.cos(sp - 2 * q + np.pi / 2)
        return CORD_R * (1 + 0.055 * np.maximum(b1, b2))
    Vc, Fc = L.tube(path, cord_r, n_around=int(56 * lin), closed=True)
    cord_reg = M & (rows > 1588) & (rows < 1712) & (cols < 1300) & ~brass & (leather | blackc) & ~((cols > 1236) & (rows < 1645))
    knot_m = M & (cols < 1094) & (rows > 1582) & (rows < 1690)
    knot_m = kit.largest(nd.binary_opening(knot_m, iterations=2))
    cord_reg &= ~nd.binary_erosion(knot_m, iterations=6)
    ng = 56
    cpart = L.Part("cord", Vc, Fc, fill="through", region=cord_reg, budget=900, relief=[(P.det, 0.9)],
                   game=lambda: L.tube(path[::max(1, len(path) // ng)], CORD_R, n_around=8, closed=True))
    tree = cKDTree(path)
    def cord_sq(Q):                         # paint from a little inside the painted cord, not its rim light
        j = tree.query(Q)[1]; Pc = path[j]
        return np.c_[Pc[:, 0] + 0.75 * (Q[:, 0] - Pc[:, 0]), Pc[:, 1] + 0.75 * (Q[:, 1] - Pc[:, 1]), Q[:, 2]]
    cpart.squeeze = cord_sq
    parts.append(cpart)
    kpart = kit.plate("knot", knot_m, kit.round_prof(21.0), 0.6 / lin, knot_m, 300, [(P.det, 1.6)])
    parts.append(kpart)
    print(f"  cord loop {Lp * 1:.0f} px long, {2 * CORD_R:.0f} px thick; knot {knot_m.sum()} px")

    # ================= paint fixes (after the painting step, before relief and colour) =================
    hole_dark = np.array([1287.0, 1688.0])
    def fix_src(parts):
        for p in parts:
            if p.name == "guard":
                X, Y, Z = p.V[:, 0], p.V[:, 1], p.V[:, 2]
                N = p.N
                shear = GUARD_SLOPE * (X - GC)
                Xc = np.clip(X, xg0 + 6, xg1 - 6)
                # the top face's band is hidden behind the blade in the middle: copy it from beside the blade
                Xt = Xc
                top_row = GUARD_FACE[0] + (np.clip(Z, -GUARD_HZ, GUARD_HZ) + GUARD_HZ) / (2 * GUARD_HZ) * (GUARD_FACE[1] - GUARD_FACE[0])
                # behind the blade the band is hidden: there it copies the top of the front strip, blended in
                wb = smoothstep((np.minimum(Xc - (RIC_L - 14), (RIC_R + 14) - Xc)) / 12.0)
                top_row = top_row * (1 - wb) + (GUARD_EDGE[0] + 2.0 + (np.clip(Z, -GUARD_HZ, GUARD_HZ) + GUARD_HZ) / (2 * GUARD_HZ) * 13.0) * wb
                edge_row = GUARD_EDGE[0] + (-Y - GUARD_TOP) / (GUARD_BOT - GUARD_TOP) * (GUARD_EDGE[1] - GUARD_EDGE[0])
                ny = N[:, 1]
                topf = np.abs(ny) > 0.55                        # top face (and the hidden bottom face copies it)
                src_c = np.where(topf, Xt, Xc)
                src_r = np.where(topf, top_row, np.clip(edge_row, GUARD_EDGE[0] + 1, GUARD_EDGE[1] - 1)) + GUARD_SLOPE * (src_c - GC)
                sc_, sr_ = L.clamp_region(src_c, src_r, L.region_index(guard_reg))
                p.src = np.c_[sc_, sr_]
                print(f"  guard: top face {topf.mean() * 100:.0f}% of its points, painted from its band")
            if p.name == "pommel":
                rel = np.hypot(p.V[:, 0] - HOLE[0], p.V[:, 1] + HOLE[1])
                inh = rel < HOLE_R + 0.6
                ang = np.arctan2(p.V[:, 1] + HOLE[1], p.V[:, 0] - HOLE[0])
                p.src[inh] = np.c_[hole_dark[0] + 2 * np.cos(ang[inh]), hole_dark[1] + 4 * np.sin(ang[inh])]
                print(f"  pommel: {inh.sum()} points inside the lanyard hole painted dark")
    # ================= save =================
    BLADE_BASE = np.array([(RIC_L + RIC_R) / 2, -GUARD_TOP, 0.0])
    tip_b = np.array([TIP[0], -TIP[1], 0.0])
    scale = LENGTH_M / (BUTT - TIP[1])
    lean = -np.arctan(gfit[0])
    FLIP = np.diag([-1.0, 1.0, -1.0])
    ROT = FLIP @ np.array([[np.cos(lean), -np.sin(lean), 0], [np.sin(lean), np.cos(lean), 0], [0, 0, 1.0]])
    GRIP_ROW = (GRIP[0] + GRIP[1]) / 2
    origin = np.array([float(cen(GRIP_ROW)), -GRIP_ROW, 0.0])
    w = lambda p_: [round(float(x), 4) for x in kit.to_world(p_, origin, scale, ROT)]
    pivot = np.array([HOLE[0], -HOLE[1], 0.0])
    knot_c = np.array([np.nonzero(knot_m)[1].mean(), -np.nonzero(knot_m)[0].mean(), 0.0])
    rest = L.normalize(np.asarray(kit.to_world(knot_c, origin, scale, ROT)) - np.asarray(kit.to_world(pivot, origin, scale, ROT)))
    cm = lambda px: round(px * scale * 100, 1)
    hwb = (RIC_R - RIC_L) / 2
    extra = dict(pic_view=dict(roll=round(float(ANG + np.degrees(lean)), 3), back=1),
                 blade_base=w(BLADE_BASE), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - BLADE_BASE) * scale), 4),
                 blade_half_width_base_m=round(float(hwb * scale), 4),
                 blade_thickness_base_m=round(float(2 * 10.8 * scale), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=round(float((GRIP[1] - GRIP[0]) * scale), 4),
                 charm_pivot=w(pivot), charm_rest_direction=[round(float(x), 3) for x in rest],
                 catalog_id="R5", owner=None, kind="camp knife", group_label="Knives",
                 origin=("The grip point: on the grip's centre line halfway along the leather (the middle of the "
                         "third of five ribs), where the middle of the hand sits. The point is up (+Y); the cutting "
                         "edge faces +X; the flat faces +Z and -Z, his painted side -Z. The lanyard (charm) has its "
                         "own origin at the pommel's lanyard hole."),
                 size_note=(f"38 cm from the point to the end of the pommel (proposal); the lanyard is extra. Blade "
                            f"{cm(np.linalg.norm(tip_b - BLADE_BASE))} cm long, {cm(2 * hwb)} cm wide, 5 mm thick at the "
                            f"spine; guard {cm(xg1 - xg0)} x {cm(2 * GUARD_HZ)} cm; grip {cm(GRIP[1] - GRIP[0])} cm long, "
                            f"{cm(2 * float(env.max()))} x {cm(2 * QZ * float(env.max()))} cm (flat oval; width as painted); "
                            f"cord {cm(2 * CORD_R)} cm thick."))
    weights = {"blade": 1.5, "guard": 3.0, "collar": 2.2, "grip": 1.5, "pommel": 2.2, "cord": 2.6, "knot": 2.8}
    weights.update({nm: 2.0 for nm, *_ in RINGS_G + RINGS_P})
    finish(NAME, TITLE, "blades", parts, L.Camera(), M.shape, P.pic, scale, origin, rot=ROT,
           groups={"blade": ["blade"], "charm": ["cord", "knot"], "hilt": None}, weights=weights,
           pivots={"charm": pivot}, extra=extra, t0=t0, pre_relief=fix_src)


def finish(name, title, group, parts, cam, shape, pic, scale, origin, groups, weights, rot=np.eye(3), pivots=None,
           extra=None, t0=None, pre_relief=None):
    """kit.finish_nodes, with three changes (as the spear and axe scripts do): pre_relief(parts) may change
    where points are painted from; the colours are baked from the sculpt's un-raised surface (so the raised
    braid, washer lines and pitting keep their colour); the texture is shared by weight (busy parts get more
    pixels per centimetre)."""
    t0 = t0 or time.time()
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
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
    piv = {k: kit.to_world(vv, origin, scale, rot) for k, vv in (pivots or {}).items()}
    path = os.path.join(kit.OUTROOT, name + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, title, gidx, pivots=piv, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, vv).sum()) for k, vv in gidx.items()}
    info = dict(id=name, name=title, group=group, file=name + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    if piv:
        info["pivots_m"] = {k: [round(float(x), 4) for x in vv] for k, vv in piv.items()}
    if extra:
        info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, name + ".json"), "w"), indent=1)
    os.makedirs(SCR, exist_ok=True)
    json.dump({p.name: [int(p.ntri), int(p.game_tris)] for p in parts}, open(os.path.join(SCR, "parts.json"), "w"), indent=1)
    print(str(info))
    return info


if __name__ == "__main__":
    main()
