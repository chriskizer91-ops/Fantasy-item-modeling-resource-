"""D2 The Bell-Ringer's War Hammer: built from a written description only (no picture).

The source is the section "D2. The Bell-Ringer's War Hammer" of collections/fantasy-weapons/descriptions.md
(the first wording; the notes in brackets below say where it could not be built as written, and version 2 of the
description was then corrected to match this model).
Every shape below comes from its numbers; every colour from its colour codes. Nothing is painted from a picture.

How the words were turned into shapes (all sizes in millimetres; the model is built in mm and saved in metres;
y = 0 is the middle of the leather grip, +Y up, the bell toward +X, the beak toward -X, the langets on +Z and -Z):
  iron block   a box 36 (along the hammer, X) x 44 (tall) x 34 (across, Z), all edges cut off in a 3 mm bevel,
               made as one solid shape and covered in shallow hammer dimples. It sits from y = 452 to 496, its
               middle at y = 474. A domed rivet head 9 mm across in the middle of each of its two flat sides (+Z, -Z).
  bronze bell  a turned shape round the X axis, starting at the block's +X face (x = 18), 75 mm long: 34 mm across
               where it leaves the block, a round shoulder of 44 mm at 15 mm out, a gentle waist of 42 mm at 45 mm,
               then a smooth flare to a rounded lip 56 mm across at 75 mm. The lip is a rounded rim 6 mm thick
               (a half round of radius 3 mm). The mouth is closed by a striking face set 4 mm inside the lip,
               domed 2 mm, carrying a raised four-pointed star: four ridges 2 mm tall, 5 mm wide where they meet
               the lip wall, widening to the middle where they meet (so the four read as a star, not a cross).
               Two raised bead lines (1.5 mm tall, 2 mm wide) at 22 and 38 mm out; between them twelve running-wave
               scrolls cut 0.6 mm deep (a groove drawn as a curling wave crest, repeated twelve times round).
  beak         a four-sided spike set like a diamond, 20 mm corner to corner where it leaves the block, tapering
               evenly to a sharp point 90 mm away (measured along its curve), curving down so its point is 22 mm
               below the middle of its base.
  top spike    a straight square spike 16 mm across its flats at the base, 50 mm tall above the block, flats facing
               front, back, left and right. Its collar is SQUARE, 20 mm across its flats and 3 mm tall: a round
               collar 20 mm across cannot go round a 16 mm square spike (its corners are 22.6 mm apart).
  haft         pale ash, oval 29 (X) x 25 (Z), 540 mm showing below the block (y = -88 to 452). It swells by 2 mm all
               round just above the grip (full swell from the upper ring to y = 100, fading out by y = 160).
  langets      two iron straps 140 mm long, 14 mm wide, 2.5 mm thick, lying on the haft's front and back faces from
               the block down, the lower end cut to a 20 mm point; three domed rivet heads 7 mm across down the
               middle of each, at 30, 60 and 90 mm below the block (evenly spaced along the straight part).
  grip         from y = -88 to 88: an iron ring (8 mm tall, 3 mm proud of the wood), 160 mm of oxblood leather, an iron
               ring. The leather is a spiral of 11 turns, each turn's lower edge lying on the turn below so every
               turn shows a small rounded step facing down. (11 turns in 160 mm is 14.5 mm a turn: a 14 mm strap
               cannot overlap at that spacing, so the step is modelled as if the strap were a little wider.)
  pommel       an iron cap 22 mm tall under the lower ring, flaring from the haft's oval to 33 mm round at its flat end,
               edges softened; an iron ring 24 mm across outside, of 4 mm round bar, standing on the cap's middle with
               its opening facing front and back (truly open: the thong passes through it). A short forged foot joins
               ring and cap.
  charm        a round three-strand braid of oxblood leather, 4 mm thick, looped over the ring's lower bar, closed by a
               small knot just under the ring, hanging 70 mm below the ring, its end passed through the small bell's
               loop and bound back on itself. The small bell is bronze, 20 mm tall and 18 mm across its mouth, the head
               bell's shape scaled down and plain but for one bead line round its waist, with a loop on top (its
               opening 4.4 mm, so a 4 mm thong fits). Its mouth is open and dark inside, with a small clapper.
How the colours were made (no picture): each sculpt point gets its colour from rules, on every side alike:
  bronze #a9773a with gentle mottling; bright worn #d9a860 on the lip, bead lines, star ridges and shoulder; thin,
  patchy verdigris #4f8f7a only in the wave grooves, round the feet of the bead lines and in the lip's inner corner.
  iron #3b3d42 with hammer dimples (their floors a little darker) and faint scratches; worn #7a7d84 on the block's
  bevels, the corners of the beak and spike, the rivet heads and the pommel ring. ash #c9b089 with fine straight
  grain lines #a58c63, darker and handled near the grip. leather #6a1f1c, darker #3f1210 in the steps and at the
  strap's edges, paler #8a3a33 on the high parts. Creases where parts meet are softly darkened.
The sculpt keeps its fine relief as surface direction; its colour is looked up on the un-raised surface, so raised
beads and cut grooves keep their own colour in the bake. Nothing glows.
Nodes: "blade" = the whole head (block, its rivets, bell, beak, top spike, collar); "hilt" = haft, langets and their
rivets, leather, rings, cap, foot and pommel ring; "charm" = thong, knot, binding, small bell, its loop and clapper,
with its origin on the ring's lower bar where the thong passes through.
Run: PYTHONDONTWRITEBYTECODE=1 python3 itemD2_bell_ringers_war_hammer.py      (D2_RES=0.5 for a quick draft)
"""
import os, sys, time, json
import numpy as np
from scipy import ndimage as nd
from scipy.spatial import cKDTree
import scipy.sparse as sp
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L

NAME, TITLE = "d2-the-bell-ringers-war-hammer", "The Bell-Ringer's War Hammer"
SCR = "/home/claude/work/fw03/d2-the-bell-ringers-war-hammer/"
RES = float(os.environ.get("D2_RES", "1"))       # sculpt density (1 = the full sculpt)
SCALE = 0.001                                    # built in mm, saved in metres

# ---------------------------------------------------------------- the numbers of the description (mm)
HAFT_RX, HAFT_RZ = 14.5, 12.5          # oval 29 x 25
BLK = dict(hx=18.0, hy=22.0, hz=17.0, bev=3.0, yc=474.0)   # block 36 x 44 x 34, bottom y = 452
BLK_BOT, BLK_TOP = 452.0, 496.0
WOOD_END = -88.0                       # 540 mm of wood showing below the block
RING_UP, RING_LO = (80.0, 88.0), (-88.0, -80.0)
LEATHER = (-80.0, 80.0); TURNS = 11
CAP = (-110.0, -88.0)
PR_C, PR_R, PR_B = np.array([0.0, -122.0, 0.0]), 10.0, 2.0   # pommel ring: 24 mm outside, 4 mm bar
SPIKE_TOP = BLK_TOP + 50.0
BEAK_LEN, BEAK_DROP, BEAK_HALF = 90.0, 22.0, 10.0
BELL_X0, BELL_LEN = 18.0, 75.0
BEADS = (22.0, 38.0)
WAVE_BAND = (23.5, 36.5)
LANGET_TOP, LANGET_LEN, LANGET_HW, LANGET_T, LANGET_POINT = BLK_BOT, 140.0, 7.0, 2.5, 20.0
LANGET_RIVETS = (30.0, 60.0, 90.0)
PIVOT = np.array([0.0, PR_C[1] - PR_R, 0.0])     # the ring's lower bar, where the thong passes through


def hexc(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


BRONZE, BRONZE_HI, VERD = hexc("#a9773a"), hexc("#d9a860"), hexc("#4f8f7a")
IRON, IRON_HI = hexc("#3b3d42"), hexc("#7a7d84")
ASH, ASH_GRAIN = hexc("#c9b089"), hexc("#a58c63")
LEATH, LEATH_DK, LEATH_HI = hexc("#6a1f1c"), hexc("#3f1210"), hexc("#8a3a33")


def mix(a, b, t):
    t = np.clip(np.asarray(t, float), 0, 1)
    if t.ndim == 1:
        t = t[:, None]
    return a * (1 - t) + b * t


def smoothstep(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- noise (no pictures: all surface variation is made here)
def vnoise(P, scale, seed=0):
    """3D value noise, about -1..1, features about `scale` mm (scale may be a 3-vector: stretched noise)."""
    Q = np.asarray(P, float) / np.asarray(scale, float) + seed * 13.17
    i = np.floor(Q).astype(np.int64); f = Q - i
    u = f * f * (3 - 2 * f)
    def h(dx, dy, dz):
        n = (i[:, 0] + dx) * 73856093 ^ (i[:, 1] + dy) * 19349663 ^ (i[:, 2] + dz) * 83492791 ^ (seed * 2654435761 % 4294967296)
        n = (n ^ (n >> 13)) * 1274126177
        n = n ^ (n >> 16)
        return (n & 0xFFFF).astype(float) / 32767.5 - 1
    out = 0
    for dx in (0, 1):
        wx = u[:, 0] if dx else 1 - u[:, 0]
        for dy in (0, 1):
            wy = u[:, 1] if dy else 1 - u[:, 1]
            for dz in (0, 1):
                wz = u[:, 2] if dz else 1 - u[:, 2]
                out = out + wx * wy * wz * h(dx, dy, dz)
    return out


def fbm(P, scale, octaves=4, seed=0):
    s, a, tot, out = np.asarray(scale, float), 1.0, 0.0, 0.0
    for k in range(octaves):
        out = out + a * vnoise(P, s, seed + 7 * k); tot += a
        s = s / 2.0; a *= 0.5
    return out / tot


# ---------------------------------------------------------------- mesh helpers
def orient_out(V, F):
    c = V.mean(0)
    vol = np.einsum("ij,ij->i", V[F[:, 0]] - c, np.cross(V[F[:, 1]] - c, V[F[:, 2]] - c)).sum()
    return F[:, [0, 2, 1]] if vol < 0 else F


def compact(V, F, *attrs):
    F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    used = np.unique(F); rm = -np.ones(len(V), np.int64); rm[used] = np.arange(len(used))
    return (V[used], rm[F]) + tuple(a[used] for a in attrs)


def lathe(a, ru, rv, nt, O, A, U, phase=0.0):
    """Turn a profile round an axis: a = position along A, ru/rv = radius toward U and toward A x U (an oval when
    they differ). Rows with zero radius close the ends. Returns V, F, row index and angle of every vertex
    (angle 0 = toward U)."""
    a, ru, rv = (np.asarray(x, float) for x in (a, ru, rv))
    A = L.normalize(np.asarray(A, float)); U = np.asarray(U, float); U = L.normalize(U - A * (U @ A)); W = np.cross(A, U)
    th = phase + np.linspace(0, 2 * np.pi, nt, endpoint=False)
    P = (np.asarray(O, float)[None, None] + a[:, None, None] * A + ru[:, None, None] * np.cos(th)[None, :, None] * U
         + rv[:, None, None] * np.sin(th)[None, :, None] * W)
    ns = len(a)
    V = P.reshape(-1, 3); row = np.repeat(np.arange(ns), nt); tt = np.tile(th, ns)
    ids = np.arange(ns * nt).reshape(ns, nt)
    for k in np.nonzero((ru <= 1e-9) & (rv <= 1e-9))[0]:
        ids[k] = ids[k, 0]
    p, q, r_, s_ = ids[:-1], np.roll(ids[:-1], -1, 1), ids[1:], np.roll(ids[1:], -1, 1)
    F = np.r_[np.c_[p.ravel(), r_.ravel(), q.ravel()], np.c_[q.ravel(), r_.ravel(), s_.ravel()]]
    V, F, row, tt = compact(V, F, row, tt)
    return V, orient_out(V, F), row, tt


def sweep(C, Nn, Bn, sec, close=(True, True)):
    """Rings of section points along a centre line: C (n,3) centres, Nn/Bn (n,3) section axes, sec (n,K,2) points
    (local a along Nn, b along Bn). Ends are closed with a centre point. Returns V, F."""
    n, K = sec.shape[:2]
    V = (C[:, None] + sec[..., 0:1] * Nn[:, None] + sec[..., 1:2] * Bn[:, None]).reshape(-1, 3)
    ids = np.arange(n * K).reshape(n, K)
    p, q, r_, s_ = ids[:-1], np.roll(ids[:-1], -1, 1), ids[1:], np.roll(ids[1:], -1, 1)
    F = [np.c_[p.ravel(), r_.ravel(), q.ravel()], np.c_[q.ravel(), r_.ravel(), s_.ravel()]]
    extra = []
    if close[0]:
        c0 = n * K; extra.append(C[0]); F.append(np.c_[np.full(K, c0), ids[0], np.roll(ids[0], -1)])
    if close[1]:
        c1 = n * K + len(extra); extra.append(C[-1]); F.append(np.c_[np.full(K, c1), np.roll(ids[-1], -1), ids[-1]])
    V = np.r_[V, np.array(extra)] if extra else V
    F = np.concatenate(F)
    V, F = compact(V, F)
    return V, orient_out(V, F)


def rounded_square(w, rho, ke, ka, rot=0.0):
    """Points round a square of half-width w with corners rounded to radius rho: ke points per straight side and
    ka per corner arc, starting at the middle of the +a side. Returns (K,2) points and, per point, its distance
    along the outline to the nearest corner middle (for worn corners)."""
    w = float(w); rho = float(min(rho, w)); e = w - rho
    pts, cd = [], []
    seg = 2 * e; arc = np.pi * rho / 2
    for side in range(4):
        ang = side * np.pi / 2
        Rm = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]])
        # straight part (from the side's middle backwards half, then forwards half, so the start is the middle)
        t = (np.arange(ke) + 0.5) / ke
        sp_ = np.c_[np.full(ke, w), -e + 2 * e * t]
        d_s = np.minimum(e + sp_[:, 1], e - sp_[:, 1]) + arc / 2
        pts.append(sp_ @ Rm.T); cd.append(d_s)
        tt = (np.arange(ka) + 0.5) / ka * np.pi / 2
        ap = np.c_[e + rho * np.cos(tt), e + rho * np.sin(tt)]
        pts.append(ap @ Rm.T); cd.append(np.abs(tt - np.pi / 4) * rho)
    P = np.concatenate(pts); D = np.concatenate(cd)
    # start at the middle of the first side
    k0 = ke // 2
    P = np.roll(P, -k0, 0); D = np.roll(D, -k0)
    if rot:
        Rr = np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]]); P = P @ Rr.T
    return P, D


