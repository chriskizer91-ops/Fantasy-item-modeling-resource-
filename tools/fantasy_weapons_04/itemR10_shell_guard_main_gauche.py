"""R10 The Shell-Guard Main-Gauche (a parrying dagger): sculpt, paint, bake.

How his picture was read. The picture is turned 111.2 degrees anticlockwise so the blade points straight up; every
number below is a pixel of that upright picture. Laid out like that the dagger is 1,779 px from the point to the end
of the pommel button, so at 50 cm one pixel is 0.28 mm.
  blade      stiff and straight, tapering evenly to a needle point, 2.2 cm wide where it leaves the ricasso.
             ONE sharp edge: the right-hand edge in the upright picture (the lower edge in his picture) is ground
             to a fine edge; the left-hand edge is the spine, square and blunt, and carries the notches. A bright
             line runs the whole length about a quarter of the way in from the spine: it is a real ridge. Between
             spine and ridge is a narrow steep face; from the ridge a wide flat face runs down to the edge. So the
             blade is thick at the ridge (6.5 mm by the ricasso), 4.6 mm at the spine, sharp at the edge, and thins
             to under a millimetre at the point.
  notches    NINE small round-bottomed notches (the brief said about eight), one every 1.1 cm along the spine on
             the third of the blade nearest the ricasso, cut straight through the spine, as painted.
  ricasso    the thick plain block next to the guard, 2.5 cm wide and 8.4 mm thick, with narrow chamfers along its
             two long edges (the strips down each side in the picture) and a sloping step where the ground blade
             starts.
  collar     a steel block round the foot of the ricasso with a brass band below it: "the brass collar where the
             blade passes through". Under it the quillon block, which the quillons pass through.
  quillons   one very long straight iron bar, eight-sided, 22.7 cm from tip to tip, thickest at the block (8.4 mm)
             and a little thinner toward the ends (6.5 mm). Each end has a turned knob: a brass collar, a steel bulb
             with brass rims and a small brass button. In the picture the bar leans 7 degrees (his camera is close and
             a little to one side); it is built square to the blade and painted along its painted lean.
  shell      the big piece. A curved steel plate 2 mm thick with a raised rolled rim all round its free edges and
             along the quillons. Its wide base runs under the quillons, 9 cm wide, slightly bowed. From there one
             long edge (the near rim in his picture) runs diagonally across the front of the grip, about 1.5 cm in
             front of it, from the spine side to the edge side; the other part of the plate rolls back round the
             cutting-edge side of the grip (the knuckle side) like a sail whose edge curls over, and its far edge
             comes round behind. Toward the pommel the plate narrows into a curled strip that ends on the pommel.
             That is why the picture shows the plate's hammered outer face near the quillons and its inner face near
             the pommel, and why the grip is seen beside it through an open space: the space between grip and plate
             is real and open (about 0.5 cm at the top of the grip, 1 to 1.5 cm along the rest of it). The shape, row by row, is a curve read
             from three lines of the picture: the near rim, the right-hand outline and the far rim. The inner face is
             painted from the stretch of inner face his picture shows (plain dark hammered steel); the parts of the
             outer face that face away copy the seen outer face.
  side ring  a ring of flat steel bar on the spine side of the block, 3.7 cm across (the brief guessed 5 cm; the
             picture shows 3.7), 4.8 mm wide and 4 mm deep, with a real open middle 2.8 cm across. Its face is turned
             about 24 degrees toward the pommel and the spine side (read from the ellipse of its opening and from
             which side its inner wall shows). A short flat strap joins its lower edge to the block, fixed with a
             domed brass stud.
  grip       brown leather over a swelling core, 6.9 cm long, 3.0 cm wide at its widest (as painted) and made oval,
             three quarters as deep (2.2 cm). One spiral groove runs round it almost seven times, and a fine twisted
             iron wire lies in it (painted from the bright strand he painted, found within a pixel or two). A brass
             ferrule at each end.
  pommel     a small round steel ball, a little flattened, 2.7 cm across with a raised band round its middle, a
             steel neck above it and a small brass button at the end.
  straightened  In his picture the grip is not quite in line with the blade: it sits 4 mm to one side at the
             quillons and leans 4.6 degrees, so the pommel is 1.4 cm off the blade's line. A real dagger is straight,
             so the grip, shell and pommel were built on the blade's line and are painted from where he painted them.
Nothing hangs and nothing glows.
Size (proposal): 50 cm from the point to the end of the pommel button.
Origin (proposal): the grip point is 0,0,0: on the centre line halfway along the leather grip, the middle of the hand.
The point is up (+Y), the cutting edge faces +X, his painted side faces +Z.
Nodes: "blade" (the steel blade with its ricasso), "hilt" (everything else).
Run through the build lock:  flock /home/claude/work/fw04/build.lock python3 itemR10_shell_guard_main_gauche.py
Drafts: SCULPT_LIN=0.45 builds every part coarser.
"""
import os, time, json
import numpy as np
from scipy import ndimage as nd
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree
import kit, lib17 as L

NAME, TITLE = "r10-the-shell-guard-main-gauche", "The Shell-Guard Main-Gauche"
LENGTH_M = 0.50                       # proposal: point to the end of the pommel button
ANG, CEN, PAD = 111.2268, (900.0, 516.41), 640
SCR = "/home/claude/work/fw04/r10-the-shell-guard-main-gauche"
AX = 1540.0                           # the blade's centre line (column of the upright picture)
TIP = np.array([1539.5, 292.0])       # the point
BUTT_ROW = 2070.6                     # end of the pommel button (built rows)
GRIP_ROW = 1823.0                     # the grip point: halfway along the leather
LIN = float(os.environ.get("SCULPT_LIN", "1"))

# ---- the hilt in his picture leans 4.6 degrees and sits a little to one side: picture <-> built (rows down)
TH = np.arcsin(0.0807); CT, ST = np.cos(TH), np.sin(TH)
H_R0, H_PA0 = 1575.0, 1526.2          # at row 1575 the painted grip line is at column 1526.2


def m2p(x, r):
    """Built point (column x, row r) of the grip, shell or pommel -> where his picture shows it."""
    dc, dr = np.asarray(x, float) - AX, np.asarray(r, float) - H_R0
    return H_PA0 + CT * dc - ST * dr, H_R0 + ST * dc + CT * dr


def p2m(c, r):
    dc, dr = np.asarray(c, float) - H_PA0, np.asarray(r, float) - H_R0
    return AX + CT * dc + ST * dr, H_R0 - ST * dc + CT * dr


def rm(row):
    """A picture row along the painted grip line -> built row."""
    return H_R0 + (np.asarray(row, float) - H_R0) / CT


def axis_p(row):
    return -0.0809 * np.asarray(row, float) + 1653.66


# ---- the quillons lean 7 degrees in the picture: built row 1553 -> painted row 1552.7 + 0.1213 (col - 1540)
Q_ROW, Q_SLOPE = 1553.0, 0.1213


def q_sq(Q):
    return np.c_[Q[:, 0], Q[:, 1] - Q_SLOPE * (Q[:, 0] - AX) + 0.3, Q[:, 2]]


# ---- the shell's three painted lines (picture col, row)
RIGHT = np.array([(1701, 1596), (1695, 1602), (1690, 1620), (1688, 1650), (1685, 1680), (1684, 1710), (1682, 1740),
                  (1681, 1770), (1678, 1800), (1675, 1830), (1669, 1860), (1661, 1890), (1651, 1920), (1638, 1940),
                  (1622, 1956), (1604, 1968), (1580, 1980), (1560, 1988), (1540, 1996)], float)