def tube_frames(P, up=(0, 0, 1.0)):
    T = L.normalize(np.gradient(P, axis=0))
    up = np.asarray(up, float); Nn = np.zeros_like(P)
    n0 = up - T[0] * (up @ T[0])
    if np.linalg.norm(n0) < 1e-6:
        n0 = np.array([1.0, 0, 0]) - T[0] * T[0, 0]
    Nn[0] = L.normalize(n0)
    for i in range(1, len(P)):
        v = Nn[i - 1] - T[i] * (Nn[i - 1] @ T[i]); Nn[i] = L.normalize(v)
    return T, Nn, np.cross(T, Nn)


def resample(P, step, smooth=0):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    n = max(4, int(d[-1] / step) + 1); s = np.linspace(0, d[-1], n)
    Q = np.c_[[np.interp(s, d, P[:, k]) for k in range(3)]].T
    if smooth:
        Qs = nd.gaussian_filter1d(Q, smooth, axis=0, mode="nearest"); Qs[0], Qs[-1] = Q[0], Q[-1]; Q = Qs
    return Q, d[-1]


def fix_winding(V, F):
    """Make every face of a small closed mesh wind the same way as its neighbours, then face outward."""
    from collections import deque
    _, w = np.unique(np.round(V, 5), axis=0, return_inverse=True); w = w.ravel()
    Fw = w[F]; F = F.copy()
    edges = {}
    for fi, (a, b, c) in enumerate(Fw):
        for u, v in ((a, b), (b, c), (c, a)):
            edges.setdefault((min(u, v), max(u, v)), []).append(fi)
    done = np.zeros(len(F), bool)
    for start in range(len(F)):
        if done[start]:
            continue
        done[start] = True; dq = deque([start])
        while dq:
            fi = dq.popleft(); a, b, c = Fw[fi]
            for u, v in ((a, b), (b, c), (c, a)):
                for fj in edges[(min(u, v), max(u, v))]:
                    if done[fj]:
                        continue
                    x, y, z = Fw[fj]
                    same = (u, v) in ((x, y), (y, z), (z, x))      # same direction: neighbour is flipped
                    if same:
                        F[fj] = F[fj][[0, 2, 1]]; Fw[fj] = Fw[fj][[0, 2, 1]]
                    done[fj] = True; dq.append(fj)
    return orient_out(V, F)


def split_sharp(V, F, deg=40.0):
    """Give each face corner its own vertex where the surface turns sharper than `deg` (hard edges in the game
    model, so flat faces shade flat)."""
    fn = L.normalize(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]))
    nf = len(F)
    E = np.r_[np.c_[F[:, 0], F[:, 1]], np.c_[F[:, 1], F[:, 2]], np.c_[F[:, 2], F[:, 0]]]
    fid = np.tile(np.arange(nf), 3); kk = np.repeat(np.arange(3), nf)
    key = np.sort(E, 1)
    order = np.lexsort((key[:, 1], key[:, 0])); ks = key[order]
    same = np.all(ks[1:] == ks[:-1], 1)
    i1, i2 = order[:-1][same], order[1:][same]
    f1, f2 = fid[i1], fid[i2]
    smooth = np.einsum("ij,ij->i", fn[f1], fn[f2]) > np.cos(np.radians(deg))
    rows, cols = [], []
    for v_of in (0, 1):
        va = E[i1[smooth], v_of]
        # corner index of vertex va in face f1 and in face f2
        c1 = f1[smooth] * 3 + np.argmax(F[f1[smooth]] == va[:, None], 1)
        c2 = f2[smooth] * 3 + np.argmax(F[f2[smooth]] == va[:, None], 1)
        rows.append(c1); cols.append(c2)
    rows = np.concatenate(rows); cols = np.concatenate(cols)
    G = sp.coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(3 * nf, 3 * nf))
    ncomp, lab = sp.csgraph.connected_components(G, directed=False)
    Vn = np.zeros((ncomp, 3)); Vn[lab] = V[F.ravel()]
    return Vn, lab.reshape(nf, 3)


def dimples(V, F, rmin, rmax, dmin, dmax, density=1.25, seed=0):
    """Hammer marks: shallow round dents scattered over a surface. Returns the (negative) depth at every point."""
    rng = np.random.default_rng(seed)
    area = 0.5 * np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1).sum()
    rm = 0.5 * (rmin + rmax)
    n = max(4, int(density * area / (np.pi * rm * rm)))
    S = V[rng.choice(len(V), n, replace=len(V) < n)]
    R = rng.uniform(rmin, rmax, n); D = rng.uniform(dmin, dmax, n)
    k = min(8, n)
    d, j = cKDTree(S).query(V, k=k)
    x = np.clip(d / R[j], 0, 1)
    bowl = -D[j] * (1 - x * x) ** 2
    return bowl.min(1)


class SPart(L.Part):
    """A sculpt part built from the description: V0 (the smooth surface, where colour is looked up in the bake),
    V (V0 with its fine relief), N (normals of V), C (colours, 0..255)."""
    def __init__(self, name, V0, F, disp=None, game=None, weight=1.0, mat=""):
        super().__init__(name, V0, F, fill="nearest", budget=0, game=game)
        self.V0 = np.asarray(V0, float)
        self.N0 = L.vertex_normals(self.V0, self.F)
        if disp is not None:
            self.V = self.V0 + self.N0 * np.asarray(disp, float)[:, None]
        self.disp = np.zeros(len(self.V0)) if disp is None else np.asarray(disp, float)
        self.N = L.vertex_normals(self.V, self.F)
        self.weight = weight; self.mat = mat
        self.C = np.zeros((len(self.V0), 3))
        self.ao = np.ones(len(self.V0))


def set_disp(p, disp):
    p.disp = np.asarray(disp, float)
    p.V = p.V0 + p.N0 * p.disp[:, None]
    p.N = L.vertex_normals(p.V, p.F)


# ---------------------------------------------------------------- iron colouring (shared by every iron part)
def iron_colour(p, wear, seed, scratch_axis=None):
    P = p.V0
    mott = 0.075 * fbm(P, 5.0, 3, seed) + 0.045 * fbm(P, 0.9, 2, seed + 3)
    c = IRON * (1 + mott)[:, None]
    # a faint cool/warm drift so the iron is not one flat grey (forge scale)
    c = c + np.outer(fbm(P, 9.0, 2, seed + 5), [-2.0, 0.0, 3.0])
    dn = np.clip(p.disp / 0.24, -1.2, 0)                       # hammer dimples: floors a little darker,
    c = c * (1 + 0.16 * dn)[:, None]                            # the flat between them a little brighter
    c = c * (1 + 0.05 * (p.disp > -0.015))[:, None]
    # faint scratches: thin stretched lines, lighter
    if scratch_axis is not None:
        sc = np.ones(3) * 0.5; sc[scratch_axis] = 9.0
        s = vnoise(P, sc, seed + 11)
        c = mix(c, IRON_HI * 0.9, 0.35 * np.exp(-(s / 0.03) ** 2) * smoothstep(0.1, 0.5, fbm(P, 6.0, 2, seed + 13)))
    patch = 0.55 + 0.45 * smoothstep(-0.4, 0.4, fbm(P, 2.5, 3, seed + 17))
    w = np.clip(wear, 0, 1) * patch
    hi = IRON_HI * (1 + 0.08 * fbm(P, 0.6, 2, seed + 19))[:, None]
    p.C = mix(c, hi, 0.9 * w)


# ---------------------------------------------------------------- the bronze bell (head) profile
def bell_profile_fn():
    """Dense outline of the head bell in (s = mm out from the block face, r = radius), from inside the block to
    the middle of the striking face, with a zone label per point."""
    P, Z = [], []
    def add(s, r, z):
        P.append(np.c_[s, r]); Z.append(np.full(len(s), z))
    add(np.array([-3.0]), np.array([0.0]), 0)                      # closed inside the block
    s = np.linspace(-3, 0, 31); add(s, np.full_like(s, 17.0), 1)    # neck (hidden in the block)
    t = np.linspace(0, 1, 301)[1:]; add(15 * t, 17 + 5 * (1 - (1 - t) ** 2.5), 1)           # round shoulder
    u = np.linspace(0, 1, 601)[1:]; add(15 + 30 * u, 22 - 0.5 * (1 - np.cos(np.pi * u)), 1)  # gentle waist
    # flare: r = 21 + A u^p, meeting the lip's half round (centre s=72, r=25, radius 3) tangentially
    p_ = 2.2
    def gap(ph):
        sj, rj = 72 + 3 * np.sin(ph), 25 + 3 * np.cos(ph)
        return (rj - 21) * p_ / (sj - 45) + np.tan(ph)
    lo, hi = -1.2, -0.05
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if gap(lo) * gap(mid) <= 0:
            hi = mid
        else:
            lo = mid
    phj = 0.5 * (lo + hi); sj, rj = 72 + 3 * np.sin(phj), 25 + 3 * np.cos(phj)
    u = np.linspace(0, 1, 601)[1:]; add(45 + (sj - 45) * u, 21 + (rj - 21) * u ** p_, 1)
    ph = np.linspace(phj, np.pi, 400)[1:]; add(72 + 3 * np.sin(ph), 25 + 3 * np.cos(ph), 2)   # the rounded lip
    s = np.linspace(72, 71.6, 9)[1:]; add(s, np.full_like(s, 22.0), 3)                         # inner wall
    ps = np.linspace(0, np.pi / 2, 30)[1:]; add(71.6 - 0.6 * np.sin(ps), 21.4 + 0.6 * np.cos(ps), 3)   # corner
    r = np.linspace(21.4, 0, 500)[1:]; add(71 + 2 * (1 - (r / 21.4) ** 2), r, 4)                # domed face
    return np.concatenate(P), np.concatenate(Z), (sj, rj, phj)


def bell_rows(spacing_fn):
    P, Z, _ = bell_profile_fn()
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    sp_ = spacing_fn(P[:, 0], P[:, 1], Z)
    cost = np.r_[0, np.cumsum(np.diff(d) / (0.5 * (sp_[1:] + sp_[:-1])))]
    n = int(cost[-1]) + 2
    c = np.linspace(0, cost[-1], n)
    dd = np.interp(c, cost, d)
    s = np.interp(dd, d, P[:, 0]); r = np.interp(dd, d, P[:, 1])
    z = Z[np.clip(np.searchsorted(d, dd), 0, len(Z) - 1)]
    s[0], r[0], r[-1] = -3.0, 0.0, 0.0
    return s, r, z


def wave_map():
    """The engraved running waves as a picture drawn here: one period is a curling crest (a spiral) with a line
    running on to the next crest; twelve periods go round the bell. Returns (depth 0..1 map, px per mm)."""
    Wp, Hp = 160, 186                     # one period; the band is 13 mm tall (186 px), a period about 11.3 mm
    def bez(P0, P1, P2, P3, n=80):
        t = np.linspace(0, 1, n)[:, None]
        return (1 - t) ** 3 * P0 + 3 * (1 - t) ** 2 * t * P1 + 3 * (1 - t) * t ** 2 * P2 + t ** 3 * P3
    c = np.array([100.0, 98.0]); R0, R1, a0, turn = 58.0, 11.0, np.radians(120), np.radians(450)
    a = np.linspace(0, 1, 400)
    spiral = c + (R0 - (R0 - R1) * a)[:, None] * np.c_[np.cos(a0 - turn * a), np.sin(a0 - turn * a)]
    st = spiral[0]; tg = np.array([np.sin(a0), -np.cos(a0)])
    back = bez(np.array([0.0, 30.0]), np.array([30.0, 30.0]), st - 35 * tg, st)
    k = np.argmin(np.abs((a0 - turn * a) + np.pi / 2))
    bp = spiral[k]
    branch = bez(bp, bp + [25.0, 0.0], np.array([Wp - 20.0, 30.0]), np.array([float(Wp), 30.0]))
    lines = [back, spiral, branch]
    img = Image.new("L", (Wp * 14, Hp), 0); dr = ImageDraw.Draw(img)
    for per in range(14):
        for ln in lines:
            pts = [(x + per * Wp, Hp - 1 - y) for x, y in ln]
            dr.line(pts, fill=255, width=1)
    m = np.asarray(img) > 0
    m = m[:, Wp: Wp + 12 * Wp]
    dist = nd.distance_transform_edt(~m)
    pxmm = Hp / (WAVE_BAND[1] - WAVE_BAND[0])
    x = dist / pxmm / 0.42                      # groove half-width 0.42 mm
    g = np.where(x < 1, np.cos(np.pi / 2 * np.clip(x, 0, 1)) ** 1.3, 0.0)
    return g.astype(np.float32), m


def build_bell(res):
    def spacing(s, r, z):
        base = np.where((s > 19.5) & (s < 40.5) & (z == 1), 0.12, 0.21)
        base = np.where((s < -2.99) & (r < 16.9), 2.0, base)
        base = np.where(z == 2, 0.12, base); base = np.where(z == 3, 0.08, base); base = np.where(z == 4, 0.15, base)
        return base / res
    s, r, z = bell_rows(spacing)
    nt = int(600 * res)
    O = np.array([BELL_X0, BLK["yc"], 0.0])
    V0, F, row, th = lathe(s, r, r, nt, O, [1, 0, 0], [0, 1, 0])
    S, R, Zn = s[row], r[row], z[row]
    p = SPart("bell", V0, F, weight=3.2, mat="bronze")
    p.prm = dict(s=S, r=R, z=Zn, th=th)
    # ---- relief
    disp = np.zeros(len(V0))
    side = Zn == 1
    for b in BEADS:
        x = np.abs(S - b) / 1.0
        disp += np.where(side & (x < 1), 1.5 * np.clip(1 - x * x, 0, 1) ** 0.55, 0.0)
    g, _ = wave_map()
    H, W = g.shape
    gp = np.c_[g[:, -4:], g, g[:, :4]]
    band = side & (S > WAVE_BAND[0] - 0.3) & (S < WAVE_BAND[1] + 0.3)
    col = (np.mod(th, 2 * np.pi) / (2 * np.pi)) * W + 4
    rowp = (WAVE_BAND[1] - S) / (WAVE_BAND[1] - WAVE_BAND[0]) * (H - 1)
    groove = np.where(band, L.bilinear(gp, col, rowp), 0.0)
    disp -= 0.6 * groove
    # star on the striking face
    face = Zn == 4
    star = np.zeros(len(V0))
    for k in range(4):
        al = k * np.pi / 2
        dl = np.angle(np.exp(1j * (th - al)))
        l = R * np.cos(dl); d = R * np.abs(np.sin(dl))
        hw = 2.5 + 3.6 * np.clip(1 - l / 21.4, 0, 1)
        x = np.sqrt((d / hw) ** 2 + 0.004)
        h = 2.0 * np.clip((1 - x) / (1 - np.sqrt(0.004)), 0, 1) * (np.cos(dl) > 0)     # crest exactly 2 mm, softly rounded
        star = np.maximum(star, h)
    star *= np.clip((21.6 - R) / 0.5, 0, 1)
    star = np.where(face, star, 0.0)
    disp += star
    # fine casting texture and light peening on the face
    disp += 0.018 * fbm(V0, 0.5, 2, 3) + np.where(face, 0.03 * fbm(V0, 0.8, 2, 4), 0.0)
    set_disp(p, disp)
    p.prm.update(groove=groove, star=star)

    def game():
        ss = np.array([-3, -3, 0, 4, 8, 12, 15, 22, 30, 38, 45, 52, 58, 63, 67, 70.0])
        P, Zp, (sj, rj, phj) = bell_profile_fn()
        side_ = Zp == 1
        rr = np.interp(ss, P[side_, 0], P[side_, 1]); rr[0] = 0
        phs = np.array([phj, -0.1, 0.5, 1.1, 1.57, 2.1, 2.6, np.pi])
        s2 = np.r_[ss[ss < sj - 0.4], 72 + 3 * np.sin(phs), 71.6, 71.0]
        r2 = np.r_[rr[ss < sj - 0.4], 25 + 3 * np.cos(phs), 22.0, 21.4]
        fr = np.array([16.0, 10.0, 4.5, 0.0])
        s2 = np.r_[s2, 71 + 2 * (1 - (fr / 21.4) ** 2)]; r2 = np.r_[r2, fr]
        Vg, Fg, _, _ = lathe(s2, r2, r2, 32, O, [1, 0, 0], [0, 1, 0])
        return split_sharp(Vg, Fg, 80)
    p.game = game
    return p


def colour_bell(p):
    q = p.prm; S, R, Zn, th = q["s"], q["r"], q["z"], q["th"]
    P = p.V0
    mott = 0.10 * fbm(P, 4.0, 3, 21) + 0.06 * fbm(P, 1.0, 2, 22)
    c = BRONZE * (1 + mott)[:, None]
    # darker, browner tarnish clouds (old bronze is never one even colour)
    tarn = smoothstep(-0.2, 0.5, fbm(P, 6.0, 3, 23))
    shelter = np.where(Zn == 1, smoothstep(30, 45, S) * smoothstep(68, 55, S), 0.0)       # the waist, out of reach
    c = mix(c, BRONZE * np.array([0.52, 0.46, 0.42]), np.clip(0.6 * tarn + 0.5 * shelter, 0, 0.85))
    pits = smoothstep(0.62, 0.8, vnoise(P, 0.22, 31)) * smoothstep(-0.2, 0.3, fbm(P, 5.0, 2, 32))
    c = c * (1 - 0.35 * pits)[:, None]
    # fine turning and polishing lines running round the bell, a little lighter and darker
    turn = vnoise(np.c_[S * 7.0, np.zeros_like(S), np.zeros_like(S)], 1.0, 29) * (0.5 + 0.5 * fbm(P, 3.0, 2, 30))
    c = c * (1 + 0.07 * turn * (Zn == 1))[:, None]
    side = Zn == 1
    # bright worn bronze: shoulder, bead tops, lip, star ridges (and a little on the face's middle, where it strikes)
    beadh = np.zeros(len(P))
    for b in BEADS:
        beadh = np.maximum(beadh, np.where(side, np.clip(1 - np.abs(S - b), 0, 1), 0))
    broad = np.where(side, 0.8 * np.exp(-((S - 13.5) / 4.5) ** 2), 0.0)            # the shoulder, rubbed in patches
    broad = np.maximum(broad, np.where(side & (S > 62), 0.45 * smoothstep(62, 70.5, S), 0.0))
    broad = np.maximum(broad, np.where(Zn == 4, 0.3 * np.clip(1 - R / 7, 0, 1), 0.0))
    ph = np.where(Zn == 2, np.arctan2(S - 72, R - 25), 0.0)      # 0 outside, pi/2 at the top of the lip
    edge = np.maximum(beadh ** 1.2, (q["star"] / 2.0) ** 1.6)                         # crisp edges, rubbed all along
    edge = np.maximum(edge, np.where(Zn == 2, np.exp(-((ph - 1.25) / 0.75) ** 2), 0.0))
    patch = smoothstep(-0.35, 0.25, fbm(P, 1.6, 3, 24))
    wear = np.maximum(broad * (0.35 + 0.65 * patch), edge * (0.8 + 0.2 * smoothstep(-0.5, 0.5, fbm(P, 2.5, 2, 27))))
    hi = BRONZE_HI * (1 + 0.08 * fbm(P, 0.5, 2, 25))[:, None]
    c = mix(c, hi, np.clip(1.1 * wear, 0, 1))
    c = mix(c, np.minimum(BRONZE_HI * 1.12, 255), 0.55 * np.clip(wear - 0.7, 0, 1) / 0.3)   # brightest rub
    # fine bright scratches, some round the bell and some along it
    for k, sc in enumerate(([0.25, 6.0, 6.0], [6.0, 0.25, 0.25])):
        v = vnoise(P, sc, 33 + k)
        c = mix(c, BRONZE_HI, 0.45 * np.exp(-(v / 0.025) ** 2) * smoothstep(0.15, 0.55, fbm(P, 4.0, 2, 35 + k)) * (Zn == 1))
    # creases: the wave grooves, the feet of the bead lines, the lip's inner corner, and the joint with the block
    foot = np.zeros(len(P))
    for b in BEADS:
        foot = np.maximum(foot, np.where(side, np.exp(-((np.abs(S - b) - 1.2) / 0.6) ** 2), 0))
    corner = np.where(Zn == 3, 1.0, 0.0)
    corner = np.maximum(corner, np.where(Zn == 4, smoothstep(17.0, 21.4, R) ** 1.5, 0.0))
    corner = np.maximum(corner, np.where(Zn == 2, smoothstep(2.3, np.pi, ph), 0.0))
    g = q["groove"]
    shade = 1 - 0.42 * g - 0.22 * foot - 0.3 * corner * (1 - 0.6 * (q["star"] > 0.3))
    shade -= np.where(side, 0.3 * np.exp(-np.clip(S, 0, None) / 1.2), 0)
    # the face between the star's arms sits low: slightly darker toward the wall
    shade -= np.where(Zn == 4, 0.12 * smoothstep(8, 21, R) * (q["star"] < 0.2), 0)
    c = c * np.clip(shade, 0.35, 1)[:, None]
    # verdigris: thin and patchy, only in the hollows
    hol = np.clip(np.maximum.reduce([np.sqrt(g), foot * 0.85, corner * 0.9]), 0, 1)
    vn = fbm(P, 1.1, 3, 26)
    patchy = smoothstep(-0.15, 0.3, vn) * (0.55 + 0.45 * smoothstep(-0.3, 0.6, fbm(P, 0.35, 2, 27)))
    vcol = VERD * (1 + 0.12 * fbm(P, 0.4, 2, 28))[:, None]
    c = mix(c, vcol, 0.88 * hol * patchy)
    p.C = c