NEAR = np.array([(1381, 1566), (1388, 1578), (1398, 1596), (1416, 1620), (1446, 1650), (1466, 1668), (1484, 1680),
                 (1498, 1690), (1511, 1700), (1523, 1710), (1534, 1720), (1543, 1730), (1554, 1740), (1565, 1750),
                 (1575, 1760), (1584, 1770), (1592, 1780), (1601, 1790), (1609, 1800), (1615, 1810), (1621, 1820),
                 (1627, 1830), (1633, 1840), (1638, 1850), (1642, 1860), (1645, 1870), (1647, 1880), (1648, 1890)], float)
FAR = np.array([(1590, 1780), (1592, 1800), (1592, 1830), (1591, 1860), (1589, 1872), (1586, 1890), (1584, 1902),
                (1580, 1914), (1576, 1926), (1571, 1938), (1564, 1950), (1553, 1962), (1538, 1974), (1525, 1980),
                (1515, 1986), (1508, 1992)], float)


def line_m(P):
    x, r = p2m(P[:, 0], P[:, 1]); o = np.argsort(r)
    return r[o], x[o] - AX


# The shell, row by row (built rows; u = across from the centre line, z = toward the viewer). Each row of the
# plate is part of an ellipse: half-width a, half-depth b, centre depth zc. Its right-most point is the painted
# right-hand outline; where the near rim and the far rim are painted, the ellipse passes through them; elsewhere
# (hidden) the far rim's angle comes from the table below, so the plate is a gentle bow at the quillons and rolls
# over into a curl further down.
R_TOP, R_APEX, D_ROW = 1572.0, 2003.0, 1774.0
KR = np.array([1572, 1600, 1650, 1700, 1740, 1774, 1810, 1850, 1880, 1910, 1940, 1965, 1990, 2003.0])
KA = np.array([340, 280, 190, 125, 92, 72, 64, 58, 54, 48, 40, 32, 22, 17.0])
KB = np.array([24, 32, 44, 52, 56, 58, 56, 52, 48, 42, 34, 24, 13, 9.0])
KZ = np.array([-9, -5, 2, 8, 6, 2, 0, -2, -4, -5, -5, -4, -2, -1.0])
KF = np.radians([62, 45, 12, -40, -82, -104])            # far rim angle where it is hidden (rows 1572..1774)
KNR = np.array([1910, 1940, 1965, 1990, 2003.0]); KN = np.radians([6, 2, 0, -2, -3])
SHELL_H = 3.55                                           # half the plate's thickness (2 mm in all)
RIM_R = 4.6                                              # the rolled rim's radius (1.3 mm)
_LINES = None


def _lines():
    global _LINES
    if _LINES is None:
        rR, uR = line_m(RIGHT); rN, uN = line_m(NEAR); rF, uF = line_m(FAR)
        rR = np.r_[rR, 2010.0]; uR = np.r_[uR, 44.0]
        rF = np.r_[rF, 2010.0]; uF = np.r_[uF, 12.0]
        _LINES = (rR, uR, rN, uN, rF, uF)
    return _LINES


def _f(r, K, V):
    return PchipInterpolator(K, V)(np.clip(r, K[0], K[-1]))


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def shell_params(r):
    r = np.asarray(r, float)
    rR, uR, rN, uN_, rF, uF_ = _lines()
    R = np.interp(r, rR, uR)
    a = _f(r, KR, KA); b = _f(r, KR, KB); zc = _f(r, KR, KZ)
    aF_tab = _f(r, KR[:6], KF)
    uF = np.interp(r, rF, uF_)
    aF_der = -np.arccos(np.clip((uF - (R - a)) / a, -1, 1))
    w = smoothstep((r - (D_ROW - 24)) / 30.0)
    aF = aF_tab * (1 - w) + aF_der * w
    uc = R - a * np.cos(np.maximum(aF, 0))
    uN = np.interp(r, rN, uN_, left=uN_[0] - 0.62 * (rN[0] - r.min()) if r.min() < rN[0] else uN_[0])
    aN_der = np.arccos(np.clip((uN - uc) / a, -1, 1))
    w2 = smoothstep((r - 1880) / 30.0)
    aN = aN_der * (1 - w2) + _f(r, KNR, KN) * w2
    return dict(R=R, a=a, b=b, zc=zc, uc=uc, aN=aN, aF=aF)


def shell_mid(r, s):
    p = shell_params(r)
    al = p["aN"] + (p["aF"] - p["aN"]) * s
    u = p["uc"] + p["a"] * np.cos(al); z = p["zc"] + p["b"] * np.sin(al)
    return np.c_[AX + u, -np.asarray(r, float), z], al, p


def shell_grid(nr, ns):
    rr = np.linspace(R_TOP, R_APEX, nr); ss = np.linspace(0, 1, ns)
    Rg, Sg = np.meshgrid(rr, ss, indexing="ij")
    P, al, p = shell_mid(Rg.ravel(), Sg.ravel())
    P = P.reshape(nr, ns, 3)
    dPr = np.gradient(P, axis=0); dPs = np.gradient(P, axis=1)
    n = L.normalize(np.cross(dPs, dPr))
    out = np.stack([P[..., 0] - AX - p["uc"].reshape(nr, ns), np.zeros((nr, ns)), P[..., 2] - p["zc"].reshape(nr, ns)], -1)
    flip = np.einsum("ijk,ijk->ij", n, out) < 0
    n[flip] *= -1
    return rr, ss, P, n, al.reshape(nr, ns)


def shell_solid(nr, ns, h=SHELL_H):
    """The plate as a closed solid: outer face, inner face and four thin walls. Returns V, F and, per point,
    (row, s, side) with side +1 outer, -1 inner, 0 wall."""
    rr, ss, P, n, al = shell_grid(nr, ns)
    O = (P + n * h).reshape(-1, 3); I = (P - n * h).reshape(-1, 3)
    ids = np.arange(nr * ns).reshape(nr, ns)
    a = ids[:-1, :-1].ravel(); b = ids[:-1, 1:].ravel(); c = ids[1:, :-1].ravel(); d = ids[1:, 1:].ravel()
    Fq = np.r_[np.c_[a, b, c], np.c_[b, d, c]]
    N0 = nr * ns
    fo = np.cross(O[Fq[:, 1]] - O[Fq[:, 0]], O[Fq[:, 2]] - O[Fq[:, 0]])
    nf = n.reshape(-1, 3)[Fq].mean(1)
    if (np.einsum("ij,ij->i", fo, nf) < 0).mean() > 0.5:
        Fq = Fq[:, [0, 2, 1]]
    Fo = Fq; Fi = Fq[:, [0, 2, 1]] + N0
    # walls: (outer i, outer j, inner i, inner j) along each boundary
    def wall(e):
        i0, i1 = e[:-1], e[1:]
        return np.r_[np.c_[i0, i1, i0 + N0], np.c_[i1, i1 + N0, i0 + N0]]
    W = [wall(ids[:, 0]), wall(ids[:, -1]), wall(ids[0, :]), wall(ids[-1, :])]
    V = np.r_[O, I]
    cen_all = P.reshape(-1, 3)
    Fw = []
    for k, w in enumerate(W):
        fn = np.cross(V[w[:, 1]] - V[w[:, 0]], V[w[:, 2]] - V[w[:, 0]])
        m = V[w].mean(1)
        e = [ids[:, 0], ids[:, -1], ids[0, :], ids[-1, :]][k]
        if k == 0:
            ref = -np.gradient(P, axis=1)[:, 0]
        elif k == 1:
            ref = np.gradient(P, axis=1)[:, -1]
        elif k == 2:
            ref = -np.gradient(P, axis=0)[0]
        else:
            ref = np.gradient(P, axis=0)[-1]
        ref = np.repeat(ref[:-1], 2, axis=0)
        ok = np.einsum("ij,ij->i", fn, ref) >= 0
        Fw.append(np.where(ok[:, None], w, w[:, [0, 2, 1]]))
    F = np.r_[Fo, Fi, np.concatenate(Fw)]
    Rg, Sg = np.meshgrid(rr, ss, indexing="ij")
    meta = np.c_[np.r_[Rg.ravel(), Rg.ravel()], np.r_[Sg.ravel(), Sg.ravel()], np.r_[np.ones(N0), -np.ones(N0)]]
    edge = np.zeros((nr, ns), bool); edge[:, 0] = edge[:, -1] = edge[0] = edge[-1] = True
    meta[np.r_[edge.ravel(), edge.ravel()], 2] = 0
    return V, F, meta