# ---------------------------------------------------------------- iron block (the eye)
def block_planes(X, Y, Z):
    b = BLK
    x, y, z = np.abs(X), np.abs(Y - b["yc"]), np.abs(Z)
    hx, hy, hz, bv = b["hx"], b["hy"], b["hz"], b["bev"]
    r2, r3 = np.sqrt(2), np.sqrt(3)
    return np.stack([x - hx, y - hy, z - hz,
                     (x + y - (hx + hy - bv)) / r2, (x + z - (hx + hz - bv)) / r2, (y + z - (hy + hz - bv)) / r2,
                     (x + y + z - (hx + hy + hz - 2 * bv - 0.7)) / r3], -1)


def build_block(res):
    from skimage.measure import marching_cubes
    h = 0.3 / res
    xs = np.arange(-19.5, 19.5 + h, h); ys = np.arange(450.5, 497.5 + h, h); zs = np.arange(-18.5, 18.5 + h, h)
    X, Y, Zg = np.meshgrid(xs, ys, zs, indexing="ij")
    D = block_planes(X, Y, Zg).max(-1)
    v, f, _, _ = marching_cubes(D.astype(np.float32), 0.0, spacing=(h, h, h))
    V0 = v + np.array([xs[0], ys[0], zs[0]]); F = orient_out(V0, f.astype(np.int64))
    p = SPart("block", V0, F, weight=2.2, mat="iron")
    disp = dimples(V0, F, 1.8, 3.6, 0.12, 0.26, 1.35, seed=31) + 0.012 * fbm(V0, 0.4, 2, 32)
    set_disp(p, disp)

    def game():
        b = BLK; bv = b["bev"]
        pts = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    hx, hy, hz = b["hx"], b["hy"], b["hz"]
                    for q in ((hx, hy - bv, hz - bv), (hx - bv, hy, hz - bv), (hx - bv, hy - bv, hz)):
                        pts.append((sx * q[0], b["yc"] + sy * q[1], sz * q[2]))
        from scipy.spatial import ConvexHull
        P = np.array(pts, float); hull = ConvexHull(P)
        Fg = fix_winding(P, hull.simplices.astype(np.int64))
        return split_sharp(P, Fg, 20)
    p.game = game
    return p


def colour_block(p):
    pl = block_planes(*p.V0.T)
    srt = np.sort(pl, -1)
    ridge = np.exp(-np.abs(srt[:, -2]) / 0.45)           # near an edge where two faces meet
    n = np.abs(p.N0); bevel = (n.max(1) < 0.93).astype(float)
    wear = np.clip(0.55 * bevel + 0.75 * ridge, 0, 1)
    iron_colour(p, wear, 41, scratch_axis=0)


# ---------------------------------------------------------------- beak, top spike and collar (swept)
def beak_centre(t):
    """The beak's centre line by fraction of its length: horizontal at the block, bending down to 22 mm lower."""
    xs = np.linspace(0, 1, 4001)
    def curve(Xe):
        x = xs * Xe; y = -BEAK_DROP * (x / Xe) ** 2.2
        return x, y
    lo, hi = 60.0, 90.0
    for _ in range(50):
        Xe = 0.5 * (lo + hi); x, y = curve(Xe)
        Ln = np.sum(np.hypot(np.diff(x), np.diff(y)))
        lo, hi = (Xe, hi) if Ln < BEAK_LEN else (lo, Xe)
    x, y = curve(0.5 * (lo + hi))
    d = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]; d /= d[-1]
    tt = np.clip(t, 0, 1)
    X = -BLK["hx"] - np.interp(tt, d, x); Y = BLK["yc"] + np.interp(tt, d, y)
    # before the block face (t < 0): straight on into the block
    X = np.where(t < 0, -BLK["hx"] - t * BEAK_LEN, X)
    return np.c_[X, Y, np.zeros_like(X)]


def build_beak(res):
    n = int(400 * res)
    t = np.r_[np.linspace(-0.035, 0.0, 8), np.linspace(0, 1, n)[1:]]
    C = beak_centre(t)
    T = L.normalize(np.gradient(C, axis=0)); Z = np.array([0, 0, 1.0])
    Nn = L.normalize(np.cross(T, Z)); Bn = np.tile(Z, (len(t), 1))
    hd = BEAK_HALF * (1 - np.clip(t, 0, 1))            # half the corner-to-corner size
    ke, ka = int(54 * res), max(4, int(8 * res))
    sec, cdist = [], []
    for k in range(len(t)):
        w = max(hd[k], 1e-3) / np.sqrt(2)
        P2, D2 = rounded_square(w, min(0.35, 0.35 * w), ke, ka, rot=np.pi / 4)
        sec.append(P2); cdist.append(D2)
    sec = np.array(sec); cdist = np.array(cdist)
    V0, F = sweep(C, Nn, Bn, sec)
    K = sec.shape[1]
    tv = np.r_[np.repeat(t, K), t[0], t[-1]][: len(V0)]
    cdv = np.r_[cdist.ravel(), 9, 0][: len(V0)]
    p = SPart("beak", V0, F, weight=1.8, mat="iron")
    p.prm = dict(t=tv, cd=cdv)
    set_disp(p, dimples(V0, F, 1.2, 2.6, 0.05, 0.12, 1.2, seed=51) * np.clip((1 - tv) * 3, 0, 1))

    def game():
        tg = np.array([-0.035, 0.0, 0.12, 0.25, 0.38, 0.5, 0.62, 0.74, 0.86, 1.0])
        Cg = beak_centre(tg); Tg = L.normalize(np.gradient(Cg, axis=0))
        Ng = L.normalize(np.cross(Tg, Z)); Bg = np.tile(Z, (len(tg), 1))
        hg = np.maximum(BEAK_HALF * (1 - np.clip(tg, 0, 1)), 0.05)
        sq = np.array([[1, 0], [0, 1], [-1, 0], [0, -1]], float)
        secg = hg[:, None, None] * sq[None]
        Vg, Fg = sweep(Cg, Ng, Bg, secg)
        return split_sharp(Vg, Fg, 40)
    p.game = game
    return p


def build_spike(res):
    n = int(260 * res)
    y = np.r_[np.linspace(BLK_TOP - 3, BLK_TOP, 6), np.linspace(BLK_TOP, SPIKE_TOP, n)[1:]]
    C = np.c_[np.zeros_like(y), y, np.zeros_like(y)]
    Nn = np.tile([1.0, 0, 0], (len(y), 1)); Bn = np.tile([0, 0, -1.0], (len(y), 1))   # a along X, b along -Z
    w = 8.0 * (1 - np.clip((y - BLK_TOP) / 50.0, 0, 1))
    ke, ka = int(44 * res), max(4, int(7 * res))
    sec, cd = [], []
    for k in range(len(y)):
        P2, D2 = rounded_square(max(w[k], 1e-3), min(0.35, 0.35 * max(w[k], 1e-3)), ke, ka)
        sec.append(P2); cd.append(D2)
    sec = np.array(sec)
    V0, F = sweep(C, Nn, Bn, sec)
    K = sec.shape[1]
    p = SPart("spike", V0, F, weight=1.7, mat="iron")
    p.prm = dict(y=np.r_[np.repeat(y, K), y[0], y[-1]][: len(V0)], cd=np.r_[np.array(cd).ravel(), 9, 0][: len(V0)])
    set_disp(p, dimples(V0, F, 1.0, 2.2, 0.04, 0.1, 1.2, seed=61))

    def game():
        yg = np.array([BLK_TOP - 3, BLK_TOP, BLK_TOP + 25, SPIKE_TOP])
        Cg = np.c_[np.zeros(4), yg, np.zeros(4)]
        wg = np.maximum(8.0 * (1 - np.clip((yg - BLK_TOP) / 50.0, 0, 1)), 0.04)
        sq = np.array([[1, 1], [-1, 1], [-1, -1], [1, -1]], float)
        Vg, Fg = sweep(Cg, np.tile([1.0, 0, 0], (4, 1)), np.tile([0, 0, -1.0], (4, 1)), wg[:, None, None] * sq[None])
        return split_sharp(Vg, Fg, 40)
    p.game = game
    return p


def colour_pointed(p, seed):
    cd = p.prm["cd"]
    wear = np.exp(-cd / 0.55) * 0.95
    # the very point is bright where it has been sharpened
    if "t" in p.prm:
        wear = np.maximum(wear, 0.7 * smoothstep(0.82, 1.0, p.prm["t"]))
    else:
        wear = np.maximum(wear, 0.7 * smoothstep(SPIKE_TOP - 9, SPIKE_TOP, p.prm["y"]))
    iron_colour(p, wear, seed, scratch_axis=0 if "t" in p.prm else 1)


def build_collar(res):
    # square collar, 20 mm across its flats, 3 mm tall, corners rounded 2 mm in plan, top edge rounded 0.8 mm
    rr = 0.8
    yy = np.r_[BLK_TOP - 1.0, np.linspace(BLK_TOP, BLK_TOP + 3 - rr, 8)[:-1],
               BLK_TOP + 3 - rr + rr * np.sin(np.linspace(0, np.pi / 2, int(14 * res) + 4)), BLK_TOP + 3.0]
    ww = np.r_[10.0, np.full(7, 10.0), 10 - rr + rr * np.cos(np.linspace(0, np.pi / 2, int(14 * res) + 4)), 7.0]
    C = np.c_[np.zeros_like(yy), yy, np.zeros_like(yy)]
    sec, cd = [], []
    for w in ww:
        P2, D2 = rounded_square(w, 2.0 - (10 - w) * 0.5, int(56 * res), int(24 * res))
        sec.append(P2); cd.append(D2)
    sec = np.array(sec)
    V0, F = sweep(C, np.tile([1.0, 0, 0], (len(yy), 1)), np.tile([0, 0, -1.0], (len(yy), 1)), sec)
    K = sec.shape[1]
    p = SPart("collar", V0, F, weight=2.0, mat="iron")
    p.prm = dict(y=np.r_[np.repeat(yy, K), yy[0], yy[-1]][: len(V0)])
    set_disp(p, dimples(V0, F, 0.6, 1.3, 0.03, 0.07, 1.2, seed=71))

    def game():
        yg = np.array([BLK_TOP - 1, BLK_TOP + 2.2, BLK_TOP + 2.75, BLK_TOP + 3.0, BLK_TOP + 3.0])
        wg = np.array([10.0, 10.0, 9.75, 9.2, 7.0])
        secg = np.array([rounded_square(w, 2.0, 1, 3)[0] for w in wg])
        Vg, Fg = sweep(np.c_[np.zeros(5), yg, np.zeros(5)], np.tile([1.0, 0, 0], (5, 1)), np.tile([0, 0, -1.0], (5, 1)), secg)
        return split_sharp(Vg, Fg, 50)
    p.game = game
    return p


def colour_collar(p):
    top = smoothstep(BLK_TOP + 1.8, BLK_TOP + 2.6, p.prm["y"])
    iron_colour(p, 0.25 + 0.6 * top, 72)


# ---------------------------------------------------------------- domed rivet heads
def dome(name, centre, axis, diam, height, res, weight=2.5, game_nt=14):
    Rb = diam / 2; Rs = (Rb ** 2 + height ** 2) / (2 * height); ac = height - Rs
    a = np.r_[0.0, 0.0, 0.5, 0.5 + np.linspace(0, height, int(40 * res) + 4)[1:]]
    r = np.r_[0.0, Rb, Rb, np.sqrt(np.clip(Rs ** 2 - (a[3:] - 0.5 - ac) ** 2, 0, None))]
    r[-1] = 0.0
    ax = L.normalize(np.asarray(axis, float)); ref = [0, 1.0, 0] if abs(ax[1]) < 0.9 else [1.0, 0, 0]
    O = np.asarray(centre, float) - 0.5 * ax
    V0, F, row, th = lathe(a, r, r, int(160 * res), O, ax, ref)
    p = SPart(name, V0, F, weight=weight, mat="iron")
    p.prm = dict(h=a[row] - 0.5, hmax=height)
    set_disp(p, 0.01 * fbm(V0, 0.4, 2, 81) + dimples(V0, F, 0.5, 1.0, 0.02, 0.05, 1.0, seed=82))

    def game():
        ag = np.r_[0.0, 0.0, 0.5, 0.5 + height * np.array([0.0, 0.4, 0.75, 1.0])]
        rg = np.r_[0.0, Rb, Rb, np.sqrt(np.clip(Rs ** 2 - (ag[3:] - 0.5 - ac) ** 2, 0, None))]; rg[-1] = 0
        Vg, Fg, _, _ = lathe(ag, rg, rg, game_nt, O, ax, ref)
        return Vg, Fg
    p.game = game
    return p


def colour_dome(p, seed):
    h = p.prm["h"] / p.prm["hmax"]
    wear = 0.35 + 0.65 * smoothstep(0.15, 0.85, h)
    iron_colour(p, wear, seed)
    p.C = p.C * (1 - 0.35 * np.exp(-np.clip(p.prm["h"], 0, None) / 0.35))[:, None]


# ---------------------------------------------------------------- haft, langets, grip, pommel
def swell(y):
    y = np.asarray(y, float)
    return np.where(y <= 100, 2.0, np.where(y >= 160, 0.0, 1.0 * (1 + np.cos(np.pi * (y - 100) / 60))))


def build_haft(res):
    y = np.r_[85.0, 85.0, np.arange(85.0, 470.0, 1.0 / res)[1:], 470.0, 470.0]
    rx = HAFT_RX + swell(y); rz = HAFT_RZ + swell(y)
    rx[[0, -1]] = 0; rz[[0, -1]] = 0
    V0, F, row, th = lathe(y, rz, rx, int(340 * res), [0, 0, 0], [0, 1, 0], [0, 0, 1])
    p = SPart("haft", V0, F, weight=0.8, mat="wood")
    # fine straight grain: thin grooves along the haft, from noise stretched along Y
    P = V0
    g1 = vnoise(P, [0.55, 30.0, 0.55], 91); g2 = vnoise(P, [1.3, 60.0, 1.3], 92)
    line = np.exp(-(g1 / 0.09) ** 2)
    disp = -0.05 * line - 0.03 * np.exp(-(g2 / 0.08) ** 2) + 0.01 * fbm(P, [0.3, 3.0, 0.3], 2, 93)
    set_disp(p, disp)
    p.prm = dict(line=line, line2=np.exp(-(g2 / 0.08) ** 2))

    def game():
        yg = np.r_[85.0, 85.0, 88.0, 96, 104, 115, 128, 142, 160, 300, 470.0, 470.0]
        rxg = HAFT_RX + swell(yg); rzg = HAFT_RZ + swell(yg); rxg[[0, -1]] = 0; rzg[[0, -1]] = 0
        Vg, Fg, _, _ = lathe(yg, rzg, rxg, 22, [0, 0, 0], [0, 1, 0], [0, 0, 1])
        return Vg, Fg
    p.game = game
    return p


def colour_haft(p):
    P = p.V0; y = P[:, 1]
    band = fbm(P, [1.6, 70.0, 1.6], 3, 94)
    c = ASH * (1 + 0.07 * band + 0.03 * fbm(P, 3.0, 2, 95))[:, None]
    c = mix(c, ASH_GRAIN * 0.92, np.clip(0.9 * p.prm["line"] + 0.6 * p.prm["line2"], 0, 1))
    c = mix(c, ASH_GRAIN * 0.95, 0.25 * smoothstep(0.2, 0.7, band))
    # handled near the grip: darker, warmer, a little greasy and smudged
    hand = smoothstep(200, 95, y) * (0.7 + 0.3 * smoothstep(-0.4, 0.4, fbm(P, 6.0, 2, 96)))
    c = mix(c, c * np.array([0.66, 0.56, 0.46]), 0.95 * hand)
    p.C = c


def ellipse_arc_table(rx, rz):
    ph = np.linspace(-np.pi, np.pi, 20001)
    x, z = rx * np.sin(ph), rz * np.cos(ph)
    s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]
    s -= np.interp(0.0, ph, s)
    return ph, s


def build_langet(side, res):
    """side +1: front (+Z), -1: back (-Z)."""
    px = 0.1
    y_top = LANGET_TOP + 4.0                       # runs up into the block (its bevel)
    y_bot = LANGET_TOP - LANGET_LEN
    nr = int((y_top - y_bot) / px) + 10; nc = int(2 * 7.6 / px) + 1
    rows = np.arange(nr); cols = np.arange(nc)
    Yg = y_top - rows[:, None] * px; Ag = -7.6 + cols[None, :] * px
    hw = np.where(Yg >= y_bot + LANGET_POINT, LANGET_HW, LANGET_HW * np.clip((Yg - y_bot) / LANGET_POINT, 0, 1))
    mask = (np.abs(Ag) <= hw) & (Yg >= y_bot) & (Yg <= y_top)
    Rr = 0.8 / px
    def prof(sd, x, y, e):
        return (LANGET_T / 2 / px) * np.sqrt(np.clip(1 - (1 - np.minimum(sd, Rr) / Rr) ** 2, 0, 1))
    Vs, Fs = L.slab(mask, (0, 0), 2.7 / res, prof)
    a = -7.6 + Vs[:, 0] * px; yv = y_top + Vs[:, 1] * px; t = 1.0 + Vs[:, 2] * px * 1.2   # back face 0.5 mm in the wood
    ph_t, s_t = ellipse_arc_table(HAFT_RX, HAFT_RZ)
    def place(a_, y_, t_):
        if side > 0:
            ph_ = np.interp(a_, s_t, ph_t)
        else:
            ph_ = np.interp(a_, s_t, ph_t) + np.pi
        n = L.normalize(np.c_[np.sin(ph_) / HAFT_RX, np.zeros_like(ph_), np.cos(ph_) / HAFT_RZ])
        base = np.c_[HAFT_RX * np.sin(ph_), y_, HAFT_RZ * np.cos(ph_)]
        return base + n * t_[:, None]
    V0 = place(a, yv, t)
    F = orient_out(V0, Fs)
    nm = "langet_front" if side > 0 else "langet_back"
    p = SPart(nm, V0, F, weight=1.4, mat="iron")
    sdf = L.sdf_of_mask(mask)
    sd = L.bilinear(sdf, Vs[:, 0], -Vs[:, 1]) * px
    p.prm = dict(sd=sd, top=(Vs[:, 2] > 0))
    set_disp(p, dimples(V0, F, 1.4, 2.8, 0.09, 0.2, 1.3, seed=101 + side))
    p.place = place

    def game():
        A_ = np.array([-7.0, -3.5, 0.0, 3.5, 7.0]); Yr = np.array([y_top, 420.0, 380.0, 345.0, y_bot + LANGET_POINT])
        top, bot = [], []
        for yy in Yr:
            top.append(place(A_, np.full(5, yy), np.full(5, 2.5))); bot.append(place(A_, np.full(5, yy), np.full(5, -0.5)))
        tip_t = place(np.array([0.0]), np.array([y_bot]), np.array([2.5])); tip_b = place(np.array([0.0]), np.array([y_bot]), np.array([-0.5]))
        Vt = np.r_[np.concatenate(top), tip_t]; Vb = np.r_[np.concatenate(bot), tip_b]
        nrw = len(Yr); idx = np.arange(nrw * 5).reshape(nrw, 5); tip = nrw * 5
        Ft = []
        for i in range(nrw - 1):
            for j in range(4):
                a0, b0, c0, d0 = idx[i, j], idx[i, j + 1], idx[i + 1, j], idx[i + 1, j + 1]
                Ft += [(a0, c0, b0), (b0, c0, d0)]
        for j in range(4):
            Ft.append((idx[-1, j], tip, idx[-1, j + 1]))
        Ft = np.array(Ft)
        n1 = len(Vt)
        Vg = np.r_[Vt, Vb]
        Fg = np.r_[Ft, Ft[:, [0, 2, 1]] + n1]
        # walls round the outline
        ring = list(idx[:, 0]) + [tip] + list(idx[::-1, 4]) + list(idx[0, 4:0:-1])
        Fw = []
        for i in range(len(ring)):
            u, v = ring[i], ring[(i + 1) % len(ring)]
            Fw += [(u, v, u + n1), (v, v + n1, u + n1)]
        Fg = np.r_[Fg, np.array(Fw)]
        Fg = fix_winding(Vg, Fg)
        return split_sharp(Vg, Fg, 40)
    p.game = game
    return p


def colour_langet(p):
    sd = p.prm["sd"]
    wear = 0.85 * np.exp(-np.clip(sd, 0, None) / 0.55) * p.prm["top"] + 0.12
    iron_colour(p, wear, 103, scratch_axis=1)