def polyline_mask(shape, pts, width=1):
    from PIL import Image, ImageDraw
    im = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(im).line([tuple(p) for p in pts], fill=255, width=width)
    return np.asarray(im) > 0


def slab_walled(mask, origin_rc, step, profile):
    """A light blade for the game model: the same outline, built every few px with straight walls round the
    outline (as the camp knife's script does: thinning the million-triangle blade can swallow it)."""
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


def box_mesh(x0, x1, z0, z1, r_top, r_bot, rc, re, n_corner=3, n_side=1, n_bevel=1, n_mid=1):
    """A block with rounded corners (radius rc, seen from above) and rounded top and bottom edges (radius re):
    rows r_top..r_bot. Rings of points round it, level by level, capped. With few points (n_corner=3, n_bevel=1)
    it is the game model's block (about 90 triangles); with many it is the sculpt."""
    pts = []
    for (cx, cz, a0, ex, ez) in ((x1 - rc, z1 - rc, 0, (x1 - rc, z0 + rc), (x1 - rc, z1 - rc)),
                                 (x0 + rc, z1 - rc, 90, (x1 - rc, z1 - rc), (x0 + rc, z1 - rc)),
                                 (x0 + rc, z0 + rc, 180, (x0 + rc, z1 - rc), (x0 + rc, z0 + rc)),
                                 (x1 - rc, z0 + rc, 270, (x0 + rc, z0 + rc), (x1 - rc, z0 + rc))):
        for t in np.linspace(0, 1, n_side + 1)[1:-1]:             # the straight side before this corner
            c0 = np.array(ex); c1 = np.array(ez); cc = c0 + (c1 - c0) * t
            d = np.radians(a0); pts.append((cc[0] + rc * np.cos(d), cc[1] + rc * np.sin(d)))
        for da in np.linspace(0, 90, n_corner):
            t = np.radians(a0 + da); pts.append((cx + rc * np.cos(t), cz + rc * np.sin(t)))
    pts = np.array(pts); n = len(pts); cen = np.array([(x0 + x1) / 2, (z0 + z1) / 2])
    nrm = []
    for i in range(n):                                          # outward direction of each point (for the bevel)
        d = pts[(i + 1) % n] - pts[i - 1]; o = np.array([d[1], -d[0]]); o /= max(np.linalg.norm(o), 1e-9)
        if o @ (pts[i] - cen) < 0:
            o = -o
        nrm.append(o)
    nrm = np.array(nrm)
    th = np.linspace(0, np.pi / 2, n_bevel + 1)
    lv = [(r_top + re * (1 - np.sin(t)), re * (1 - np.cos(t))) for t in th]
    lv += [(r_top + re + (r_bot - r_top - 2 * re) * t, 0.0) for t in np.linspace(0, 1, n_mid + 1)[1:-1]]
    lv += [(r_bot - re * (1 - np.sin(t)), re * (1 - np.cos(t))) for t in th[::-1]]
    rings = [np.c_[pts[:, 0] - nrm[:, 0] * sh, np.full(n, -row), pts[:, 1] - nrm[:, 1] * sh] for row, sh in lv]
    nl = len(rings)
    V = np.concatenate(rings + [[[cen[0], -r_top, cen[1]]], [[cen[0], -r_bot, cen[1]]]])
    F = []
    for l in range(nl - 1):
        for i in range(n):
            a_, b_ = l * n + i, l * n + (i + 1) % n
            F += [(a_, b_, a_ + n), (b_, b_ + n, a_ + n)]
    ct, cb = nl * n, nl * n + 1
    for i in range(n):
        F += [(ct, (i + 1) % n, i), (cb, (nl - 1) * n + i, (nl - 1) * n + (i + 1) % n)]
    F = np.array(F)
    c3 = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    mid = np.array([cen[0], -(r_top + r_bot) / 2, cen[1]])
    if (np.einsum("ij,ij->i", fn, c3 - mid) < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return V, F


def dense_walls(V, F, max_edge):
    import trimesh
    V2, F2 = trimesh.remesh.subdivide_to_size(V, F, max_edge=max_edge, max_iter=6)
    return np.asarray(V2, float), np.asarray(F2, np.int64)


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    P = kit.Pic("r10-the-shell-guard-main-gauche.png", angle=ANG, center=CEN, pad=PAD, thr=10, name=NAME)
    M, rows, cols, h, s, v = P.M, P.rows, P.cols, P.h, P.s, P.v
    print(f"  picture turned upright: top row {P.top}, bottom row {P.bottom}")
    shape = M.shape
    brass = M & (h > 22) & (h < 62) & (s > 0.28) & (v > 0.25)
    parts = []

    def turned(name, r0, r1, half, q, region, budget, relief, group="H", n_theta=320, step=0.5, game_rows=None,
               game_theta=18, inset=2.5, sag=True, close=(True, True), ends=(0.0, 0.0)):
        """A part turned round the centre line (built rows r0..r1), oval: half(row) across, q x that deep.
        Painted from where his picture shows it (the grip line's lean undone), a little inside the outline and
        along the rings' slight curve (his camera is a little toward the blade)."""
        def half_e(row):
            hw = half(row)
            ea, eb = ends
            if ea:
                hw = hw - ea * (1 - np.sqrt(np.clip(1 - (np.clip((r0 + ea) - row, 0, ea) / ea) ** 2, 0, 1)))
            if eb:
                hw = hw - eb * (1 - np.sqrt(np.clip(1 - (np.clip(row - (r1 - eb), 0, eb) / eb) ** 2, 0, 1)))
            return np.maximum(hw, 0.4)
        def radius(S, T):
            A = half_e(-S); B = q * A
            return 1.0 / np.sqrt((np.sin(T) / A) ** 2 + (np.cos(T) / B) ** 2)
        def make(rw, nt):
            V, F = L.revolve(-np.asarray(rw, float), radius, np.array([AX, 0, 0]), [0, 1, 0], [0, 0, 1], n_theta=nt,
                             close=close)
            return V, F
        rws = np.arange(r0, r1 + step * 0.5, step)
        V, F = make(rws, n_theta)
        gr = np.linspace(r0, r1, game_rows or int(np.clip(budget / (2 * game_theta), 3, 80)))
        p = L.Part(name, V, F, fill="rot", axis=(np.array([AX, -(r0 + r1) / 2, 0.0]), np.array([0, 1.0, 0])),
                   region=region, budget=budget, relief=relief, game=lambda: make(gr, game_theta))
        def sq(Q):
            row = -Q[:, 1]; A = np.maximum(half_e(row), 1.0)
            k = np.clip((A - inset) / A, 0.4, 1.0)
            x = AX + k * (Q[:, 0] - AX)
            if group == "H":
                c, r = m2p(x, row)
                if sag:
                    r = r + np.interp(row, [1650, 1955, 2030], [2.0, 5.0, 9.0]) * np.clip(Q[:, 2] / (q * A), 0, 1)
                return np.c_[c, -r, Q[:, 2]]
            return np.c_[x, Q[:, 1], Q[:, 2]]
        p.squeeze = sq
        p.half_e, p.q = half_e, q
        return p

    # ================= BLADE and RICASSO =================
    RIC = (1493.0, 1582.0, 1388.0, 1512.0)            # ricasso: left, right, top (the step), bottom (inside the collar)
    bl = M & (rows <= 1395) & (cols > 1470) & (cols < 1610)
    bl = kit.largest(bl)
    ric_m = (cols >= RIC[0]) & (cols <= RIC[1]) & (rows >= RIC[2] - 2) & (rows <= RIC[3])
    geo = kit.largest(nd.binary_opening(bl | ric_m, iterations=1))
    # spine (left) and edge (right) envelopes, fitted on the blade above the ricasso
    rr_ = np.arange(330, 1380)
    lefts = np.array([np.nonzero(geo[r])[0].min() for r in rr_]); rights = np.array([np.nonzero(geo[r])[0].max() for r in rr_])
    lenv = nd.minimum_filter1d(lefts, 61)                                 # the spine without its notches
    lf = np.polyfit(rr_, lenv, 1); rf = np.polyfit(rr_, rights, 1)
    ridge_frac = lambda row: np.interp(row, [350, 1370], [0.33, 0.25])
    ridge_x = lambda row: np.polyval(lf, row) + ridge_frac(row) * (np.polyval(rf, row) - np.polyval(lf, row))
    rrow = np.arange(TIP[1] + 6, RIC[2] + 1, 2.0)
    ridge_pts = np.c_[ridge_x(rrow), rrow]
    ridge_pts = np.r_[[[TIP[0], TIP[1]]], ridge_pts]
    ol = kit.outline(geo)
    blade_rows = rows < RIC[2] + 2
    spine_ol = ol & blade_rows & (cols < ridge_x(rows))
    edge_ol = ol & blade_rows & (cols > ridge_x(rows))
    rline = polyline_mask(shape, ridge_pts, 1)
    d_sp = nd.distance_transform_edt(~spine_ol).astype(np.float32)
    d_ed = nd.distance_transform_edt(~edge_ol).astype(np.float32)
    d_rg = nd.distance_transform_edt(~rline).astype(np.float32)
    nnotch = 0
    lr = np.array([np.nonzero(geo[r])[0].min() for r in range(1000, 1388)])
    deep = (lr - np.polyval(lf, np.arange(1000, 1388))) > 4
    nnotch = int(nd.label(deep)[1])
    print(f"  blade: spine line {lf.round(4)}, edge line {rf.round(4)}; {nnotch} notches found along the spine")

    def blade_h(x, row, sd):
        hr = 0.45 + 11.55 * np.clip((row - TIP[1]) / (RIC[2] - TIP[1]), 0, 1)       # half thickness at the ridge
        hs = 0.71 * hr; he = 0.3
        ds, de, dg = (L.bilinear(f_, x, row) for f_ in (d_sp, d_ed, d_rg))
        left = x < ridge_x(row)
        hl = hs + (hr - hs) * ds / np.maximum(ds + dg, 1e-3)
        hrt = he + (hr - he) * de / np.maximum(de + dg, 1e-3)
        Rr = 1.6
        rnd = hs * (1 - (1 - np.minimum(sd, Rr) / Rr) ** 2.5) ** (1 / 2.5)
        hb = np.where(left, np.minimum(hl, rnd + (hl - hs)), np.minimum(hrt, 0.3 + 0.45 * sd))
        # the ricasso: 8.4 mm thick, chamfered along both long edges, rounded at the outline
        dl, dr_ = x - RIC[0], RIC[1] - x
        hric = np.minimum.reduce([np.full_like(x, 15.0), 9.5 + 5.5 * np.clip(dl / 9.0, 0, 1) + 0 * dl,
                                  10.5 + 4.5 * np.clip(dr_ / 6.0, 0, 1)])
        hric = np.minimum(hric, 2.0 + 13.0 * (1 - (1 - np.minimum(sd, 3.0) / 3.0) ** 2))
        w = smoothstep((row - (RIC[2] - 4)) / 7.0)                            # the sloping step
        return hb * (1 - w) + hric * w

    def blade_prof(sd, x, y, e):
        return blade_h(x, -y, sd) * (sd > 0)
    blade_reg = M & (rows <= RIC[3] - 4) & (cols >= RIC[0] - 1) & (cols <= 1600) | (M & bl)
    bpart = kit.plate("blade", geo, blade_prof, 0.72 / LIN, blade_reg, 1800, [(P.det, 0.28)])
    bpart.V, bpart.F = dense_walls(bpart.V, bpart.F, 2.2)
    r_, c_ = np.nonzero(geo); br0, bc0 = r_.min() - 4, c_.min() - 4
    def blade_game():
        Vg, Fg = slab_walled(geo[br0:r_.max() + 5, bc0:c_.max() + 5], (br0, bc0), 4.0,
                             lambda sd, x, y, e: blade_h(x, -y, sd))
        return L.simplify(Vg, Fg, 1500)
    bpart.game = blade_game
    parts.append(bpart)

    # ================= COLLAR, BRASS BAND, QUILLON BLOCK =================
    for nm, (x0, x1, z0, z1, rt, rb, rc, re), budget in [
            ("collar", (1489, 1591, -19, 19, 1506, 1532, 5, 2.5), 160),
            ("brass_band", (1487, 1594, -21, 21, 1531, 1542, 6, 2.5), 140),
            ("quillon_block", (1490, 1590, -19, 19, 1541, 1577, 5, 3.0), 160)]:
        Vb, Fb = box_mesh(x0, x1, z0, z1, rt, rb, rc, re, n_corner=max(6, int(20 * LIN)), n_side=max(4, int(60 * LIN)),
                          n_bevel=max(3, int(12 * LIN)), n_mid=max(3, int((rb - rt) * 2.2 * LIN)))
        reg = M & (rows >= rt - 2) & (rows <= rb + 2) & (cols >= x0 - 2) & (cols <= x1 + 2)
        if nm == "quillon_block":
            reg &= ~((rows > 1567) & ((cols < 1500) | (cols > 1580)))
        parts.append(L.Part(nm, Vb, Fb, fill="nearest", region=reg, budget=budget, relief=[(P.det, 0.35)],
                            game=lambda a=(x0, x1, z0, z1, rt, rb, rc, re): box_mesh(*a)))

    # ================= QUILLONS: one eight-sided bar and two turned knobs =================
    QHALF = 404.0                                         # tip to the middle
    KNOB_D = np.array([0, 1.5, 3, 5, 9, 12, 15, 20, 25, 29, 33, 37, 40, 44, 48, 52.0])
    KNOB_R = np.array([0.5, 4.0, 5.5, 7.0, 8.5, 8.0, 11.0, 14.5, 17.5, 18.5, 17.0, 14.0, 14.5, 14.5, 12.5, 11.8])
    def bar_r(x):
        d = np.abs(x - AX)
        return np.interp(d, [40, 120, 356], [15.0, 14.0, 11.8])
    def oct_r(base, T):
        k = 2 * np.pi / 8
        return base * np.cos(k / 2) / np.cos(((T + k / 2) % k) - k / 2)
    def bar_mesh(nx, nt):
        xs = np.linspace(AX - QHALF + 48, AX + QHALF - 48, nx)
        V, F = L.revolve(xs - AX, lambda S, T: oct_r(bar_r(S + AX), T), np.array([AX, -Q_ROW, 0.0]), [1, 0, 0], [0, 0, 1],
                         n_theta=nt, close=(False, False))
        return V, F
    band = np.abs(rows - (Q_ROW - 0.3 + Q_SLOPE * (cols - AX))) <= 15
    lug_zone = (cols > 1440) & (cols < 1505) & (rows > 1500) & (rows < 1566)
    bar_reg = M & band & (((cols > 1185) & (cols < 1486)) | ((cols > 1594) & (cols < 1893))) & ~lug_zone
    Vq, Fq = bar_mesh(int(1100 * LIN), 80)
    qb = L.Part("quillon_bar", Vq, Fq, fill="rot", axis=(np.array([AX, -Q_ROW, 0.0]), np.array([1.0, 0, 0])),
                region=bar_reg, budget=560, relief=[(P.det, 0.45)], game=lambda: bar_mesh(34, 8))
    qb.squeeze = q_sq
    parts.append(qb)
    for side, nm in ((-1, "knob_left"), (1, "knob_right")):
        def knob_mesh(nd_, nt, side=side):
            d = np.linspace(0, 52, nd_)
            xs = side * (QHALF - d)
            rr = np.interp(d, KNOB_D, KNOB_R)
            rr = nd.uniform_filter1d(rr, max(1, nd_ // 60)) if nd_ > 60 else rr
            o = np.argsort(xs)
            xs_, r_s = xs[o], rr[o]
            V, F = L.revolve(xs_, lambda S, T: np.interp(S, xs_, r_s) + 0 * T, np.array([AX, -Q_ROW, 0.0]), [1, 0, 0],
                             [0, 0, 1], n_theta=nt)
            return V, F
        kreg = M & (np.abs(rows - (Q_ROW - 0.3 + Q_SLOPE * (cols - AX))) <= 24) & ((cols < 1190) if side < 0 else (cols > 1888))
        Vk, Fk = knob_mesh(int(260 * LIN) + 20, 160)
        kp = L.Part(nm, Vk, Fk, fill="rot", axis=(np.array([AX, -Q_ROW, 0.0]), np.array([1.0, 0, 0])), region=kreg,
                    budget=220, relief=[(P.det, 0.4)], game=lambda km=knob_mesh: km(13, 10))
        kp.squeeze = q_sq
        parts.append(kp)

    # ================= SIDE RING, its strap and the brass stud =================
    RC = np.array([1434.0, 1465.0]); RING_R = (49.0 + 66.0) / 2; RING_W, RING_D = 8.5, 7.0
    psi = np.radians(24.0)
    nrm = L.normalize(np.array([-0.84 * np.sin(psi), -0.54 * np.sin(psi), np.cos(psi)]))
    ring_c = np.array([RC[0], -RC[1], 2.0])
    e1 = L.normalize(np.cross(nrm, [0, 0, 1.0])); e2 = np.cross(nrm, e1)
    def ring_mesh(n, na):
        th = np.linspace(0, 2 * np.pi, n, endpoint=False)
        path = ring_c + RING_R * (np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2)
        def rf(t, q):
            sh = 5.0
            return (np.abs(np.cos(q) / RING_D) ** sh + np.abs(np.sin(q) / RING_W) ** sh) ** (-1 / sh)
        return L.tube(path, rf, n_around=na, closed=True, up=nrm)
    dd = np.hypot(cols - RC[0], rows - RC[1])
    ring_reg = M & (dd > 37) & (dd < 72) & (cols < 1492) & (rows < 1522) & ~((cols > 1445) & (rows > 1500))
    Vr, Fr = ring_mesh(int(900 * LIN) + 60, 48)
    parts.append(L.Part("side_ring", Vr, Fr, fill="nearest", region=ring_reg, budget=420, relief=[(P.det, 0.4)],
                        game=lambda: ring_mesh(40, 6)))
    # the strap: from the ring's lower right, over the stud, into the block
    # (the point of the ring that his picture shows lowest and to the right, where the strap leaves it)
    th_all = np.linspace(-np.pi, np.pi, 721)
    rp_all = ring_c + RING_R * (np.cos(th_all)[:, None] * e1 + np.sin(th_all)[:, None] * e2)
    want = np.array([0.57, -0.82])
    th_s = th_all[np.argmax((rp_all[:, :2] - ring_c[:2]) @ want)]
    p_ring = ring_c + (RING_R + 3.0) * (np.cos(th_s) * e1 + np.sin(th_s) * e2)
    STUD = np.array([1472.0, -1541.0, 21.0])
    sp = np.array([p_ring, (p_ring + STUD) / 2 + [0, 0, 3.0], STUD + [0, 0, -1.0], [1494.0, -1548.0, 17.0]])
    from scipy.interpolate import splprep, splev
    tck, _ = splprep(sp.T, s=0, k=2)
    spath = np.array(splev(np.linspace(0, 1, 160), tck)).T
    def strap(n, na):
        pth = spath[np.linspace(0, len(spath) - 1, n).round().astype(int)]
        return L.tube(pth, lambda t, q: (np.abs(np.cos(q) / 4.5) ** 4 + np.abs(np.sin(q) / 9.5) ** 4) ** -0.25,
                      n_around=na, up=[0, 0, 1.0])
    Vs, Fs = strap(int(160 * LIN) + 8, 32)
    strap_reg = M & (cols > 1446) & (cols < 1500) & (rows > 1500) & (rows < 1562) & (np.hypot(cols - 1472, rows - 1541) > 13)
    parts.append(L.Part("ring_strap", Vs, Fs, fill="nearest", region=strap_reg, budget=110, relief=[(P.det, 0.3)],
                        game=lambda: strap(10, 6)))
    Vd, Fd = L.ellipsoid(STUD + [0, 0, 1.0], [11.5, 11.5, 7.5], n=int(96 * max(LIN, 0.5)))
    stud_reg = M & (np.hypot(cols - 1472, rows - 1541) < 12.5)
    parts.append(L.Part("stud", Vd, Fd, fill="nearest", region=stud_reg, budget=110, relief=[],
                        game=lambda: L.ellipsoid(STUD + [0, 0, 1.0], [11.5, 11.5, 7.5], n=14)))

    # ================= GRIP, FERRULES, NECKS, POMMEL =================
    Q = 0.75                                               # grip and ferrules: depth / width
    gz = kit.poly(shape, [(1428, 1676)] + [(c - 5, r) for c, r in NEAR if 1676 <= r <= 1780] +
                  [(min(c - 4, 1572), r) for c, r in FAR if r >= 1780] + [(1524, 1966), (1428, 1966)])
    GRIP_P = (1700.0, 1945.0)                             # leather, picture rows
    GROW = np.array([1700, 1720, 1760, 1810, 1860, 1900, 1930, 1946.0])
    GHW = np.array([49.0, 51.5, 53.0, 52.5, 48.0, 41.5, 35.0, 33.0])
    PITCH, G0, GDEP = 37.0, 1704.0, 3.6
    def grip_env(row):
        return np.interp(row, rm(GROW), GHW)
    def groove(row, T):
        ph = ((row - rm(G0) - PITCH * T / (2 * np.pi)) % PITCH)
        dist = np.minimum(ph, PITCH - ph)
        return GDEP * np.clip(1 - (dist / 7.0) ** 2, 0, 1) ** 1.5
    leather = M & gz & (rows >= GRIP_P[0] - 1) & (rows <= GRIP_P[1] + 2)
    r0g, r1g = float(rm(GRIP_P[0])), float(rm(GRIP_P[1]))
    gp = turned("grip", r0g, r1g, grip_env, Q, leather, 1150, [(P.det, 0.85)], n_theta=int(320 * LIN) + 24,
                step=0.6 / LIN, game_rows=30, game_theta=16, inset=3.0, close=(False, False))
    # the spiral groove cut into the leather
    rws = np.arange(r0g, r1g + 0.3, 0.6 / LIN)
    def grip_radius(S, T):
        row = -S; A = grip_env(row); B = Q * A
        base = 1.0 / np.sqrt((np.sin(T) / A) ** 2 + (np.cos(T) / B) ** 2)
        ends = np.clip(np.minimum(row - r0g, r1g - row) / 4.0, 0, 1)
        return base - groove(row, T) * (0.25 + 0.75 * ends)
    gp.V, gp.F = L.revolve(-rws, grip_radius, np.array([AX, 0, 0]), [0, 1, 0], [0, 0, 1], n_theta=int(320 * LIN) + 24,
                           close=(False, False))
    parts.append(gp)
    # the twisted iron wire lying in the groove
    tt = np.linspace(2 * np.pi * (r0g + 2 - rm(G0)) / PITCH, 2 * np.pi * (r1g - 3 - rm(G0)) / PITCH, int(2600 * LIN) + 200)
    wrow = rm(G0) + PITCH * tt / (2 * np.pi)
    A_ = grip_env(wrow); B_ = Q * A_
    rad_w = 1.0 / np.sqrt((np.sin(tt) / A_) ** 2 + (np.cos(tt) / B_) ** 2) - GDEP + 2.0
    wpath = np.c_[AX + rad_w * np.sin(tt), -wrow, rad_w * np.cos(tt)]
    seg = np.linalg.norm(np.diff(wpath, axis=0), axis=1); Lw = float(seg.sum())
    WR = 2.7
    def wire_r(t, q):
        sp_ = 2 * np.pi * t * Lw / 7.0
        return WR * (1 + 0.16 * np.maximum(np.cos(sp_ + 2 * q), np.cos(sp_ + 2 * q + np.pi)))
    Vw, Fw = L.tube(wpath, wire_r, n_around=int(28 * LIN) + 6)
    wire = L.Part("wire", Vw, Fw, fill="nearest", region=leather, budget=520, relief=[(P.det, 0.35)],
                  game=lambda: L.tube(wpath[::max(1, len(wpath) // 84)], WR, n_around=5))
    wtree = cKDTree(wpath)
    def wire_cr(x, row, z):
        k = np.clip((grip_env(row) - 3.0) / grip_env(row), 0.4, 1)
        c, r = m2p(AX + k * (x - AX), row)
        r = r + np.interp(row, [1650, 1955], [2.0, 5.0]) * np.clip(z / (Q * grip_env(row)), 0, 1)
        return c, r
    # the wire is only a few pixels wide in his picture: snap the wire's middle line onto the bright twisted
    # strand he painted (the brightest line within 5 pixels up or down), so it is not painted from the dark gap
    vs = nd.gaussian_filter(P.v * leather, 1.2)
    c0, r0 = wire_cr(wpath[:, 0], -wpath[:, 1], wpath[:, 2])
    offs = np.arange(-5, 5.5, 0.5)
    sc = np.stack([nd.map_coordinates(vs, [r0 + o, c0], order=1) for o in offs])
    sc = sc - 0.004 * offs[:, None] ** 2
    dr = nd.gaussian_filter1d(offs[sc.argmax(0)].astype(float), 6.0)
    dr = np.where(wpath[:, 2] > 0, dr, 0.0)
    def wire_sq(Qp):
        j = wtree.query(Qp)[1]; Pc = wpath[j]
        x = Pc[:, 0] + 0.6 * (Qp[:, 0] - Pc[:, 0]); row = -(Pc[:, 1] + 0.6 * (Qp[:, 1] - Pc[:, 1]))
        c, r = wire_cr(x, row, Qp[:, 2])
        return np.c_[c, -(r + dr[j]), Qp[:, 2]]
    wire.squeeze = wire_sq
    parts.append(wire)
    print(f"  grip: {2 * GHW.max() * 0.02811:.2f} cm wide at most, {2 * Q * GHW.max() * 0.02811:.2f} cm deep; wire "
          f"{(r1g - r0g) / PITCH:.1f} turns, {Lw * 0.2811 / 10:.1f} cm long")
    fz = gz | ((cols > 1440) & (cols < 1540) & (rows > 1940) & (rows < 1970))
    fer_t = M & fz & (rows >= 1680) & (rows <= 1702)
    fer_b = M & fz & (rows >= 1942) & (rows <= 1964)
    parts.append(turned("ferrule_top", float(rm(1683)), float(rm(1701)), lambda r: np.full_like(np.asarray(r, float), 50.5), Q,
                        fer_t, 150, [(P.det, 0.3)], ends=(1.5, 1.5), step=0.4 / LIN, game_rows=5, game_theta=16))
    parts.append(turned("ferrule_bottom", float(rm(1943)), float(rm(1962)), lambda r: np.interp(r, rm([1943, 1962]), [34.0, 32.5]),
                        Q, fer_b, 150, [(P.det, 0.3)], ends=(1.5, 1.5), step=0.4 / LIN, game_rows=5, game_theta=16))
    # the neck under the quillon block: hidden behind the shell in his picture; plain steel like the lower neck
    nk_t = M & (rows >= 1968) & (rows <= 1984) & (cols > 1466) & (cols < 1518)
    parts.append(turned("neck_top", 1574.0, float(rm(1684)), lambda r: np.interp(r, [1574, 1600, 1660, rm(1684)], [26, 30, 40, 46.0]),
                        Q, nk_t, 160, [(P.det, 0.3)], step=1.0 / LIN, game_rows=6, game_theta=14, sag=False))
    parts[-1].squeeze = (lambda base: (lambda Qp: base(np.c_[Qp[:, 0], -np.interp(-Qp[:, 1], [1574, 1684], [1970, 1982]), Qp[:, 2]])))(parts[-1].squeeze)
    # lower neck and pommel: their outline read off the picture's left side, round (not oval)
    def left_half(r0, r1):
        rws_ = np.arange(int(r0), int(r1) + 1)
        a = np.array([axis_p(r) - np.nonzero(M[r, 1420:1540])[0].min() - 1420 if M[r, 1420:1540].any() else 0 for r in rws_], float)
        return rm(rws_), a
    nrw, na_ = left_half(1961, 1992)
    na_ = nd.uniform_filter1d(na_, 3)
    neck_reg = M & (rows >= 1960) & (rows <= 1994) & (cols > 1450) & (cols < 1523)
    parts.append(turned("neck_bottom", float(rm(1961)), float(rm(1992)), lambda r: np.interp(r, nrw, na_), 0.88, neck_reg,
                        180, [(P.det, 0.35)], step=0.4 / LIN, game_rows=9, game_theta=16, ends=(0, 1.0)))
    prw, pa = left_half(1990, 2051)
    pa = nd.uniform_filter1d(pa, 3)
    pa[-4:] = np.minimum(pa[-4:], [24, 20, 17, 15])
    band_ = (prw > rm(2025)) & (prw < rm(2032))
    pa = pa + 1.2 * band_
    pom_reg = M & (rows >= 1989) & (rows <= 2052) & (cols > 1430) & (cols < 1548) & ~((rows < 2004) & (cols > 1518))
    parts.append(turned("pommel", float(rm(1990)), float(rm(2051)), lambda r: np.interp(r, prw, pa), 1.0, pom_reg, 520,
                        [(P.det, 0.5)], n_theta=int(360 * LIN) + 24, step=0.35 / LIN, game_rows=14, game_theta=18, inset=3.0))
    BR = np.array([2049, 2053, 2056, 2060, 2064, 2067, 2069.0]); BW = np.array([13, 11.5, 14.5, 15.5, 15, 12, 6.0])
    btn_reg = M & (rows >= 2046) & (rows <= 2072) & (cols > 1460) & (cols < 1515)
    parts.append(turned("button", float(rm(2049)), float(rm(2069.5)), lambda r: np.interp(r, rm(BR), BW), 1.0, btn_reg, 140,
                        [(P.det, 0.3)], step=0.3 / LIN, game_rows=7, game_theta=12, ends=(0, 2.5)))

    # ================= THE SHELL =================
    rR, uR, rN, uN, rF, uF = _lines()
    shell_poly = ([(1381, 1563), (1702, 1592)] + [tuple(p) for p in RIGHT] + [(1515, 1994)] +
                  [tuple(p) for p in FAR[::-1]] + [tuple(p) for p in NEAR[::-1] if p[1] <= 1780])
    shell_reg = M & kit.poly(shape, shell_poly)
    inner_poly = ([tuple(p) for p in FAR] + [(1508, 1995), (1540, 1993)] +
                  [(c - 6, r) for c, r in RIGHT[::-1] if r >= 1890] + [(c - 5, r) for c, r in NEAR[::-1] if r >= 1780])
    inner_reg = shell_reg & nd.binary_erosion(kit.poly(shape, inner_poly), iterations=2)
    outer_poly = ([(1381, 1563), (1702, 1592)] + [tuple(p) for p in RIGHT if p[1] <= 1895] +
                  [(c + 5, r) for c, r in NEAR[::-1]])
    outer_reg = shell_reg & nd.binary_erosion(kit.poly(shape, outer_poly), iterations=1)
    nr_s, ns_s = int(520 * LIN) + 20, int(240 * LIN) + 12
    Vsh, Fsh, meta = shell_solid(nr_s, ns_s)
    shp = L.Part("shell", Vsh, Fsh, fill="map", region=shell_reg, budget=2100, relief=[(P.det, 0.55)],
                 game=lambda: shell_solid(30, 17)[:2])
    shp.mapfn = lambda Q_: Q_
    shp.squeeze = lambda Q_: (lambda c, r: np.c_[c, -r, Q_[:, 2]])(*m2p(Q_[:, 0], -Q_[:, 1]))
    shp.meta = meta
    parts.append(shp)
    # the rolled rim: along the near edge, the far edge and the quillons
    def rim_path(kind, n):
        if kind == "near":
            r = np.linspace(R_TOP, R_APEX, n); Pm, _, _ = shell_mid(r, np.zeros(n))
        elif kind == "far":
            r = np.linspace(R_TOP, R_APEX, n); Pm, _, _ = shell_mid(r, np.ones(n))
        else:
            r = np.full(n, R_TOP); Pm, _, _ = shell_mid(r, np.linspace(0, 1, n))
        return Pm, r
    rims = {}
    for kind, nsc, ng, budget in (("near", 1500, 36, 330), ("far", 1500, 32, 290), ("top", 900, 20, 190)):
        pth, prow = rim_path(kind, int(nsc * LIN) + 40)
        gpth = rim_path(kind, ng)[0]
        Vt, Ft = L.tube(pth, RIM_R, n_around=int(36 * LIN) + 8)
        nm = "rim_" + kind
        reg = shell_reg & ~nd.binary_erosion(inner_reg, iterations=3) if kind != "far" else nd.binary_dilation(shell_reg, iterations=2) & M
        rp = L.Part(nm, Vt, Ft, fill="nearest", region=reg, budget=budget, relief=[(P.det, 0.3)],
                    game=lambda g=gpth: L.tube(g, RIM_R, n_around=5))
        rp.squeeze = shp.squeeze
        rp.path_rows = prow; rp.path = pth
        rims[kind] = rp
        parts.append(rp)
    p_ = shell_params(np.array([1600, 1700, 1774, 1850, 1940.0]))
    print("  shell: near rim angle", np.degrees(p_["aN"]).round(0), "far rim angle", np.degrees(p_["aF"]).round(0))

    for p in parts:
        p.shape = shape
    # ================= paint fixes (after painting, before relief and colour) =================
    def fix_src(parts, zb):
        cam = L.Camera()
        def seen(Qp, Np):
            return L.visible(Qp, Np, cam, zb, 3.0)[0]
        for p in parts:
            if p.name == "shell":
                r, s_, side = p.meta[:, 0], p.meta[:, 1], p.meta[:, 2]
                hid = ~p.vis
                prm = shell_params(r)
                al = prm["aN"] + (prm["aF"] - prm["aN"]) * s_
                src_r, src_al = r.copy(), al.copy()
                outer = hid & (side > 0)
                # outer face facing away: copy the seen outer face at the same row, turned to the front
                ok_same = outer & (prm["aN"] > 0.45)
                a_m = np.where(al < 0, -al, al)
                src_al[ok_same] = np.clip(a_m[ok_same], 0.05, prm["aN"][ok_same] - 0.07)
                src_r[ok_same] = np.maximum(r[ok_same], 1588.0)
                rest = outer & ~ok_same
                src_r[rest] = 1830.0 - 0.25 * np.clip(r[rest] - 1880, 0, 120)
                pr2 = shell_params(src_r[rest])
                src_al[rest] = np.clip(np.abs(al[rest]) * 0.5, 0.05, pr2["aN"] - 0.07)
                # inner face: copy the stretch of inner face his picture shows (rows 1795..1975)
                inner = hid & (side < 0)
                rs_ = np.where(r >= 1795, r, 1795 + (r - R_TOP) / (1795 - R_TOP) * 95.0)
                rs_ = np.clip(rs_, 1795, 1972)
                pr3 = shell_params(rs_)
                hi = np.where(pr3["aN"] > 0.2, -pr3["aN"] - 0.12, pr3["aN"] - 0.25)
                frac = np.clip((al - prm["aN"]) / np.minimum(prm["aF"] - prm["aN"], -1e-3), 0, 1)
                a3 = hi + (pr3["aF"] + 0.1 - hi) * (0.08 + 0.84 * frac)
                src_r[inner] = rs_[inner]; src_al[inner] = a3[inner]
                tgt = outer | inner
                pr4 = shell_params(src_r[tgt])
                u = pr4["uc"] + pr4["a"] * np.cos(src_al[tgt])
                c, rr2 = m2p(AX + u, src_r[tgt])
                si =np.where(side[tgt] > 0)[0]; ii = np.where(side[tgt] < 0)[0]
                c2, r2 = c.copy(), rr2.copy()
                c2[si], r2[si] = L.clamp_region(c[si], rr2[si], L.region_index(outer_reg))
                c2[ii], r2[ii] = L.clamp_region(c[ii], rr2[ii], L.region_index(inner_reg))
                p.src[tgt] = np.c_[c2, r2]
                walls = hid & (side == 0)
                if walls.any():
                    good = ~walls
                    j = cKDTree(p.V[good]).query(p.V[walls])[1]
                    p.src[walls] = p.src[good][j]
                print(f"  shell: {p.vis.mean() * 100:.0f}% seen; outer copied {outer.sum()}, inner copied {inner.sum()}")
            elif p.name == "rim_far":
                # every hidden point of the rim copies the middle of a seen stretch of the rim: its own row where
                # the far rim is painted, rows 1800..1950 where it is hidden; kept on the painted plate
                pth, prw = p.path, p.path_rows
                jn = cKDTree(pth).query(p.V)[1]
                prow = prw[jn]
                tgt = np.where(prow < D_ROW + 18, 1800 + (prow - R_TOP) / (D_ROW + 18 - R_TOP) * 150.0, prow)
                o = np.argsort(prw)
                srcp = np.c_[[np.interp(tgt, prw[o], pth[o, k]) for k in range(3)]].T
                sel = ~p.vis
                c, r2, _ = cam.project(p.squeeze(srcp[sel]))
                c, r2 = L.clamp_region(c, r2, L.region_index(p.region))
                p.src[sel] = np.c_[c, r2]
            elif p.name in ("grip", "ferrule_top", "wire"):
                hid = ~p.vis
                if not hid.any():
                    continue
                rel = p.V[hid] - [AX, 0, 0]
                th = np.arctan2(rel[:, 0], rel[:, 2])
                rad = np.hypot(rel[:, 0], rel[:, 2])
                row = -p.V[hid][:, 1]
                A_ = p.half_e(row) if hasattr(p, "half_e") else grip_env(row)
                B_ = (p.q if hasattr(p, "q") else Q) * A_
                r_e = lambda t: 1.0 / np.sqrt((np.sin(t) / A_) ** 2 + (np.cos(t) / B_) ** 2)
                done = np.zeros(hid.sum(), bool); out = p.src[hid].copy()
                for cand in (np.sign(th) * (np.pi - np.abs(th)), -th, -np.sign(th) * (np.pi - np.abs(th)), -0.6 * th, 0.0 * th - 0.9):
                    rc_ = rad * r_e(cand) / r_e(th)
                    Qc = np.c_[AX + rc_ * np.sin(cand), p.V[hid][:, 1], rc_ * np.cos(cand)]
                    Nc = np.c_[np.sin(cand), np.zeros_like(cand), np.cos(cand)]
                    ok = seen(Qc, Nc) & ~done
                    if ok.any():
                        c, r2, _ = cam.project(p.squeeze(Qc[ok]))
                        out[ok] = np.c_[c, r2]; done |= ok
                ri = L.region_index(p.region)
                c, r2 = L.clamp_region(out[:, 0], out[:, 1], ri)
                p.src[hid] = np.c_[c, r2]
                print(f"  {p.name}: {hid.sum()} hidden points, {done.sum()} turned round to a seen point")

    # ================= save =================
    BLADE_BASE = np.array([(RIC[0] + RIC[1]) / 2, -1506.0, 0.0])
    tip_b = np.array([TIP[0], -TIP[1], 0.0])
    scale = LENGTH_M / (BUTT_ROW - TIP[1])
    origin = np.array([AX, -GRIP_ROW, 0.0])
    w = lambda p_: [round(float(x), 4) for x in kit.to_world(p_, origin, scale)]
    cm = lambda px: round(px * scale * 100, 1)
    hwb = (RIC[1] - RIC[0]) / 2
    extra = dict(pic_view=dict(roll=round(ANG, 3)),
                 blade_base=w(BLADE_BASE), tip=w(tip_b),
                 blade_length_m=round(float(np.linalg.norm(tip_b - BLADE_BASE) * scale), 4),
                 blade_half_width_base_m=round(float(hwb * scale), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=round(float((r1g - r0g) * scale), 4),
                 grip_width_m=round(float(2 * GHW.max() * scale), 4), grip_depth_m=round(float(2 * Q * GHW.max() * scale), 4),
                 catalog_id="R10", owner="anyone", kind="parrying dagger", group_label="Knives",
                 origin=("The grip point: on the centre line halfway along the leather grip, the middle of the hand. The "
                         "point is up (+Y); the cutting edge faces +X; the flat faces +Z and -Z, his painted side +Z."),
                 size_note=(f"50 cm from the point to the end of the pommel button (proposal). Blade "
                            f"{cm(np.linalg.norm(tip_b - BLADE_BASE))} cm with its ricasso, {cm(2 * hwb)} cm wide there; "
                            f"quillons {cm(2 * QHALF)} cm; shell {cm(2 * 160)} cm wide; side ring {cm(132)} cm; grip "
                            f"{cm(r1g - r0g)} cm long, {cm(2 * GHW.max())} x {cm(2 * Q * GHW.max())} cm (oval; width as "
                            f"painted)."))
    weights = {"blade": 1.0, "shell": 1.25, "rim_near": 1.6, "rim_far": 1.4, "rim_top": 1.6, "grip": 2.0, "wire": 2.4,
               "pommel": 2.2, "button": 2.4, "ferrule_top": 2.2, "ferrule_bottom": 2.2, "neck_top": 0.8, "neck_bottom": 2.0,
               "quillon_bar": 1.0, "knob_left": 2.6, "knob_right": 2.6, "side_ring": 2.0, "ring_strap": 2.0, "stud": 2.4,
               "collar": 1.8, "brass_band": 2.0, "quillon_block": 1.8}
    finish(parts, P.pic, scale, origin, groups={"blade": ["blade"], "hilt": None}, weights=weights, extra=extra, t0=t0,
           pre_relief=fix_src)


def finish(parts, pic, scale, origin, groups, weights, extra, t0, pre_relief=None):
    """kit.finish_nodes with the batch's three changes: pre_relief may move where points are painted from (it gets
    the picture's depth map, to test what is seen); colours are taken before the relief is raised and the bake looks
    the sculpt up at its un-raised place; the texture is shared out by weight (busy parts get more)."""
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    shape = parts[0].shape
    zb = L.paint(parts, L.Camera(), shape, tol=3.0, log=lambda *a: None)
    if pre_relief:
        pre_relief(parts, zb)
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
    Mx = np.eye(3) * scale
    g2 = L.transform_game(g, Mx, -(Mx @ np.asarray(origin, float)))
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


if __name__ == "__main__":
    main()