def build_leather(res):
    pitch = (LEATHER[1] - LEATHER[0]) / TURNS
    y = np.r_[LEATHER[0] - 1, LEATHER[0] - 1, np.arange(LEATHER[0] - 1, LEATHER[1] + 1, 0.34 / res)[1:], LEATHER[1] + 1, LEATHER[1] + 1]
    rx = np.full_like(y, HAFT_RX + 1.4); rz = np.full_like(y, HAFT_RZ + 1.4); rx[[0, -1]] = 0; rz[[0, -1]] = 0
    V0, F, row, th = lathe(y, rz, rx, int(380 * res), [0, 0, 0], [0, 1, 0], [0, 0, 1])
    Y = V0[:, 1]
    q = np.mod((Y - LEATHER[0]) / pitch - th / (2 * np.pi), 1.0)
    e = q * pitch                                     # mm above this turn's lower edge
    top = 1.15 * (1 - e / pitch)
    rnd = 0.6 * (1 - np.sqrt(np.clip(1 - (1 - np.minimum(e / 0.6, 1)) ** 2, 0, 1)))
    P = V0
    grain = 0.05 * fbm(P, 0.35, 3, 111) + 0.02 * fbm(P, 0.12, 2, 112)
    crease = -0.04 * np.exp(-(vnoise(P, [2.0, 0.25, 2.0], 113) / 0.06) ** 2)
    p = SPart("leather", V0, F, weight=1.3, mat="leather")
    set_disp(p, top - rnd + grain + crease)
    p.prm = dict(e=e, pitch=pitch)

    def game():
        yg = np.r_[LEATHER[0] - 1, LEATHER[0] - 1, np.linspace(LEATHER[0] - 1, LEATHER[1] + 1, 12)[1:-1], LEATHER[1] + 1, LEATHER[1] + 1]
        rxg = np.full_like(yg, HAFT_RX + 1.95); rzg = np.full_like(yg, HAFT_RZ + 1.95); rxg[[0, -1]] = 0; rzg[[0, -1]] = 0
        Vg, Fg, _, _ = lathe(yg, rzg, rxg, 24, [0, 0, 0], [0, 1, 0], [0, 0, 1])
        return Vg, Fg
    p.game = game
    return p


def colour_leather(p):
    e, pitch = p.prm["e"], p.prm["pitch"]; P = p.V0
    c = LEATH * (1 + 0.1 * fbm(P, 2.5, 3, 121) + 0.06 * fbm(P, 0.4, 2, 122))[:, None]
    hi = smoothstep(0.35, 1.0, e) * smoothstep(6.5, 1.5, e)          # the high part just above each step
    hi = hi * (0.55 + 0.45 * smoothstep(-0.3, 0.5, fbm(P, 3.0, 2, 123)))
    c = mix(c, LEATH_HI * (1 + 0.05 * fbm(P, 0.3, 2, 124))[:, None], 0.8 * hi)
    edge = np.maximum(np.exp(-e / 0.35), smoothstep(pitch - 2.2, pitch, e))   # strap edges and the shadowed step
    c = mix(c, LEATH_DK, 0.85 * edge)
    c = c * (1 - 0.25 * smoothstep(pitch - 1.0, pitch, e))[:, None]
    p.C = c


def ring_band(name, y0, y1, res, proud=3.0):
    rr = 1.0
    t = np.linspace(0, np.pi / 2, int(12 * res) + 4)
    lo = y0 + rr - rr * np.cos(t); lo_o = proud - rr + rr * np.sin(t)
    hi_ = y1 - rr + rr * np.sin(t); hi_o = proud - rr + rr * np.cos(t)
    ym = np.linspace(y0 + rr, y1 - rr, int(30 * res) + 3)[1:-1]
    y = np.r_[y0, y0, lo, ym, hi_, y1, y1]
    o = np.r_[-1.2, -1.2, lo_o, np.full_like(ym, proud), hi_o, -1.2, -1.2]
    rx = HAFT_RX + o; rz = HAFT_RZ + o; rx[[0, -1]] = 0; rz[[0, -1]] = 0
    V0, F, row, th = lathe(y, rz, rx, int(360 * res), [0, 0, 0], [0, 1, 0], [0, 0, 1])
    p = SPart(name, V0, F, weight=1.6, mat="iron")
    p.prm = dict(o=o[row], y=y[row])
    set_disp(p, dimples(V0, F, 0.8, 1.8, 0.04, 0.09, 1.2, seed=131 + int(y0)))

    def game():
        tg = np.array([0.0, np.pi / 4, np.pi / 2])
        yg = np.r_[y0, y0, y0 + rr - rr * np.cos(tg), y1 - rr + rr * np.sin(tg[::-1]), y1, y1]
        og = np.r_[-1.2, -1.2, proud - rr + rr * np.sin(tg), proud - rr + rr * np.sin(tg[::-1]), -1.2, -1.2]
        rxg = HAFT_RX + og; rzg = HAFT_RZ + og; rxg[[0, -1]] = 0; rzg[[0, -1]] = 0
        Vg, Fg, _, _ = lathe(yg, rzg, rxg, 24, [0, 0, 0], [0, 1, 0], [0, 0, 1])
        return split_sharp(Vg, Fg, 50)
    p.game = game
    return p


def colour_ring(p, seed):
    o = p.prm["o"]; y = p.prm["y"]
    edge = np.exp(-np.minimum(np.abs(y - y.min()), np.abs(y.max() - y)) / 0.9) * (o > 1.5)
    wear = 0.3 * (o > 2.6) + 0.6 * edge
    iron_colour(p, wear, seed, scratch_axis=1)
    p.C = p.C * (1 - 0.35 * smoothstep(1.6, -1.0, o))[:, None]


def build_cap(res):
    y0, y1 = CAP[1] + 1.0, CAP[0]        # top (inside the ring) to the flat end
    H = y0 - y1
    rr = 1.5
    ys = np.linspace(y0, y1 + rr, int(70 * res) + 4)
    t = (y0 - ys) / (H - rr)
    fx = HAFT_RX + 0.3 + (16.5 - HAFT_RX - 0.3) * t ** 1.8
    fz = HAFT_RZ + 0.3 + (16.5 - HAFT_RZ - 0.3) * t ** 1.8
    a = np.linspace(0, np.pi / 2, int(14 * res) + 4)[1:]
    yr = y1 + rr - rr * np.sin(a); off = rr * (1 - np.cos(a))
    fr = np.linspace(16.5 - rr, 0, int(50 * res) + 4)[1:]
    y = np.r_[y0, ys, yr, np.full_like(fr, y1)]
    rx = np.r_[0, fx, 16.5 - off, fr]; rz = np.r_[0, fz, 16.5 - off, fr]
    V0, F, row, th = lathe(y, rz, rx, int(280 * res), [0, 0, 0], [0, 1, 0], [0, 0, 1])
    p = SPart("cap", V0, F, weight=1.5, mat="iron")
    zone = np.r_[0, np.zeros_like(ys), np.ones_like(yr), np.full_like(fr, 2)][row]
    p.prm = dict(zone=zone, y=y[row], r=np.r_[0, fx, 16.5 - off, fr][row])
    set_disp(p, dimples(V0, F, 1.4, 2.8, 0.09, 0.2, 1.3, seed=141))

    def game():
        tg = np.array([0, 0.35, 0.7, 1.0])
        ysg = y0 - tg * (H - rr)
        fxg = HAFT_RX + 0.3 + (16.5 - HAFT_RX - 0.3) * ((y0 - ysg) / (H - rr)) ** 1.8
        fzg = HAFT_RZ + 0.3 + (16.5 - HAFT_RZ - 0.3) * ((y0 - ysg) / (H - rr)) ** 1.8
        ag = np.array([np.pi / 4, np.pi / 2])
        yg = np.r_[y0, ysg, y1 + rr - rr * np.sin(ag), y1, y1]
        rxg = np.r_[0, fxg, 16.5 - rr * (1 - np.cos(ag)), 8.0, 0]
        rzg = np.r_[0, fzg, 16.5 - rr * (1 - np.cos(ag)), 8.0, 0]
        Vg, Fg, _, _ = lathe(yg, rzg, rxg, 24, [0, 0, 0], [0, 1, 0], [0, 0, 1])
        return split_sharp(Vg, Fg, 50)
    p.game = game
    return p


def colour_cap(p):
    z = p.prm["zone"]
    wear = 0.75 * (z == 1) + 0.25 * (z == 2) * smoothstep(9, 15, p.prm["r"]) + 0.1
    iron_colour(p, wear, 142, scratch_axis=1)


def build_foot(res):
    y = np.r_[CAP[0] + 0.6, CAP[0] + 0.6, np.linspace(CAP[0] + 0.6, CAP[0] - 3.2, int(30 * res) + 4), CAP[0] - 3.2]
    u = np.clip((CAP[0] + 0.6 - y) / 3.8, 0, 1)
    r = 2.7 + 2.0 * (1 - u) ** 2.2
    r[[0, -1]] = 0
    V0, F, row, th = lathe(y, r, r * 1.0, int(140 * res), [0, 0, 0], [0, 1, 0], [0, 0, 1])
    p = SPart("foot", V0, F, weight=1.5, mat="iron")
    set_disp(p, 0.01 * fbm(V0, 0.4, 2, 151))

    def game():
        yg = np.r_[CAP[0] + 0.6, CAP[0] + 0.6, CAP[0] - 1.0, CAP[0] - 3.2, CAP[0] - 3.2]
        rg = np.r_[0, 4.7, 3.1, 2.7, 0]
        Vg, Fg, _, _ = lathe(yg, rg, rg, 12, [0, 0, 0], [0, 1, 0], [0, 0, 1])
        return Vg, Fg
    p.game = game
    return p


def build_pommel_ring(res):
    n = int(560 * res)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    path = PR_C + np.c_[PR_R * np.sin(a), PR_R * np.cos(a), np.zeros(n)]
    V0, F = L.tube(path, PR_B, n_around=int(80 * res), closed=True, up=[0, 0, 1])
    p = SPart("pommel_ring", V0, F, weight=1.9, mat="iron")
    set_disp(p, dimples(V0, F, 0.6, 1.4, 0.03, 0.08, 1.2, seed=161))

    def game():
        ag = np.linspace(0, 2 * np.pi, 28, endpoint=False)
        pg = PR_C + np.c_[PR_R * np.sin(ag), PR_R * np.cos(ag), np.zeros(28)]
        return L.tube(pg, PR_B, n_around=8, closed=True, up=[0, 0, 1])
    p.game = game
    return p


def colour_pommel_ring(p):
    P = p.V0
    rel = P - PR_C
    rc = np.hypot(rel[:, 0], rel[:, 1])
    outer = smoothstep(PR_R - 0.5, PR_R + 1.8, rc)
    inner_rub = smoothstep(PR_R - 0.8, PR_R - 1.9, rc) * smoothstep(-6, -9.5, rel[:, 1])   # where the thong rubs
    wear = 0.45 + 0.4 * outer + 0.3 * inner_rub
    iron_colour(p, wear, 162)


# ---------------------------------------------------------------- the charm: braided thong, knot, small bell
Y_WIRE = -199.2                 # the top of the small bell's loop (inside the thong's U-turn)
BELL2_TOP = -205.0              # crown of the small bell
BELL2_H = 20.0


def thong_paths():
    """Centre lines (mm) of the two runs of thong: the loop over the ring's bar (both ends in the knot) and the
    tail from the knot down through the small bell's loop and back up into the binding."""
    bar = PIVOT
    Rl = PR_B + 2.0 + 0.2
    ph = np.linspace(np.pi / 2, -np.pi / 2, 120)
    arc = np.c_[np.zeros_like(ph), bar[1] + Rl * np.cos(ph), Rl * np.sin(ph)]
    knot = np.array([0.0, -141.0, 0.0])
    def leg(zs):
        t = np.linspace(0, 1, 60)[:, None]
        P0 = np.array([0, bar[1], zs * Rl]); P3 = knot
        P1 = P0 + np.array([0, -3.0, 0]); P2 = P3 + np.array([0, 4.0, zs * 1.0])
        return (1 - t) ** 3 * P0 + 3 * (1 - t) ** 2 * t * P1 + 3 * (1 - t) * t ** 2 * P2 + t ** 3 * P3
    loop = np.r_[leg(1)[::-1], arc[1:-1], leg(-1)]
    # tail
    Ru = 2.8
    a = np.linspace(np.pi, 2 * np.pi, 90)
    u = np.c_[Ru * np.cos(a), Y_WIRE + Ru * np.sin(a), np.zeros_like(a)]       # from (-2.8) round the bottom to (+2.8)
    def line(P0, P1, n=60):
        t = np.linspace(0, 1, n)[:, None]; return P0 + (P1 - P0) * t
    yb = -189.0
    t_ = np.linspace(0, 1, 60)[1:, None]
    ease = np.c_[-2.05 * (3 * t_ ** 2 - 2 * t_ ** 3), -150.0 - 28.0 * t_, 0 * t_]
    down = np.r_[line(knot, np.array([0, -150.0, 0])), ease,
                 line(np.array([-2.05, -178.0, 0]), np.array([-2.05, -192.0, 0]))[1:],
                 line(np.array([-2.05, -192.0, 0]), np.array([-2.8, Y_WIRE + 1.5, 0]))[1:],
                 line(np.array([-2.8, Y_WIRE + 1.5, 0]), np.array([-2.8, Y_WIRE, 0]), 10)[1:]]
    up = np.r_[line(np.array([2.8, Y_WIRE, 0]), np.array([2.8, Y_WIRE + 1.5, 0]), 10)[1:],
               line(np.array([2.8, Y_WIRE + 1.5, 0]), np.array([2.05, -192.0, 0]))[1:],
               line(np.array([2.05, -192.0, 0]), np.array([2.05, yb + 2.0, 0]))[1:]]
    tail = np.r_[down, u[1:], up]
    return loop, tail, knot, yb


def braid(name, path, res, weight=2.4, step=0.15):
    """A round three-strand braid 4 mm thick along a centre line: three strands that wind round each other."""
    C, Ln = resample(path, step / res, smooth=int(6 * res) + 1)
    T, Nn, Bn = tube_frames(C, up=(1, 0, 0))
    s = np.linspace(0, Ln, len(C))
    Vs, Fs, info = [], [], []
    off = 0
    for k in range(3):
        psi = 2 * np.pi * s / 7.0 + 2 * np.pi * k / 3
        rad = 0.85 + 0.12 * np.cos(3 * psi)                  # strands pass over and under each other
        P = C + rad[:, None] * (np.cos(psi)[:, None] * Nn + np.sin(psi)[:, None] * Bn)
        V, F = L.tube(P, 1.18, n_around=int(22 * res) + 6, up=[1, 0, 0] if abs(T[0][2]) > 0.9 else [0, 0, 1])
        Vs.append(V); Fs.append(F + off); off += len(V)
        # outwardness: how much a point faces away from the thong's centre (the crevices between strands are dark)
        nP = len(P); na = (len(V) - 2) // nP
        cen = np.r_[np.repeat(C, na, 0), C[:1], C[-1:]]
        strand_c = np.r_[np.repeat(P, na, 0), P[:1], P[-1:]]
        outw = np.einsum("ij,ij->i", L.normalize(V - strand_c), L.normalize(strand_c - cen))
        info.append(outw)
    V0 = np.concatenate(Vs); F = np.concatenate(Fs)
    p = SPart(name, V0, F, weight=weight, mat="leather")
    p.prm = dict(outw=np.concatenate(info))
    set_disp(p, 0.03 * fbm(V0, 0.3, 2, 171))
    Cg, _ = resample(path, 3.5, smooth=1)
    p.game = lambda: L.tube(Cg, 2.0, n_around=8, up=[1, 0, 0])
    return p


def colour_thong(p, seed):
    P = p.V0; o = p.prm["outw"]
    c = LEATH * (1 + 0.1 * fbm(P, 1.5, 3, seed) + 0.05 * fbm(P, 0.3, 2, seed + 1))[:, None]
    c = mix(c, LEATH_HI, 0.65 * smoothstep(0.3, 0.95, o) * (0.6 + 0.4 * smoothstep(-0.3, 0.5, fbm(P, 2.0, 2, seed + 2))))
    c = mix(c, LEATH_DK * 0.8, 0.9 * smoothstep(0.1, -0.7, o))
    p.C = c


def build_knot(centre, res):
    t = np.linspace(0, 2 * np.pi, int(700 * res), endpoint=False)
    k = 1.05
    path = centre + k * np.c_[np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t), -np.sin(3 * t)]
    path[:, 1] = centre[1] + (path[:, 1] - centre[1]) * 0.85
    V0, F = L.tube(path, 1.9, n_around=int(40 * res) + 8, closed=True, up=[0, 0, 1])
    P = V0
    # three-strand look on the knot's thong: shallow twisted grooves
    T, Nn, Bn = tube_frames(np.r_[path, path[:1]])
    na = len(V0) // len(path)
    ang = np.tile(np.linspace(0, 2 * np.pi, na, endpoint=False), len(path))
    sv = np.repeat(np.linspace(0, 1, len(path), endpoint=False), na)
    tw = np.cos(3 * (ang - 2 * np.pi * sv * 9))
    p = SPart("knot", V0, F, weight=2.6, mat="leather")
    set_disp(p, 0.22 * tw + 0.03 * fbm(P, 0.3, 2, 181))
    p.prm = dict(outw=tw)
    p.game = lambda: L.ellipsoid(centre, [5.6, 5.0, 3.6], n=12)
    return p


def build_binding(yb, res):
    y0, y1 = yb - 2.6, yb + 2.6
    ys = np.linspace(y0, y1, int(120 * res) + 4)
    o = 0.65 * np.sqrt(np.clip(1 - ((ys - yb) / 2.6) ** 2, 0, 1)) ** 0.4
    y = np.r_[y0, ys, y1]
    rx = np.r_[0, 4.6 + o, 0]; rz = np.r_[0, 2.3 + o, 0]
    V0, F, row, th = lathe(y, rz, rx, int(200 * res), [0, 0, 0], [0, 1, 0], [0, 0, 1])
    lace = np.cos(2 * np.pi * (V0[:, 1] - y0) / 1.3 - th)          # three tight turns of a thin lace
    p = SPart("binding", V0, F, weight=2.6, mat="leather")
    set_disp(p, 0.15 * lace + 0.02 * fbm(V0, 0.3, 2, 191))
    p.prm = dict(outw=lace)

    def game():
        yg = np.array([y0, y0, yb - 1.5, yb + 1.5, y1, y1])
        rxg = np.array([0, 4.6, 5.25, 5.25, 4.6, 0]); rzg = np.array([0, 2.3, 2.95, 2.95, 2.3, 0])
        Vg, Fg, _, _ = lathe(yg, rzg, rxg, 12, [0, 0, 0], [0, 1, 0], [0, 0, 1])
        return Vg, Fg
    p.game = game
    return p


def small_bell_profile(n_out=260, n_in=200, n_cr=30):
    """The head bell's outline scaled to an 18 mm body under a 2 mm crown: outside from the crown down round the
    lip, then the inside back up (0.9 mm wall). h = mm down from the crown's top."""
    P, Z, _ = bell_profile_fn()
    k = 9.0 / 28.0
    o = (Z == 1) | (Z == 2)
    s, r = P[o, 0], P[o, 1]
    keep = s >= 0
    s, r = s[keep], r[keep]
    h_body = 2.0 + s / 75.0 * 18.0
    r_body = r * k
    rc = np.linspace(0, r_body[0], 40)
    h_crown = 2.0 * (rc / r_body[0]) ** 2
    ho = np.r_[h_crown, h_body[1:]]; ro = np.r_[rc, r_body[1:]]
    # resample outside
    d = np.r_[0, np.cumsum(np.hypot(np.diff(ho), np.diff(ro)))]
    dd = np.linspace(0, d[-1], n_out)
    ho2, ro2 = np.interp(dd, d, ho), np.interp(dd, d, ro)
    # inside: from the lip's inner edge back up, 0.9 mm inside the outer surface
    side = (ho2 > 2.0) & (ho2 < 19.2)
    hi_ = np.linspace(19.28, 2.9, n_in)
    ri_ = np.interp(hi_, ho2[side], ro2[side]) - 0.9
    ri_ = np.minimum(ri_, 7.05)
    rci = np.linspace(ri_[-1], 0, n_cr)[1:]
    hci = np.full_like(rci, 2.9)
    h = np.r_[ho2, hi_, hci]; r = np.r_[ro2, ri_, rci]
    zone = np.r_[np.where(ho2 < 2.0, 0, np.where(ho2 > 19.0, 2, 1)), np.full(n_in, 3), np.full(len(rci), 3)]
    return h, r, zone


def build_small_bell(res):
    h, r, zone = small_bell_profile(int(220 * res), int(150 * res))
    r[0] = 0.0; r[-1] = 0.0
    O = np.array([0.0, BELL2_TOP, 0.0])
    V0, F, row, th = lathe(h, r, r, int(180 * res), O, [0, -1, 0], [0, 0, 1])
    H, Rr, Zn = h[row], r[row], zone[row]
    hw = 2.0 + 45 / 75 * 18.0
    bead = np.where(Zn == 1, 0.45 * np.clip(1 - ((H - hw) / 0.38) ** 2, 0, 1) ** 0.55, 0.0)
    p = SPart("small_bell", V0, F, weight=2.8, mat="bronze")
    set_disp(p, bead + 0.012 * fbm(V0, 0.3, 2, 201))
    p.prm = dict(h=H, r=Rr, z=Zn, bead=bead, hw=hw)

    def game():
        hg, rg, zg = small_bell_profile(14, 6, 3)
        rg[0] = 0; rg[-1] = 0
        Vg, Fg, _, _ = lathe(hg, rg, rg, 16, O, [0, -1, 0], [0, 0, 1])
        return split_sharp(Vg, Fg, 60)
    p.game = game
    return p


def colour_small_bell(p):
    q = p.prm; P = p.V0; H, Zn = q["h"], q["z"]
    c = BRONZE * (1 + 0.08 * fbm(P, 2.0, 3, 211) + 0.05 * fbm(P, 0.5, 2, 212))[:, None]
    c = mix(c, BRONZE * np.array([0.52, 0.46, 0.42]), 0.6 * smoothstep(-0.2, 0.5, fbm(P, 2.5, 3, 215)))
    c = c * (1 - 0.3 * smoothstep(0.62, 0.8, vnoise(P, 0.15, 216)))[:, None]
    wear = np.maximum(np.where(Zn == 2, 0.9, 0.0), (q["bead"] / 0.45) ** 1.2)
    wear = np.maximum(wear, np.where(Zn == 1, 0.6 * np.exp(-((H - 5.6) / 1.6) ** 2), 0.0))
    wear = np.maximum(wear, np.where(Zn == 0, 0.35, 0.0))
    c = mix(c, BRONZE_HI, 0.85 * wear * (0.6 + 0.4 * smoothstep(-0.4, 0.4, fbm(P, 0.8, 2, 213))))
    foot = np.where(Zn == 1, np.exp(-((np.abs(H - q["hw"]) - 0.5) / 0.22) ** 2), 0.0)
    crown = np.where(Zn <= 1, np.exp(-np.abs(H - 2.0) / 0.5) * 0.7, 0.0)
    hol = np.maximum(foot, crown)
    c = c * (1 - 0.25 * hol)[:, None]
    c = mix(c, VERD * 0.9, 0.7 * hol * smoothstep(-0.1, 0.35, fbm(P, 0.6, 3, 214)))
    # inside: dark, a little bronze just inside the lip
    inside = Zn == 3
    depth = np.clip((19.3 - H) / 5.0, 0, 1)
    dark = mix(BRONZE * 0.5, np.array([22.0, 15.0, 9.0]), depth)
    c[inside] = dark[inside]
    p.C = c


def build_bell_loop(res):
    cy = Y_WIRE - 3.1
    n = int(220 * res)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    path = np.c_[np.zeros(n), cy + 3.1 * np.cos(a), 3.1 * np.sin(a)]
    V0, F = L.tube(path, 0.8, n_around=int(28 * res) + 6, closed=True, up=[1, 0, 0])
    p = SPart("bell_loop", V0, F, weight=2.5, mat="bronze")
    set_disp(p, 0.01 * fbm(V0, 0.3, 2, 221))
    ag = np.linspace(0, 2 * np.pi, 14, endpoint=False)
    pg = np.c_[np.zeros(14), cy + 3.1 * np.cos(ag), 3.1 * np.sin(ag)]
    p.game = lambda: L.tube(pg, 0.8, n_around=6, closed=True, up=[1, 0, 0])
    return p


def colour_bell_loop(p):
    P = p.V0
    top = smoothstep(Y_WIRE - 2.0, Y_WIRE + 0.6, P[:, 1])
    c = BRONZE * (1 + 0.07 * fbm(P, 0.8, 2, 231))[:, None]
    c = mix(c, BRONZE_HI, 0.7 * top)
    c = c * (1 - 0.3 * smoothstep(Y_WIRE - 4.5, Y_WIRE - 6.0, P[:, 1]))[:, None]
    p.C = c


def build_clapper(res):
    O = np.array([0.0, BELL2_TOP, 0.0])
    a = np.r_[2.6, 2.6, np.linspace(2.6, 15.6, 20), 15.6 + 1.6 - 1.6 * np.cos(np.linspace(0, np.pi, int(40 * res) + 6))]
    r = np.r_[0, 0.45, np.full(20, 0.45), 1.6 * np.sin(np.linspace(0, np.pi, int(40 * res) + 6))]
    r[2 + 20] = max(r[2 + 20], 0.45)
    r[-1] = 0
    V0, F, row, th = lathe(a, r, r, int(64 * res) + 8, O, [0, -1, 0], [0, 0, 1])
    p = SPart("clapper", V0, F, weight=0.8, mat="iron")
    set_disp(p, 0.01 * fbm(V0, 0.3, 2, 241))
    ag = np.r_[2.6, 2.6, 15.6, 15.6, 16.4, 17.2, 18.0, 18.8]
    rg = np.r_[0, 0.45, 0.45, 0.6, 1.4, 1.6, 1.1, 0]
    p.game = lambda: lathe(ag, rg, rg, 8, O, [0, -1, 0], [0, 0, 1])[:2]
    return p


# ---------------------------------------------------------------- creases where parts meet
def contact_shade(parts, reach=1.4, strength=0.42):
    trees = {}
    for q in parts:
        step = max(1, len(q.V) // 250000)
        trees[q.name] = (cKDTree(q.V[::step]), q.V.min(0) - 4, q.V.max(0) + 4)
    for p in parts:
        ao = np.ones(len(p.V))
        for q in parts:
            if q is p:
                continue
            tr, lo, hi = trees[q.name]
            inb = np.all((p.V >= lo) & (p.V <= hi), 1)
            if not inb.any():
                continue
            d, _ = tr.query(p.V[inb], distance_upper_bound=4 * reach)
            d = np.where(np.isfinite(d), d, 99)
            ao[inb] *= 1 - strength * np.exp(-(d / reach) ** 1.5)
        p.ao = ao
        p.C = p.C * ao[:, None]


# ---------------------------------------------------------------- bake and save
def finish(parts, groups, pivots, extra, t0):
    tot = sum(p.ntri for p in parts)
    print(f"  sculpt total {tot:,} triangles")
    for p in parts:
        p.Vd = p.V; p.V = p.V0                   # colour and surface are looked up on the un-raised surface
    GV, GF, GL = L.build_game(parts, log=lambda *a: None)
    GVs = GV.copy()
    for li, p in enumerate(parts):
        vi = np.unique(GF[GL == li])
        if len(vi):
            c = GV[vi].mean(0); GVs[vi] = c + (GV[vi] - c) * np.sqrt(p.weight)
    layout = L.uv_layout(GVs, GF, 1024)
    g = L.bake(parts, GV, GF, GL, 1024, layout=layout)
    print(f"  game {len(GF):,} triangles, texture coverage {g['coverage'] * 100:.0f}%")
    M = np.eye(3) * SCALE
    g2 = L.transform_game(g, M, np.zeros(3))
    names = [p.name for p in parts]
    taken = set(n for v in groups.values() if v for n in v)
    gidx = {k: [names.index(n) for n in (v if v else [n for n in names if n not in taken])] for k, v in groups.items()}
    piv = {k: np.asarray(v, float) * SCALE for k, v in pivots.items()}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, pivots=piv, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}
    info = dict(id=NAME, name=TITLE, group="blades", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(GF)), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info["pivots_m"] = {k: [round(float(x), 4) for x in v] for k, v in piv.items()}
    info.update(extra)
    if RES == 1:
        os.makedirs(kit.STATS, exist_ok=True)
        json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    per = {p.name: [int(p.ntri), int(p.game_tris)] for p in parts}
    json.dump(dict(info=info, parts=per), open(os.path.join(SCR, "build.json"), "w"), indent=1)
    Image.fromarray(g["color"]).save(os.path.join(SCR, "atlas_color.jpg"), quality=90)
    Image.fromarray(g["normal"]).save(os.path.join(SCR, "atlas_normal.jpg"), quality=90)
    print(json.dumps(per))
    print(str(info))
    return info


def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    res = RES
    parts = []
    print("building the head ...")
    bell = build_bell(res); parts.append(bell)
    block = build_block(res); parts.append(block)
    beak = build_beak(res); parts.append(beak)
    spike = build_spike(res); parts.append(spike)
    collar = build_collar(res); parts.append(collar)
    for sgn, nm in ((1, "block_rivet_front"), (-1, "block_rivet_back")):
        parts.append(dome(nm, [0, BLK["yc"], sgn * BLK["hz"]], [0, 0, sgn], 9.0, 2.5, res))
    print("building the haft and grip ...")
    parts.append(build_haft(res))
    lf = build_langet(1, res); lb = build_langet(-1, res); parts += [lf, lb]
    for lg, sgn in ((lf, 1), (lb, -1)):
        for k, dy in enumerate(LANGET_RIVETS):
            yy = LANGET_TOP - dy
            c = lg.place(np.array([0.0]), np.array([yy]), np.array([LANGET_T]))[0]
            parts.append(dome(f"{lg.name}_rivet{k + 1}", c, [0, 0, sgn], 7.0, 2.0, res, weight=2.2, game_nt=12))
    parts.append(build_leather(res))
    parts.append(ring_band("ring_upper", RING_UP[0], RING_UP[1], res))
    parts.append(ring_band("ring_lower", RING_LO[0], RING_LO[1], res))
    parts.append(build_cap(res)); parts.append(build_foot(res)); parts.append(build_pommel_ring(res))
    print("building the charm ...")
    loop, tail, knot_c, yb = thong_paths()
    parts.append(braid("thong_loop", loop, res)); parts.append(braid("thong_tail", tail, res))
    parts.append(build_knot(knot_c, res)); parts.append(build_binding(yb, res))
    parts.append(build_small_bell(res)); parts.append(build_bell_loop(res)); parts.append(build_clapper(res))
    for p in parts:
        print(f"  {p.name:24s} {p.ntri:>9,} triangles")
    print(f"  built in {time.time() - t0:.0f} s; colouring ...")
    for p in parts:
        n = p.name
        if n == "bell":
            colour_bell(p)
        elif n == "block":
            colour_block(p)
        elif n in ("beak", "spike"):
            colour_pointed(p, 55 if n == "beak" else 65)
        elif n == "collar":
            colour_collar(p)
        elif "rivet" in n:
            colour_dome(p, 300 + len(n))
        elif n == "haft":
            colour_haft(p)
        elif n.startswith("langet"):
            colour_langet(p)
        elif n == "leather":
            colour_leather(p)
        elif n.startswith("ring_"):
            colour_ring(p, 133 if "upper" in n else 137)
        elif n == "cap":
            colour_cap(p)
        elif n == "foot":
            iron_colour(p, np.full(len(p.V0), 0.35), 152)
        elif n == "pommel_ring":
            colour_pommel_ring(p)
        elif n.startswith("thong") or n in ("knot", "binding"):
            colour_thong(p, 250 + len(n))
            if n == "binding":
                p.C = p.C * 0.85
        elif n == "small_bell":
            colour_small_bell(p)
        elif n == "bell_loop":
            colour_bell_loop(p)
        elif n == "clapper":
            iron_colour(p, np.full(len(p.V0), 0.1), 242); p.C = p.C * 0.7
    contact_shade(parts)
    print(f"  coloured at {time.time() - t0:.0f} s")

    # ---- the numbers for the live effects and the manifest
    m = lambda v: [round(float(x) * SCALE, 4) for x in v]
    beak_tip = beak_centre(np.array([1.0]))[0]
    face_mid = np.array([BELL_X0 + 75.0, BLK["yc"], 0.0])           # the star's middle on the striking face
    head = [n.name for n in parts[:7]]
    charm = ["thong_loop", "thong_tail", "knot", "binding", "small_bell", "bell_loop", "clapper"]
    extra = dict(pic_view=dict(roll=-45),
                 blade_base=m(beak_tip), tip=m(face_mid),
                 blade_length_m=round(float(np.linalg.norm(face_mid - beak_tip)) * SCALE, 4),
                 blade_half_width_base_m=0.021,
                 grip_point=[0.0, 0.0, 0.0],
                 charm_pivot=m(PIVOT), charm_rest_direction=[0.0, -1.0, 0.0],
                 catalog_id="D2", owner=None, kind="war hammer", group_label="Hammers", described=True,
                 origin=("The middle of the leather grip, on the haft's centre line. The head is up (+Y); the bell's "
                         "striking face points +X and the beak -X; the langets face +Z and -Z. The charm (thong and "
                         "small bell) has its own origin on the pommel ring's lower bar, where the thong passes through. "
                         "On a hammer the effect's line runs through the head: blade_base is the beak's point, tip the "
                         "middle of the striking face, and blade_half_width_base_m is the bell's waist radius."),
                 size_note=("68 cm from the top spike's point to the bottom of the pommel ring (proposal), as described; "
                            "the small bell hangs 9.1 cm below the ring (thong 7 cm + bell 2 cm). "
                            "Head 19.7 cm from the beak's point to the bell's face; bell 7.5 cm long, "
                            "5.6 cm across the lip; haft 2.9 x 2.5 cm."))
    groups = {"blade": head, "charm": charm, "hilt": None}
    return finish(parts, groups, {"charm": PIVOT}, extra, t0)


if __name__ == "__main__":
    main()
