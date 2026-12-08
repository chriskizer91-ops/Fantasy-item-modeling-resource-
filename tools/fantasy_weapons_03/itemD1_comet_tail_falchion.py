"""D1 The Comet-Tail Falchion: built from a written description only (no picture).

The whole source is the section "D1. The Comet-Tail Falchion" of collections/fantasy-weapons/descriptions.md
(version 2 of the description, corrected after the first build). Every
shape below is drawn from its numbers; every colour is made by rules from its materials and colour codes, on all
sides (nothing is copied or mirrored from one side to the other). Units while building: centimetres, already in the
model's own frame: the middle of the grip is 0,0,0, the blade points up (+Y), the cutting edge faces +X, the front
face +Z.

How the words were turned into shapes (heights are above the top of the guard's block, which is 8.0 cm above the
grip's middle):
  blade     a flat wedge drawn from formulas. The spine is the line 1.9 cm left of the centre line, straight for
            44 cm; the edge starts 3.8 cm out and swells (a smooth quadratic) to 5.6 cm at 44 cm. From there the edge is
            one circular arc that keeps the same direction at 44 cm and ends at the point (60 cm up, 1.3 cm in from the
            spine line). With these numbers that circle is 31.9 cm in radius and the arc turns through 30 degrees. The clip is a parabola
            from the spine at 44 cm to the point, 4 mm inside the straight line at its middle, and is sharpened.
            Thickness: 6 mm at the spine at the guard, 4 mm at 44 cm, about 1.7 mm just before the point; the faces fall evenly from the
            spine to a 9 mm ground band, which falls more steeply to a 0.25 mm edge (the clip has the same band). The
            spine's corners are rounded by 0.4 mm. Groove: 7 mm wide, 1.2 mm deep (a shallow round-bottomed channel),
            its near side 8 mm from the spine, from 3 to 34 cm with round ends. Five round holes right through, on the
            middle of the width, at 50, 45.5, 42, 39.2 and 37 cm, 14, 11, 8.5, 6 and 4 mm across, each with a smooth
            1 mm rounded bevel on both faces; a 1.5 mm brass ring inlaid flush round the biggest, just outside its
            bevel. Two engraved tail lines (0.5 mm wide) on each face start 3 mm clear of the big hole's rim, curve
            down past the other holes on either side (a quarter sine, so they stay about 2 mm clear of every hole and
            bevel) and meet at 30 cm. A 9 mm eight-pointed star (outline and eight rays) is engraved at 1.5 cm on each
            face. The blade goes 4.5 mm down into the guard's slot.
  guard     one brass piece made from a distance field (so the arms grow out of the block with soft fillets): the
            block 4.4 x 2.2 x 2.7 cm (wider than the 3.8 cm blade, thicker than the ring under it) with 1.8 mm
            rounded corners and a slot 4.5 mm deep that the blade sits in; two arms of a rounded-rectangle section
            that leave the block's sides, centred front to back, with their tops level with the block's top, and taper
            from 1.4 x 1.0 cm to 0.9 x 0.7 cm, the right one curving 1.6 cm down, the left one 1.6 cm up (S-shape),
            each ending in a 1.2 cm ball, 12 cm end to end. An 8 mm star is engraved in the middle of each face of
            the block.
  grip      an oval barrel 10.4 cm long, 3.0 x 2.3 cm at the middle and 2.7 x 2.1 cm at the ends, covered in pebbled
            leather. The silver wire is real relief: a 1.2 mm two-strand twisted wire, 11 even turns rising to the
            right on the front, lying in a pressed groove and standing 0.5 mm proud.
  rings     two oval brass rings, 6 mm tall, 2 mm wider all round than the grip's ends, with a bead line round the
            middle and rounded edges.
  pommel    a round brass cup 1.2 cm tall, 2.6 cm across at the top flaring to 3.3 cm at the lip (wider than the
            3.0 cm crystal it holds), with four claws (front, back, edge side, back side)
            reaching 8 mm down the crystal's corners. The crystal is an eight-sided point: 3.0 cm across its corners
            at the lip, eight flat faces to a point 3.0 cm below, and a hidden 1.2 cm point upward inside the cup.
            Its faces are flat and its edges sharp, in the sculpt and in the game model.

How the colours were made (per sculpt point, by rules; each face gets its own noise, so front and back differ):
  steel     #9aa3ad with satin brush lines along the blade (in colour and as very shallow relief), darker patina
            patches and lighter rubbed areas; the ground band and the clip #c9d0d6, brighter and smoother, meeting the
            flat at a crisp line, the very edge brighter; the groove, the engraved lines (with a darker halo), the star
            and the bevels round the holes #5f6872; a forge-grey strip along the spine's corners; seven small nicks
            along the edge; 40 hair-thin slanted scratches on each face; a darker oily bloom for the first 4 cm, and a
            contact shadow at the guard.
  brass     #b8903c with a faint cast surface (small sparse pits), mottling and duller patches; #6e5222 in the
            engraving, the fillets and inside corners (found from the distance field), under the balls and on the
            block's underside; #e0c070 on the outer corners, the bead lines and the fronts of the balls; a few small
            dings on the guard, the rings and the cup.
  leather   #1f2a44 pebbled (the pebbles are relief; their crevices darker, their tops a touch lighter); paler and
            smoother #2c3a5c where the palm sits (the back of the grip, the spine side); darker against the rings and
            beside each turn of the wire.
  wire      #c8ccd2, darker in the twist and where it sinks into the leather.
  crystal   each of the eight faces one flat even tone, alternating #d6f1ff and #8cc4ea going round, with thin
            near-white #f2fbff lines on the corners between faces and a tint toward #5aa0d8 over the top 1.1 cm, with
            a faint cloudiness. The glow map: the same across each face, two thirds at the cup fading to one third at
            the point, none on brass.
  joins     a soft built-in shadow where blade meets guard, guard meets ring, ring meets grip, cup meets ring and
            cup meets crystal.
Texture share: the stretch near the guard (the star) and the comet stretch (27 to 53 cm) get about twice the texture
per centimetre of the plain middle of the blade, so the fine engraving stays crisp.
The sculpt keeps its painted colours on the smooth ("base") surface and its fine relief separately; the bake looks
colours up on the smooth surface and only accepts sculpt points facing the same way, so raised and engraved detail
keep their colour, and the two faces of the thin blade never borrow from each other.
Nodes: "blade" (the steel and the brass ring round the big hole) and "hilt" (guard, rings, grip, wire, cup, claws,
crystal). Nothing hangs.
"""
import os, sys, time, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree, Delaunay
import scipy.sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L

NAME, TITLE = "d1-the-comet-tail-falchion", "The Comet-Tail Falchion"
SCR = "/home/claude/work/fw03/d1-the-comet-tail-falchion"
DEBUG = os.environ.get("D1_DEBUG")

# ------------------------------------------------------------------ numbers from the description (cm)
GUARD_TOP = 8.0                          # top of the guard's block = blade base (grip 5.2 + ring 0.6 + block 2.2)
XOFF = -1.9                              # world x of the spine line (the blade's base is centred on the grip)
W0, WMAX, U_CLIP, U_TIP, TIPX, DIP = 3.8, 5.6, 44.0, 60.0, 1.3, 0.4
RA = ((WMAX - TIPX) ** 2 + (U_TIP - U_CLIP) ** 2) / (2 * (WMAX - TIPX))   # the edge's arc: 31.9 cm
U0 = -0.45                               # blade carries 4.5 mm down into the slot
EDGE_T, BAND = 0.025, 0.9                # full thickness at the very edge; ground band width
HOLES = [(50.0, 1.4), (45.5, 1.1), (42.0, 0.85), (39.2, 0.6), (37.0, 0.4)]   # (height, diameter)
BEVEL_W = 0.1
RING_IN, RING_OUT = 0.1, 0.25            # brass ring: from 1 mm to 2.5 mm outside the big hole's rim
FUL_X, FUL_R, FUL_U0, FUL_U1, FUL_D = 0.8 + 0.35, 0.35, 3.0, 34.0, 0.12
LINE_W, LINE_D = 0.025, 0.018            # engraved lines: half width, depth
TAIL_U0, TAIL_U1 = 30.0, 50.0
STAR_U, STAR_RO = 1.5, 0.45

GRIP_Y = 5.2                             # grip from -5.2 to 5.2
RING_H = 0.6
CUP_TOP, CUP_LIP = -5.8, -7.0
CRY_TIP, CRY_TOP, CRY_R = -10.0, -5.8, 1.5

HEX = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], float)
STEEL, STEEL_HI, STEEL_LO = HEX("#9aa3ad"), HEX("#c9d0d6"), HEX("#5f6872")
BRASS, BRASS_LO, BRASS_HI = HEX("#b8903c"), HEX("#6e5222"), HEX("#e0c070")
LEATHER, LEATHER_PALM = HEX("#1f2a44"), HEX("#2c3a5c")
WIRE = HEX("#c8ccd2")
CRY_MID, CRY_EDGE = HEX("#d6f1ff"), HEX("#5aa0d8")


def smoothstep(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    t = np.asarray(t, float)[..., None]
    return a * (1 - t) + b * t


# ------------------------------------------------------------------ noise (value noise, cellular noise)
def _hash(ix, iy, iz, seed):
    h = (ix * 374761393 + iy * 668265263 + iz * 1013904223 + seed * 1442695041) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    h = h ^ (h >> 16)
    return (h & 0xFFFF) / 65535.0


def vnoise(P, seed=0):
    P = np.asarray(P, float); i0 = np.floor(P).astype(np.int64); f = P - i0
    w = f * f * (3 - 2 * f); out = np.zeros(len(P))
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                h = _hash(i0[:, 0] + dx, i0[:, 1] + dy, i0[:, 2] + dz, seed)
                out += h * (w[:, 0] if dx else 1 - w[:, 0]) * (w[:, 1] if dy else 1 - w[:, 1]) * (w[:, 2] if dz else 1 - w[:, 2])
    return out


def fbm(P, octaves=4, seed=0):
    """About -0.5 .. 0.5."""
    s, a, tot = 0.0, 1.0, 0.0
    for k in range(octaves):
        s = s + a * vnoise(np.asarray(P) * (2 ** k), seed + 17 * k); tot += a; a *= 0.5
    return s / tot - 0.5


def worley(Q, seed=0):
    """Distances to the nearest and second nearest scattered point (2D, about one point per unit square)."""
    c = np.floor(Q).astype(np.int64); b1 = np.full(len(Q), 9.0); b2 = np.full(len(Q), 9.0)
    for ox in (-1, 0, 1):
        for oy in (-1, 0, 1):
            cx, cy = c[:, 0] + ox, c[:, 1] + oy
            fx = cx + 0.1 + 0.8 * _hash(cx, cy, np.zeros_like(cx), seed)
            fy = cy + 0.1 + 0.8 * _hash(cx, cy, np.ones_like(cx), seed)
            d = np.hypot(Q[:, 0] - fx, Q[:, 1] - fy)
            b2 = np.where(d < b1, b1, np.minimum(b2, d)); b1 = np.minimum(b1, d)
    return b1, b2


# ------------------------------------------------------------------ the blade's outline (local: X from the spine line, u above the guard)
def edge_x(u):
    uc = np.clip(np.asarray(u, float), 0, U_TIP)
    lo = W0 + (WMAX - W0) * (1 - (1 - uc / U_CLIP) ** 2)
    hi = (WMAX - RA) + np.sqrt(np.maximum(RA ** 2 - (uc - U_CLIP) ** 2, 0))
    return np.where(uc <= U_CLIP, lo, hi)


def spine_x(u):
    s = np.clip((np.asarray(u, float) - U_CLIP) / (U_TIP - U_CLIP), 0, 1)
    return TIPX * s + 4 * DIP * s * (1 - s)


def mid_x(u):
    return (spine_x(u) + edge_x(u)) / 2


def T_full(u):          # spine thickness
    return np.interp(u, [-1, 0, 44, 58, 60], [0.6, 0.6, 0.4, 0.2, 0.1])


HC = [(float(mid_x(u)), u, d / 2) for u, d in HOLES]      # hole centres (X, u) and radii


def tail_offset(u):
    t = np.clip((np.asarray(u, float) - TAIL_U0) / (TAIL_U1 - TAIL_U0), 0, 1)
    return (HC[0][2] + 0.3 + LINE_W) * np.sin(np.pi / 2 * t)


def star_segments(cx, cy, Ro, Ri):
    ang = np.pi / 2 + np.arange(16) * np.pi / 8
    rr = np.where(np.arange(16) % 2 == 0, Ro, Ri)
    P = np.c_[cx + rr * np.cos(ang), cy + rr * np.sin(ang)]
    segs = [(P[i], P[(i + 1) % 16]) for i in range(16)] + [(np.array([cx, cy]), P[2 * k]) for k in range(8)]
    return segs


def seg_dist(px, py, segs):
    d = np.full(len(px), 9.0)
    for a, b in segs:
        ab = b - a; t = np.clip(((px - a[0]) * ab[0] + (py - a[1]) * ab[1]) / (ab @ ab), 0, 1)
        d = np.minimum(d, np.hypot(px - a[0] - t * ab[0], py - a[1] - t * ab[1]))
    return d


STAR_SEGS = star_segments(float(mid_x(STAR_U)), STAR_U, STAR_RO, STAR_RO * 0.45)

_ue = np.linspace(U0, U_TIP, 30000); KD_E = cKDTree(np.c_[edge_x(_ue), _ue])
_uc = np.linspace(U_CLIP, U_TIP, 8000); KD_C = cKDTree(np.c_[spine_x(_uc), _uc])
_us = np.linspace(U0, U_CLIP, 22000); KD_S = cKDTree(np.c_[np.zeros_like(_us), _us])
_ut = np.linspace(TAIL_U0, TAIL_U1, 8000)
KD_T = cKDTree(np.r_[np.c_[mid_x(_ut) - tail_offset(_ut), _ut], np.c_[mid_x(_ut) + tail_offset(_ut), _ut]])


def blade_inside(X, u, margin=0.0):
    ok = (u >= U0 + margin) & (u <= U_TIP) & (X > spine_x(u) + margin) & (X < edge_x(u) - margin)
    for hx, hu, r in HC:
        ok &= np.hypot(X - hx, u - hu) > r + margin
    return ok


def blade_fields(X, u):
    """Everything the blade's shape and paint need at points (X, u)."""
    f = {}
    P2 = np.c_[X, u]
    f["de"] = KD_E.query(P2)[0]; f["dc"] = KD_C.query(P2)[0]; f["ds"] = KD_S.query(P2)[0]
    T = T_full(u); TB = 0.35 * T; W = edge_x(u)
    k = (T - TB) / np.maximum(W - BAND, 0.3)
    es = np.where(f["de"] < BAND, EDGE_T + (TB - EDGE_T) * f["de"] / BAND, TB + k * (f["de"] - BAND))
    cs = smoothstep(U_CLIP, U_CLIP + 2.5, u); f["cs"] = cs
    tc = T * (1 - cs) + EDGE_T * cs
    cl = np.where(f["dc"] < BAND, tc + (T - tc) * f["dc"] / BAND, T)
    th = np.minimum(np.minimum(es, cl), T)
    h = th / 2
    # the spine's corners rounded by 0.4 mm
    rc = 0.04; ds = f["ds"]
    h = h - (1 - cs) * np.where(ds < rc, rc * (1 - np.sqrt(np.clip(1 - (1 - ds / rc) ** 2, 0, 1))), 0)
    # holes: distance to the nearest rim, and the smooth bevel
    dr = np.full(len(X), 9.0); hid = np.zeros(len(X), int)
    for i, (hx, hu, r) in enumerate(HC):
        d = np.hypot(X - hx, u - hu) - r
        hid = np.where(d < dr, i, hid); dr = np.minimum(dr, d)
    f["dr"], f["hid"] = dr, hid
    b = np.minimum(0.05, 0.4 * h)
    t = np.clip(dr / BEVEL_W, 0, 1)
    f["bevel"] = (dr < BEVEL_W)
    h = h - np.where(dr < BEVEL_W, b * (1 - np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1))), 0)
    f["h"] = np.maximum(h, EDGE_T / 2)
    f["band"] = (f["de"] < BAND) | ((f["dc"] < BAND) & (cs > 0.5))
    # groove (fuller): a capsule, round-bottomed
    uu = np.clip(u, FUL_U0 + FUL_R, FUL_U1 - FUL_R)
    q = np.hypot(X - FUL_X, u - uu); f["fq"] = q
    Rf = (FUL_R ** 2 + FUL_D ** 2) / (2 * FUL_D)
    f["fd"] = np.clip(np.sqrt(np.maximum(Rf ** 2 - q ** 2, 0)) - (Rf - FUL_D), 0, None) * (q < FUL_R)
    # engraved tail lines and star
    f["lq"] = KD_T.query(P2)[0]
    near = np.hypot(X - float(mid_x(STAR_U)), u - STAR_U) < 0.7
    sq = np.full(len(X), 9.0)
    if near.any():
        sq[near] = seg_dist(X[near], u[near], STAR_SEGS)
    f["sq"] = sq
    eng = np.maximum(LINE_D * np.clip(1 - (f["lq"] / LINE_W) ** 2, 0, 1),
                     0.015 * np.clip(1 - (sq / 0.02) ** 2, 0, 1))
    f["eng"] = eng
    # brass ring round the big hole (flush), with hairline seams
    d0 = np.hypot(X - HC[0][0], u - HC[0][1]) - HC[0][2]
    f["ring"] = (d0 > RING_IN) & (d0 < RING_OUT); f["d0"] = d0
    seam = np.minimum(np.abs(d0 - RING_IN), np.abs(d0 - RING_OUT))
    f["seam"] = np.clip(1 - seam / 0.012, 0, 1)
    f["detail"] = f["fd"] + eng + 0.004 * f["seam"]
    return f


def blade_points(g, gf, lsp, bsp, fine=True, game=False):
    """Points for the blade's triangulation: boundary loops (outline, holes), crease lines, a grid, and a finer grid
    round the engraving and the holes. Returns P (N,2), loops (list of index arrays), n_loop_points."""
    rng = np.random.default_rng(3)
    loops, pts = [], []
    # outline: bottom (hidden), spine, clip, edge
    bottom = np.c_[np.linspace(W0, 0, max(4, int(W0 / bsp)) + 1)[:-1], np.full(max(4, int(W0 / bsp)), U0)]
    us = np.arange(U0, U_CLIP, bsp); spine = np.c_[np.zeros_like(us), us]
    # clip and edge sampled by arc length (finer near the point)
    uc = np.linspace(U_CLIP, U_TIP, 4000); cpts = np.c_[spine_x(uc), uc]
    sl = np.r_[0, np.cumsum(np.hypot(*np.diff(cpts, axis=0).T))]
    tip_sp = bsp * (0.35 if game else 1.0)
    cl = np.interp(np.arange(0, sl[-1], bsp), sl, np.arange(len(uc)))
    clip = np.c_[np.interp(cl, np.arange(len(uc)), cpts[:, 0]), np.interp(cl, np.arange(len(uc)), cpts[:, 1])]
    ue = np.linspace(U_TIP, U0, 12000); epts = np.c_[edge_x(ue), ue]
    el = np.r_[0, np.cumsum(np.hypot(*np.diff(epts, axis=0).T))]
    if game:   # finer near the point and along the curve
        s_list = [0.0]
        while s_list[-1] < el[-1]:
            uu = np.interp(s_list[-1], el, ue)
            s_list.append(s_list[-1] + (tip_sp if uu > 57 else (bsp * 0.7 if uu > U_CLIP else bsp)))
        es = np.array(s_list[:-1])
    else:
        es = np.arange(0, el[-1], bsp)
    ei = np.interp(es, el, np.arange(len(ue)))
    edge = np.c_[np.interp(ei, np.arange(len(ue)), epts[:, 0]), np.interp(ei, np.arange(len(ue)), epts[:, 1])]
    outline = np.r_[bottom, spine, clip, edge]          # edge starts exactly at the point
    # drop near-duplicates at the joins
    keep = np.r_[True, np.hypot(*np.diff(outline, axis=0).T) > bsp * 0.3]
    outline = outline[keep]
    loops.append(outline)
    for i, (hx, hu, r) in enumerate(HC):
        if game:
            n = [40, 32, 26, 22, 16][i]
        else:
            n = max(64, int(2 * np.pi * r / (bsp * 0.5)))
        a = np.linspace(0, 2 * np.pi, n, endpoint=False)
        loops.append(np.c_[hx + r * np.cos(a), hu + r * np.sin(a)])
    P_loops = np.concatenate(loops)
    # crease lines: ground band line (offset of the edge), clip band line, spine corner line, groove rim
    lines = []
    if True:
        ue2 = np.linspace(U0, U_TIP - 0.3, 20000); E2 = np.c_[edge_x(ue2), ue2]
        t = np.gradient(E2, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True)
        n_in = np.c_[-t[:, 1], t[:, 0]]
        n_in = np.where(n_in[:, :1] > 0, -n_in, n_in)      # inward = toward -X (the blade lies left of its edge)
        B = E2 + n_in * BAND
        bl = np.r_[0, np.cumsum(np.hypot(*np.diff(B, axis=0).T))]
        bi = np.interp(np.arange(0, bl[-1], lsp), bl, np.arange(len(B)))
        lines.append(np.c_[np.interp(bi, np.arange(len(B)), B[:, 0]), np.interp(bi, np.arange(len(B)), B[:, 1])])
        uc2 = np.linspace(U_CLIP + 0.3, U_TIP - 0.3, 6000); C2 = np.c_[spine_x(uc2), uc2]
        t = np.gradient(C2, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True)
        n_in = np.c_[t[:, 1], -t[:, 0]]; n_in = np.where(n_in[:, :1] < 0, -n_in, n_in)
        Cb = C2 + n_in * BAND
        cl2 = np.r_[0, np.cumsum(np.hypot(*np.diff(Cb, axis=0).T))]
        ci = np.interp(np.arange(0, cl2[-1], lsp), cl2, np.arange(len(Cb)))
        lines.append(np.c_[np.interp(ci, np.arange(len(Cb)), Cb[:, 0]), np.interp(ci, np.arange(len(Cb)), Cb[:, 1])])
        if not game:
            us3 = np.arange(U0, U_CLIP, lsp); lines.append(np.c_[np.full_like(us3, 0.04), us3])
            # groove rim (capsule outline)
            a = np.arange(0, 2 * np.pi * FUL_R, lsp) / FUL_R
            uu = np.arange(FUL_U0 + FUL_R, FUL_U1 - FUL_R, lsp)
            cap = np.r_[np.c_[FUL_X - FUL_R + 0 * uu, uu], np.c_[FUL_X + FUL_R + 0 * uu, uu],
                        np.c_[FUL_X + FUL_R * np.cos(a[a <= np.pi]), FUL_U1 - FUL_R + FUL_R * np.sin(a[a <= np.pi])],
                        np.c_[FUL_X + FUL_R * np.cos(a[a > np.pi]), FUL_U0 + FUL_R + FUL_R * np.sin(a[a > np.pi])]]
            lines.append(cap)
            # bevel's outer line round each hole, ring rims
            for i, (hx, hu, r) in enumerate(HC):
                for rr_ in ([r + BEVEL_W] + ([r + RING_IN, r + RING_OUT] if i == 0 else [])):
                    n = int(2 * np.pi * rr_ / (lsp * 0.7)); a = np.linspace(0, 2 * np.pi, n, endpoint=False)
                    lines.append(np.c_[hx + rr_ * np.cos(a), hu + rr_ * np.sin(a)])
        else:
            for f_ in (0.5,):              # one long line between spine and band line
                uu = np.arange(0.4, U_CLIP + 6, g * 1.2)
                xs = spine_x(uu) + f_ * (edge_x(uu) - BAND - spine_x(uu))
                lines.append(np.c_[xs, uu])
            for (hx, hu, r) in HC:        # a ring round each hole where its bevel ends
                n = 12 if r < 0.5 else 16; a = np.linspace(0, 2 * np.pi, n, endpoint=False)
                lines.append(np.c_[hx + (r + 0.18) * np.cos(a), hu + (r + 0.18) * np.sin(a)])
    P_lines = np.concatenate(lines)
    P_lines = P_lines[blade_inside(P_lines[:, 0], P_lines[:, 1], margin=bsp * 0.4)]
    # grid
    xs = np.arange(-0.1, WMAX + 0.1, g); us_ = np.arange(U0, U_TIP, g)
    GX, GU = np.meshgrid(xs, us_); G = np.c_[GX.ravel(), GU.ravel()]
    G = G + rng.uniform(-0.04, 0.04, G.shape) * g
    G = G[blade_inside(G[:, 0], G[:, 1], margin=g * 0.5)]
    if fine:
        # finer grid round the engraving, the holes and the ring
        zone_f = lambda Q: ((KD_T.query(Q)[0] < 0.07) | (np.hypot(Q[:, 0] - float(mid_x(STAR_U)), Q[:, 1] - STAR_U) < 0.6)
                            | np.any([np.hypot(Q[:, 0] - hx, Q[:, 1] - hu) < r + (0.32 if i == 0 else 0.16)
                                      for i, (hx, hu, r) in enumerate(HC)], axis=0))
        G = G[~zone_f(G)]
        bx = []
        for (x0, x1, u0_, u1_) in [(float(mid_x(STAR_U)) - 0.6, float(mid_x(STAR_U)) + 0.6, STAR_U - 0.6, STAR_U + 0.6),
                                   (1.2, 4.6, TAIL_U0 - 0.2, TAIL_U1 + 1.2)]:
            fx, fu = np.meshgrid(np.arange(x0, x1, gf), np.arange(u0_, u1_, gf))
            Fq = np.c_[fx.ravel(), fu.ravel()]; Fq = Fq + rng.uniform(-0.04, 0.04, Fq.shape) * gf
            bx.append(Fq[zone_f(Fq)])
        Fp = np.concatenate(bx)
        Fp = Fp[blade_inside(Fp[:, 0], Fp[:, 1], margin=gf * 0.5)]
        G = np.r_[G, Fp]
    # keep grid points away from loops and lines
    kd_sp = cKDTree(np.r_[P_loops, P_lines])
    if fine:
        nG = len(G) - len(Fp)
        d, _ = kd_sp.query(G)
        thr = np.r_[np.full(nG, 0.45 * g), np.full(len(Fp), 0.45 * gf)]
        G = G[d > thr]
    else:
        d, _ = kd_sp.query(G); G = G[d > 0.45 * g]
    # lines must not sit on loops
    d2, _ = cKDTree(P_loops).query(P_lines); P_lines = P_lines[d2 > bsp * 0.4]
    P = np.r_[P_loops, P_lines, G]
    idx, o = [], 0
    for lp in loops:
        idx.append(np.arange(o, o + len(lp))); o += len(lp)
    return P, idx


def triangulate(P):
    T = Delaunay(P).simplices
    c = P[T].mean(1)
    ok = blade_inside(c[:, 0], c[:, 1])
    T = T[ok]
    a = P[T[:, 1]] - P[T[:, 0]]; b = P[T[:, 2]] - P[T[:, 0]]
    cr = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]
    T = np.where((cr < 0)[:, None], T[:, [0, 2, 1]], T)
    return T[np.abs(cr) > 1e-12]


def blade_mesh(P, T, loops, h_base, h_det, rows=(6, 3, 4), h_det_back=None):
    """Front (z = +h), back (z = -h) and walls round each loop (outline: rows[0] at the spine, holes rows[2]).
    h_det_back: the back face's own fine relief (defaults to the front's)."""
    n = len(P)
    hdb = h_det if h_det_back is None else h_det_back
    Vb = np.r_[np.c_[P, h_base], np.c_[P, -h_base]]
    Vd = np.r_[np.c_[P, h_det], np.c_[P, -hdb]]
    face = np.r_[np.ones(n), -np.ones(n)]
    F = [T, T[:, [0, 2, 1]] + n]
    wallV, wallF = [], []
    off = 2 * n
    for li, lp in enumerate(loops):
        nr = rows[0] if li == 0 else rows[2]
        ts = np.linspace(1, -1, nr)
        Q = P[lp]; hh = h_base[lp]
        W = np.concatenate([np.c_[Q, hh * t] for t in ts])            # row-major: row r, point i
        m = len(lp); ids = np.arange(nr * m).reshape(nr, m) + off
        a = ids[:-1]; b = np.roll(ids[:-1], -1, 1); c = ids[1:]; d = np.roll(ids[1:], -1, 1)
        Fw = np.r_[np.c_[a.ravel(), c.ravel(), b.ravel()], np.c_[b.ravel(), c.ravel(), d.ravel()]]
        wallV.append(W); wallF.append(Fw); off += len(W)
    WV = np.concatenate(wallV)
    Vb = np.r_[Vb, WV]; Vd = np.r_[Vd, WV]; face = np.r_[face, np.zeros(len(WV))]
    out = []
    for Fw in wallF:
        cen = Vb[Fw].mean(1); fn = np.cross(Vb[Fw[:, 1]] - Vb[Fw[:, 0]], Vb[Fw[:, 2]] - Vb[Fw[:, 0]])
        nn = fn[:, :2] / np.maximum(np.linalg.norm(fn[:, :2], axis=1, keepdims=True), 1e-12)
        probe = cen[:, :2] + nn * 0.005
        bad = blade_inside(probe[:, 0], probe[:, 1]).mean() > 0.5
        out.append(Fw[:, [0, 2, 1]] if bad else Fw)
    F = np.concatenate(F + out)
    return Vb, Vd, F, face


FORGE = HEX("#6f767f")                   # darker forge-grey along the spine's corners (a choice)
NICKS = [(7.5, 0.07), (13.2, 0.05), (21.8, 0.09), (26.4, 0.06), (33.1, 0.08), (40.6, 0.05), (47.3, 0.07)]


def blade_colour(X, u, face, f, seed):
    """Colour and this face's fine relief (cm, pushed into the surface) for points of the blade."""
    n = len(X)
    on = (face != 0)
    C = np.tile(STEEL, (n, 1))
    # satin brush lines along the blade (colour and relief), a soft mottle
    brush = fbm(np.c_[X * 22, u * 0.35, np.full(n, seed * 3.1)], 3, 11 + seed)
    hair = fbm(np.c_[X * 70, u * 0.9, np.full(n, seed * 2.9)], 2, 13 + seed)
    mott = fbm(np.c_[X * 1.6, u * 0.35, np.full(n, seed * 1.7)], 4, 31 + seed)
    C = C * (1 + 0.11 * brush + 0.05 * hair + 0.05 * mott)[:, None]
    # irregular darker patina patches and lighter rubbed areas (about +-12 %)
    pn = fbm(np.c_[X * 0.9, u * 0.22, np.full(n, seed * 0.7 + 4)], 4, 41 + seed)
    rb = fbm(np.c_[X * 0.7, u * 0.17, np.full(n, seed * 1.3 + 9)], 4, 47 + seed)
    patch = smoothstep(0.02, 0.2, pn) * (0.6 + 0.4 * vnoise(np.c_[X * 6, u * 2, np.full(n, seed * 1.0)], 43 + seed))
    rub = smoothstep(0.05, 0.22, rb)
    C = C * (1 - 0.13 * patch + 0.11 * rub)[:, None]
    C = mix(C, C * np.array([0.97, 0.98, 1.03]), 0.6 * patch)
    relief = 0.0011 * brush + 0.0004 * hair
    # ground band and clip: clearly brighter and smoother, crisp line
    bandt = np.maximum(np.clip((BAND - f["de"]) / 0.012 + 0.5, 0, 1),
                       np.clip((BAND - f["dc"]) / 0.012 + 0.5, 0, 1) * smoothstep(0.3, 0.7, f["cs"]))
    streak = fbm(np.c_[u * 40 + f["de"] * 3, X * 2, np.full(n, seed * 2.3)], 3, 51 + seed)
    hi = STEEL_HI * (1 + 0.05 * streak + 0.03 * mott + 0.04 * rub - 0.04 * patch)[:, None]
    C = mix(C, hi, bandt)
    relief = relief * (1 - 0.75 * bandt) + 0.0003 * streak * bandt
    edge_glint = np.clip(1 - np.minimum(f["de"], np.where(f["cs"] > 0.5, f["dc"], 9)) / 0.05, 0, 1)
    C = C * (1 + 0.08 * edge_glint)[:, None]
    # a few fine nicks along the edge (the same nicks seen from both faces)
    for un, rn in NICKS:
        d = np.hypot(X - float(edge_x(un)), u - un)
        k = np.clip(1 - d / rn, 0, 1)
        rim = np.clip(1 - np.abs(d - rn) / 0.02, 0, 1) * (d > rn * 0.7)
        C = C * (1 - 0.35 * k ** 0.7 + 0.12 * rim)[:, None]
        relief = relief + 0.006 * k ** 1.5
    # hair-thin scratches at a slight slant
    rs = np.random.default_rng(100 + seed)
    for _ in range(40):
        u0_ = rs.uniform(1, 56); x0_ = rs.uniform(0.3, float(edge_x(u0_)) - 0.3)
        ln = rs.uniform(1.0, 7.0); ang = np.radians(rs.choice([-1, 1]) * rs.uniform(4, 14))
        a = np.array([x0_, u0_]); b = a + ln * np.array([np.sin(ang), np.cos(ang)])
        sel = (u > u0_ - 0.5) & (u < u0_ + ln + 0.5)
        if not sel.any():
            continue
        d = seg_dist(X[sel], u[sel], [(a, b)])
        k = np.clip(1 - d / 0.02, 0, 1) * rs.uniform(0.3, 0.6)
        C[sel] = C[sel] * (1 + 0.25 * k)[:, None]
        relief[sel] += 0.0006 * k
    # forge-grey strip along the spine's corners (straight part of the back)
    fg = (1 - smoothstep(0.06, 0.16, f["ds"])) * (1 - f["cs"])
    fgc = FORGE * (1 + 0.1 * brush + 0.08 * mott)[:, None]
    C = mix(C, fgc, 0.75 * fg)
    # the oily bloom over the first 4 cm (stronger), and the soft shadow where the blade enters the guard
    bl = (1 - smoothstep(1.0, 4.2 + 0.9 * fbm(np.c_[X * 1.5, u, np.full(n, seed)], 3, 71), u)) * (0.55 + 0.9 * vnoise(np.c_[X * 3, u * 2, np.full(n, seed * 5.0)], 81 + seed))
    bl = np.clip(bl, 0, 1)
    C = C * (1 - 0.26 * bl)[:, None]
    C = mix(C, C * np.array([0.9, 0.93, 1.02]), 0.6 * bl)
    C = C * (1 - 0.5 * (1 - smoothstep(0.0, 0.5, u)) ** 1.5)[:, None]
    # groove, engraving and the surrounds of the holes: clearly darker
    groove_t = np.clip(f["fd"] / FUL_D * 2.0, 0, 1) * on
    C = mix(C, STEEL_LO * (1 + 0.08 * brush + 0.06 * mott)[:, None], 0.92 * groove_t)
    rim_hi = np.clip(1 - np.abs(f["fq"] - FUL_R) / 0.012, 0, 1) * (u > FUL_U0) * (u < FUL_U1) * on
    C = C * (1 + 0.12 * rim_hi)[:, None]
    eng_t = np.clip(f["eng"] / 0.01, 0, 1) * on
    halo = np.clip(1 - np.minimum(f["lq"], f["sq"]) / 0.06, 0, 1) * on
    C = C * (1 - 0.12 * halo)[:, None]
    C = mix(C, STEEL_LO * 0.7, eng_t)
    holet = np.clip(1 - (f["dr"] - BEVEL_W) / 0.12, 0, 1) * on
    C = mix(C, STEEL_LO * 0.92, 0.95 * np.clip(holet, 0, 1))
    C = mix(C, STEEL_LO * 0.75, (face == 0) * (f["dr"] < 0.002))       # inside the holes' walls
    # the brass ring (pitted, worn)
    pits = smoothstep(0.78, 0.9, vnoise(np.c_[X * 18, u * 18, np.full(n, seed * 3.0)], 93 + seed))
    ringc = BRASS * (1 + 0.1 * mott + 0.06 * brush)[:, None]
    ringc = mix(ringc, BRASS_HI, np.clip(0.3 + 0.9 * fbm(np.c_[X * 14, u * 14, np.full(n, seed * 1.0)], 3, 91), 0, 0.75))
    ringc = mix(ringc, BRASS_LO, 0.6 * pits)
    C = np.where((f["ring"] & on)[:, None], ringc, C)
    C = mix(C, BRASS_LO * 0.6, f["seam"] * on)
    return np.clip(C, 0, 255), relief * on


# ------------------------------------------------------------------ guard (distance field + marching cubes)
GB_C, GB_H, GB_R = np.array([0.0, (GUARD_TOP + 5.8) / 2, 0.0]), np.array([2.2, 1.1, 1.35]), 0.18   # 4.4 x 2.2 x 2.7 cm
ARM_X0, ARM_X1, ARM_DROP = 2.2, 5.4, 1.6          # arms leave the block's sides; ball centres 5.4 cm out (12 cm overall)
ARM_Y0 = GUARD_TOP - 0.7              # arm's centre line where it leaves the block (its top level with the block's)


def arm_path(side):
    xs = np.linspace(ARM_X0 - 0.45, ARM_X1, 4000)
    s = np.clip((xs - ARM_X0) / (ARM_X1 - ARM_X0), 0, 1)
    ys = ARM_Y0 - side * ARM_DROP * s ** 2
    P = np.c_[side * xs, ys]
    t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True)
    H = 1.4 - 0.5 * s; Th = 1.0 - 0.3 * s
    return P, t, H, Th


ARMS = {sd: arm_path(sd) for sd in (1, -1)}
ARM_KD = {sd: cKDTree(ARMS[sd][0]) for sd in (1, -1)}


def sdf_box(P):
    q = np.abs(P - GB_C) - (GB_H - GB_R)
    return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - GB_R


def arm_2d(Q, sd):
    P, t, H, Th = ARMS[sd]
    _, j = ARM_KD[sd].query(Q)
    c = P[j]; tt = t[j]; nrm = np.c_[-tt[:, 1], tt[:, 0]]
    rel = Q - c
    qn = (rel * nrm).sum(1); al = (rel * tt).sum(1)
    cap = np.where(j == len(P) - 1, al, np.where(j == 0, -al, -9.0))
    return qn, cap, H[j] / 2, Th[j] / 2


def sdf_arm(qn, cap, a, b, z, p=5.0):
    nrm = (np.abs(qn / a) ** p + np.abs(z / b) ** p) ** (1 / p)
    d = (nrm - 1) * np.minimum(a, b)
    return np.maximum(d, cap)


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def ball_c(sd):
    P = ARMS[sd][0]
    return np.array([P[-1, 0], P[-1, 1], 0.0])


def sdf_guard(P):
    d = sdf_box(P)
    for sd in (1, -1):
        qn, cap, a, b = arm_2d(P[:, :2], sd)
        da = sdf_arm(qn, cap, a, b, P[:, 2])
        db = np.linalg.norm(P - ball_c(sd), axis=1) - 0.6
        d = smin(d, smin(da, db, 0.08), 0.2)
    return d


def guard_mesh(step):
    from skimage.measure import marching_cubes
    o = 0.3137 * step          # grid shifted off the block's faces (faces lying exactly on grid planes break apart)
    x = np.arange(-6.15 + o, 6.15 + step, step); y = np.arange(4.9 + o, 9.7 + step, step); z = np.arange(-1.45 - o, 1.45 + step, step)
    XX, YY = np.meshgrid(x, y, indexing="ij"); Q = np.c_[XX.ravel(), YY.ravel()]
    vol = np.empty((len(x), len(y), len(z)), np.float32)
    arms2 = {sd: arm_2d(Q, sd) for sd in (1, -1)}
    for k, zz in enumerate(z):
        P = np.c_[Q, np.full(len(Q), zz)]
        d = sdf_box(P)
        for sd in (1, -1):
            qn, cap, a, b = arms2[sd]
            da = sdf_arm(qn, cap, a, b, np.full(len(Q), zz))
            db = np.linalg.norm(P - ball_c(sd), axis=1) - 0.6
            d = smin(d, smin(da, db, 0.08), 0.2)
        vol[:, :, k] = d.reshape(len(x), len(y))
    V, F, _, _ = marching_cubes(vol, 0.0, spacing=(step, step, step))
    V = V + np.array([x[0], y[0], z[0]])
    F = F.astype(np.int64)
    vol_s = np.einsum("ij,ij->i", V[F[:, 0]], np.cross(V[F[:, 1]], V[F[:, 2]])).sum()
    if vol_s < 0:
        F = F[:, [0, 2, 1]]
    return V, F


GSTAR_C = (0.0, GB_C[1])
GSTAR = star_segments(GSTAR_C[0], GSTAR_C[1], 0.4, 0.4 * 0.45)


FACE_Z = GB_H[2] - 0.08                  # points with |z| above this are on the block's front or back face


def brass_finish(P, N, convex, cav, seed, dings=0):
    """Brass from rules: #b8903c with a gentle mottle and duller patches, a faint cast surface with small pits,
    #6e5222 in hollows (cav 0..1), #e0c070 worn on corners (convex 0..1), and a few small dings.
    Returns colours and the fine relief (cm, pushed into the surface)."""
    n = len(P)
    mott = fbm(P * 3.0, 4, seed); fine = fbm(P * 22.0, 2, seed + 1)
    C = BRASS * (1 + 0.18 * mott + 0.07 * fine)[:, None]
    pat = np.clip(-fbm(P * 1.2 + 3.0, 3, seed + 2) * 2.6, 0, 1)
    C = mix(C, BRASS_LO * 1.2, 0.5 * pat)
    cast = fbm(P * 9.0, 3, seed + 3)
    pits = smoothstep(0.86, 0.95, vnoise(P * 17.0, seed + 4)) * smoothstep(0.35, 0.7, vnoise(P * 3.0, seed + 5))
    relief = 0.0012 * (cast + 0.5) + 0.004 * np.clip(pits, 0, 1)
    C = C * (1 + 0.05 * cast)[:, None]
    C = mix(C, BRASS_LO * 0.85, 0.4 * np.clip(pits, 0, 1))
    C = mix(C, BRASS_HI * (1 + 0.05 * fine)[:, None], np.clip(convex, 0, 0.88))
    C = mix(C, BRASS_LO * 0.9, np.clip(cav, 0, 0.92))
    if dings:
        rs = np.random.default_rng(seed + 7)
        cand = np.nonzero(convex < 0.5)[0]
        for i in rs.choice(cand, size=min(dings, len(cand)), replace=False):
            r = rs.uniform(0.04, 0.09)
            d = np.linalg.norm(P - P[i], axis=1)
            k = np.clip(1 - d / r, 0, 1)
            rim = np.clip(1 - np.abs(d - r) / 0.015, 0, 1)
            relief = relief + 0.007 * k ** 1.5
            C = C * (1 - 0.18 * k + 0.12 * rim)[:, None]
    return np.clip(C, 0, 255), relief


def guard_colour(V, N, Vbase):
    n = len(V)
    convex = np.zeros(n); cav = np.zeros(n)
    for dl, kc, kv in ((0.08, 1.6, 1.9), (0.22, 1.5, 2.2)):         # corners and hollows at two sizes
        convex = np.maximum(convex, np.clip((sdf_guard(Vbase - N * dl) + dl) / dl * kc, 0, 1))
        cav = np.maximum(cav, np.clip((dl - sdf_guard(Vbase + N * dl)) / dl * kv, 0, 1))
    convex = smoothstep(0.1, 0.42, convex); cav = smoothstep(0.1, 0.45, cav)
    for sd in (1, -1):
        db = np.linalg.norm(Vbase - ball_c(sd), axis=1)
        inb = db < 0.62
        convex = np.maximum(convex, inb * (0.35 + 0.5 * np.abs(N[:, 2]) ** 1.5))       # fronts of the balls worn bright
        under = inb * np.clip(-N[:, 1] - 0.2, 0, 1)                                    # under the balls darker
        near = (db < 0.95) & (Vbase[:, 1] < ball_c(sd)[1] - 0.35) & ~inb
        cav = np.maximum(cav, 0.8 * under + 0.35 * near)
    # round the star engraving
    on_face = np.abs(Vbase[:, 2]) > FACE_Z
    sq = np.full(n, 9.0)
    sel = on_face & (np.hypot(V[:, 0] - GSTAR_C[0], V[:, 1] - GSTAR_C[1]) < 0.6)
    sq[sel] = seg_dist(V[sel, 0], V[sel, 1], GSTAR)
    cav = np.maximum(cav, 0.35 * np.clip(1 - sq / 0.08, 0, 1))
    C, relief = brass_finish(Vbase, N, convex, cav, 201, dings=9)
    C = mix(C, BRASS_LO * 0.7, np.clip(1 - (sq / 0.02) ** 2, 0, 1))
    # the slot round the blade, and the soft shadows where block meets blade and ring
    slot = (V[:, 1] > GUARD_TOP - 0.02) & (np.abs(V[:, 2]) < 0.34) & (V[:, 0] > XOFF - 0.04) & (V[:, 0] < XOFF + W0 + 0.04)
    C = mix(C, BRASS_LO * 0.55, slot * 0.75)
    top_sh = (V[:, 1] > GUARD_TOP - 0.03) * np.clip(1 - (np.abs(V[:, 2]) - 0.3) / 0.25, 0, 1) * (V[:, 0] > XOFF - 0.3) * (V[:, 0] < XOFF + W0 + 0.3)
    C = C * (1 - 0.3 * top_sh)[:, None]
    under = np.clip(1 - (V[:, 1] - 5.8) / 0.25, 0, 1) * (np.abs(V[:, 0]) < 2.3)
    C = mix(C, BRASS_LO * 0.6, under * 0.6)
    return np.clip(C, 0, 255), relief


# ------------------------------------------------------------------ grip: oval barrel with pebbled leather and a twisted wire
def grip_axes(y):
    t = 1 - (np.asarray(y, float) / GRIP_Y) ** 2
    return 1.35 + 0.15 * t, 1.05 + 0.1 * t


PITCH = 2 * GRIP_Y / 11.0
TWIST_P = 0.25


def grip_fields(phi, y):
    a, b = grip_axes(y)
    ds = np.sqrt((a * np.sin(phi)) ** 2 + (b * np.cos(phi)) ** 2)        # arc length per radian
    circ = np.pi * (3 * (a + b) - np.sqrt((3 * a + b) * (a + 3 * b)))
    # wire: phi decreases as it rises (so on the front it rises to the right)
    turns = (np.pi / 2 - phi) / (2 * np.pi)                                 # 0 on the front
    yy = (y + GRIP_Y) - turns * PITCH
    k = np.round(yy / PITCH)
    dy = yy - k * PITCH
    cosA = 1 / np.sqrt(1 + (PITCH / (2 * np.pi * ds)) ** 2)
    q = dy * cosA
    s = (turns + k) * circ                                                  # along the wire
    ps = 2 * np.pi * s / TWIST_P
    ro, rs = 0.03, 0.03
    h1 = ro * np.sin(ps) + np.sqrt(np.maximum(rs ** 2 - (q - ro * np.cos(ps)) ** 2, 0)) - 9 * (np.abs(q - ro * np.cos(ps)) > rs)
    h2 = -ro * np.sin(ps) + np.sqrt(np.maximum(rs ** 2 - (q + ro * np.cos(ps)) ** 2, 0)) - 9 * (np.abs(q + ro * np.cos(ps)) > rs)
    hw = np.maximum(h1, h2) - 0.01
    # leather: pebbles, palm patch smoother
    palm = smoothstep(0.9, 0.35, np.abs(np.angle(np.exp(1j * (phi - np.pi))))) * smoothstep(GRIP_Y - 0.6, GRIP_Y - 1.6, np.abs(y))
    Q = np.c_[phi * 1.25 / 0.075, y / 0.075]
    f1, f2 = worley(Q, 301)
    peb = np.clip((f2 - f1) / 0.45, 0, 1)
    peb = 1 - (1 - peb) ** 2
    amp = 0.007 * (1 - 0.8 * palm)
    hl = amp * (peb - 0.6)
    groove = 0.022 * np.cos(np.clip(np.abs(q) / 0.1, 0, 1) * np.pi / 2) ** 2
    hl = hl - groove
    wire = hw > hl
    h = np.maximum(hw, hl)
    return dict(h=h, hw=hw, hl=hl, wire=wire, q=q, peb=peb, palm=palm, ps=ps, groove=groove)


def grip_mesh(nphi, ny, detail=True):
    phi = np.linspace(0, 2 * np.pi, nphi, endpoint=False)
    y = np.linspace(-GRIP_Y - 0.06, GRIP_Y + 0.06, ny)
    PH, Y = np.meshgrid(phi, y)
    PH, Y = PH.ravel(), Y.ravel()
    a, b = grip_axes(Y)
    nx, nz = np.cos(PH) / a, np.sin(PH) / b; nl = np.hypot(nx, nz); nx, nz = nx / nl, nz / nl
    base = np.c_[a * np.cos(PH), Y, b * np.sin(PH)]
    ids = np.arange(nphi * ny).reshape(ny, nphi)
    A = ids[:-1]; B = np.roll(ids[:-1], -1, 1); C = ids[1:]; D = np.roll(ids[1:], -1, 1)
    F = np.r_[np.c_[A.ravel(), C.ravel(), B.ravel()], np.c_[B.ravel(), C.ravel(), D.ravel()]]
    if not detail:
        return base, F, None
    f = grip_fields(PH, Y)
    V = base + np.c_[nx, np.zeros_like(nx), nz] * f["h"][:, None]
    f["phi"], f["y"] = PH, Y
    return base, F, (V, f)


def fix_out(V, F, axis_pts=None):
    """Turn faces so they point away from the Y axis (for lathe-like parts)."""
    cen = V[F].mean(1); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    rad = cen.copy(); rad[:, 1] = 0
    if (np.einsum("ij,ij->i", fn, rad) < 0).mean() > 0.5:
        F = F[:, [0, 2, 1]]
    return F


def grip_colour(f, V):
    n = len(V)
    seedp = np.c_[V[:, 0] * 4, V[:, 1] * 4, V[:, 2] * 4]
    mott = fbm(seedp, 4, 401)
    base = mix(np.tile(LEATHER, (n, 1)), np.tile(LEATHER_PALM, (n, 1)), f["palm"])
    C = base * (1 + 0.12 * mott)[:, None]
    C = C * (0.62 + 0.6 * f["peb"] * (1 - 0.7 * f["palm"]) + 0.3 * f["palm"])[:, None]
    sheen = f["palm"] * (0.5 + 0.5 * vnoise(seedp * 0.8, 405))                # the palm patch: smoother, a soft sheen
    C = mix(C, LEATHER_PALM * 1.35, 0.25 * sheen)
    C = C * (1 - 0.45 * np.clip(f["groove"] / 0.022, 0, 1))[:, None]
    C = C * (1 - 0.28 * np.clip(1 - (np.abs(f["q"]) - 0.06) / 0.14, 0, 1))[:, None]   # darkening beside each turn
    C = C * (1 - 0.45 * (1 - smoothstep(0.0, 0.35, GRIP_Y - np.abs(f["y"]))))[:, None]
    env = 0.05
    dep = np.clip((env - f["hw"]) / 0.03, 0, 1)
    wc = WIRE * (1 + 0.05 * fbm(seedp * 10, 2, 411))[:, None] * (1 - 0.55 * dep)[:, None]
    edge = np.clip((f["hw"] - f["hl"]) / 0.012, 0, 1)
    wc = wc * (0.55 + 0.45 * edge)[:, None]
    C = np.where(f["wire"][:, None], wc, C)
    return np.clip(C, 0, 255)


# ------------------------------------------------------------------ oval and round lathes (rings, cup)
def oval_lathe(dr, yp, A, B, nphi):
    phi = np.linspace(0, 2 * np.pi, nphi, endpoint=False)
    I, PH = np.meshgrid(np.arange(len(dr)), phi, indexing="ij")
    V = np.stack([(A + dr[I]) * np.cos(PH), yp[I], (B + dr[I]) * np.sin(PH)], -1).reshape(-1, 3)
    ids = np.arange(len(dr) * nphi).reshape(len(dr), nphi)
    a = ids[:-1]; b = np.roll(ids[:-1], -1, 1); c = ids[1:]; d = np.roll(ids[1:], -1, 1)
    F = np.r_[np.c_[a.ravel(), c.ravel(), b.ravel()], np.c_[b.ravel(), c.ravel(), d.ravel()]]
    return V, fix_out(V, F)


def ring_profile(y0, sgn, nseg):
    """Profile of a brass ring from where it meets the grip (y0) to its other face, as (dr, y, kind): dr is how far
    out from the ring's oval. sgn = +1 for the upper ring (it goes up from y0), -1 for the lower one.
    kind: 0 hidden face against the grip, 1 side, 4 rounded corner, 2 bead line, 3 face against block or cup."""
    pts = [(-0.3 + 0.24 * t, y0, 0) for t in np.linspace(0, 1, 6)]
    rc = 0.06
    for th in np.linspace(np.pi / 2, 0, nseg)[1:]:
        pts.append((-rc + rc * np.cos(th), y0 + sgn * (rc - rc * np.sin(th)), 4))
    for yy in np.linspace(rc, RING_H - rc, nseg * 6)[1:-1]:
        bead = 0.032 * np.sqrt(np.clip(1 - ((yy - RING_H / 2) / 0.04) ** 2, 0, 1))
        pts.append((bead, y0 + sgn * yy, 2 if bead > 0.004 else 1))
    for th in np.linspace(0, np.pi / 2, nseg):
        pts.append((-rc + rc * np.cos(th), y0 + sgn * (RING_H - rc + rc * np.sin(th)), 4))
    for t in np.linspace(0, 1, 10)[1:]:
        pts.append((-rc - 1.1 * t, y0 + sgn * RING_H, 3))
    pts = np.array(pts)
    return pts[:, 0], pts[:, 1], pts[:, 2]


def ring_profile_game(y0, sgn):
    pts = [(-0.3, 0), (-0.02, 0), (0, 0.03), (0, 0.25), (0.03, 0.3), (0, 0.35), (0, 0.57), (-0.02, 0.6), (-1.16, 0.6)]
    pts = np.array(pts)
    return pts[:, 0], y0 + sgn * pts[:, 1]


def brass_lathe_colour(V, F, kind, seed, extra_dark=None, dings=3):
    """Brass for rings, cup and claws: kind (from the profile) says which bands are worn corners and which are hidden
    hollows. Returns colours, normals and the detailed surface."""
    N = L.vertex_normals(V, F)
    convex = np.select([kind == 2, kind == 4, kind == 1], [0.8, 0.6, 0.12], 0.0)
    cav = np.select([kind == 0, kind == 3], [0.7, 0.3], 0.0)
    if extra_dark is not None:
        cav = np.maximum(cav, extra_dark)
    C, relief = brass_finish(V, N, convex, cav, seed, dings=dings)
    return C, V - N * relief[:, None]


# ------------------------------------------------------------------ pommel: cup, claws, crystal
def cup_profile(nseg):
    """The cup's profile as (radius, y, kind): kind 0 hidden top face, 1 rounded edge, 2 flare, 3 lip, 4 underside."""
    pts = [(0.6 + 0.65 * t, CUP_TOP, 0) for t in np.linspace(0, 1, 6)]
    rc = 0.05
    for a in np.linspace(np.pi / 2, 0, nseg)[1:]:
        pts.append((1.3 - rc + rc * np.cos(a), CUP_TOP - rc + rc * np.sin(a), 1))
    yl = CUP_LIP + 0.03
    for t in np.linspace(0, 1, nseg * 8)[1:-1]:
        pts.append((1.3 + 0.32 * t ** 2.2, CUP_TOP - rc - t * (CUP_TOP - rc - yl), 2))
    for a in np.linspace(np.pi / 2, -np.pi / 2, nseg * 2):
        pts.append((1.62 + 0.03 * np.cos(a), yl + 0.03 * np.sin(a), 3))      # 3.3 cm across at the lip
    for t in np.linspace(0, 1, 8)[1:]:
        pts.append((1.62 - 0.42 * t, CUP_LIP + 0.002, 4))     # underside: the crystal comes through it
    pts = np.array(pts)
    return pts[:, 0], pts[:, 1], pts[:, 2]


def cup_profile_game():
    pts = [(0.6, 0), (1.25, 0), (1.3, -0.05), (1.32, -0.4), (1.38, -0.7), (1.47, -0.95), (1.6, -1.14), (1.65, -1.17),
           (1.62, -1.2), (1.2, -1.198)]
    pts = np.array(pts)
    return pts[:, 0], CUP_TOP + pts[:, 1]


def crystal_faces(nsub, lower=True):
    """The crystal's flat faces, each its own grid of points (flat, sharp edges)."""
    Vs, Fs, info = [], [], []
    off = 0
    apex = np.array([0, CRY_TIP if lower else CRY_TOP, 0.0])
    for k in range(8):
        a0, a1 = np.radians(45 * k), np.radians(45 * (k + 1))
        A = np.array([CRY_R * np.cos(a0), CUP_LIP, CRY_R * np.sin(a0)]); B = np.array([CRY_R * np.cos(a1), CUP_LIP, CRY_R * np.sin(a1)])
        I, J = np.meshgrid(np.arange(nsub + 1), np.arange(nsub + 1), indexing="ij")
        m = I + J <= nsub
        I, J = I[m], J[m]
        P = A + (B - A) * (I / nsub)[:, None] + (apex - A) * (J / nsub)[:, None]
        lut = -np.ones((nsub + 1, nsub + 1), np.int64); lut[I, J] = np.arange(len(I))
        F = []
        for i in range(nsub):
            for j in range(nsub - i):
                F.append((lut[i, j], lut[i + 1, j], lut[i, j + 1]))
                if i + j + 1 < nsub:
                    F.append((lut[i + 1, j], lut[i + 1, j + 1], lut[i, j + 1]))
        F = np.array(F) + off
        nrm = np.cross(B - A, apex - A)
        cen = (A + B + apex) / 3
        if nrm @ (cen - np.array([0, cen[1], 0])) < 0:
            F = F[:, [0, 2, 1]]
        Vs.append(P); Fs.append(F); off += len(P)
        info.append(np.full(len(P), k))
    return np.concatenate(Vs), np.concatenate(Fs), np.concatenate(info)


CRY_LIGHT, CRY_DEEP, CRY_LINE, CRY_IN = HEX("#d6f1ff"), HEX("#8cc4ea"), HEX("#f2fbff"), HEX("#5aa0d8")


def crystal_colour(V, face_k):
    """Version 2 of the description: each face one flat even tone, alternating #d6f1ff and #8cc4ea going round;
    the corners thin crisp near-white lines #f2fbff; a little deeper #5aa0d8 inside toward the top (the cup end);
    a faint shadow right under the cup's lip. Glow: even across each face, two thirds at the cup end fading to one
    third at the point."""
    n = len(V)
    phi = np.arctan2(V[:, 2], V[:, 0])
    pc = np.radians(45 * face_k + 22.5)
    off = np.abs(np.angle(np.exp(1j * (phi - pc)))) / np.radians(22.5)
    C = np.where((face_k % 2 == 0)[:, None], CRY_LIGHT, CRY_DEEP).astype(float)
    C = C * (1 + 0.03 * fbm(V * 3.0, 3, 501))[:, None]                     # barely there, so it stays even
    top = smoothstep(CUP_LIP - 1.1, CUP_LIP, V[:, 1])
    C = mix(C, CRY_IN, 0.3 * top)
    r = np.hypot(V[:, 0], V[:, 2])
    edge_d = (1 - off) * r * np.sin(np.radians(22.5))                       # cm to the nearest corner line
    line = 1 - smoothstep(0.018, 0.032, edge_d)
    C = mix(C, CRY_LINE, line)
    C = C * (1 - 0.3 * (1 - smoothstep(0.0, 0.15, CUP_LIP - V[:, 1])))[:, None]     # soft shadow under the lip
    glow = 1 / 3 + (1 / 3) * np.clip((V[:, 1] - CRY_TIP) / (CUP_LIP - CRY_TIP), 0, 1)
    return np.clip(C, 0, 255), glow


def claw_mesh(phi_c, npath, nar):
    yy = np.linspace(CUP_LIP + 0.1, CUP_LIP - 0.8, npath)
    r = CRY_R * (yy - CRY_TIP) / (CUP_LIP - CRY_TIP)
    r = np.minimum(r, CRY_R)
    nrm = np.array([0.894, 0.447]); off = 0.055
    rr = r + nrm[0] * off; yv = yy + nrm[1] * off
    path = np.c_[rr * np.cos(phi_c), yv, rr * np.sin(phi_c)]
    radial = np.array([np.cos(phi_c), 0, np.sin(phi_c)])

    def rf(t, th):
        w = (0.19 - 0.08 * t); th_ = 0.06 * (1 - 0.3 * t)
        tip = np.sqrt(np.clip(1 - ((t - 0.82) / 0.18).clip(0, 1) ** 2, 0.02, 1))
        p = 3.0
        return (np.abs(np.cos(th) / th_) ** p + np.abs(np.sin(th) / w) ** p) ** (-1 / p) * tip
    V, F = L.tube(path, rf, n_around=nar, up=radial)
    # hug the crystal's corner: move the sides in as the faces fall away
    tang = np.array([-np.sin(phi_c), 0, np.cos(phi_c)])
    w = V @ tang
    V = V - radial[None] * (np.abs(w) * np.tan(np.radians(22.5)) * 0.95)[:, None]
    return V, F


def thin(V, F, target):
    """lib17.simplify stops after four rounds; keep going until the target is reached."""
    import fast_simplification
    v2, f2 = V.astype(np.float32), F.astype(np.int32)
    for _ in range(30):
        if len(f2) <= target * 1.05:
            break
        v2, f2 = fast_simplification.simplify(v2, f2, target_reduction=min(0.9, 1 - target / len(f2)))
    return v2.astype(np.float64), f2.astype(np.int64)


# ------------------------------------------------------------------ bake (colours looked up on the smooth surface, facing the same way)
class SPart:
    def __init__(self, name, B, V, F, C, E=None):
        self.name, self.B, self.V, self.F, self.C = name, B, V, F, C
        self.E = E
        self.N = L.vertex_normals(V, F); self.NB = L.vertex_normals(B, F)
        self.tree = cKDTree(B)

    @property
    def ntri(self):
        return len(self.F)


def bake(sparts, games, size=1024):
    GV, GF, GL, GW = [], [], [], []
    off = 0
    for li, (gname, v, f, src, w) in enumerate(games):
        GV.append(v); GF.append(f + off); GL.append(np.full(len(f), li))
        c = v.mean(0); GW.append(c + (v - c) * w); off += len(v)
    GV, GF, GL, GW = np.concatenate(GV), np.concatenate(GF), np.concatenate(GL), np.concatenate(GW)
    vmap, idx, uv = L.uv_layout(GW, GF, size)
    GN = L.vertex_normals(GV, GF)
    V2 = GV[vmap]; N2 = GN[vmap]; F2 = idx
    W = H = size
    px = uv[:, 0] * W; py = (1 - uv[:, 1]) * H
    from PIL import ImageDraw
    idimg = Image.new("I", (W, H), -1); dr = ImageDraw.Draw(idimg)
    for t, (a, b, c) in enumerate(F2):
        dr.polygon([(px[a], py[a]), (px[b], py[b]), (px[c], py[c])], fill=int(t))
    tid = np.asarray(idimg, np.int64)
    cov = tid >= 0
    gi = nd.distance_transform_edt(~cov, return_distances=True, return_indices=True)
    grow = (gi[0] <= 1.5) & ~cov
    tid[grow] = tid[gi[1][0][grow], gi[1][1][grow]]
    cov = tid >= 0
    rr, cc = np.nonzero(cov); t = tid[rr, cc]; tri = F2[t]
    x = cc + 0.5; y = rr + 0.5
    ax, ay = px[tri[:, 0]], py[tri[:, 0]]; bx, by = px[tri[:, 1]], py[tri[:, 1]]; cx, cy = px[tri[:, 2]], py[tri[:, 2]]
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy); den = np.where(np.abs(den) < 1e-12, 1e-12, den)
    w0 = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den
    w1 = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den
    w0 = np.clip(w0, -0.5, 1.5); w1 = np.clip(w1, -0.5, 1.5); w2 = 1 - w0 - w1
    P = w0[:, None] * V2[tri[:, 0]] + w1[:, None] * V2[tri[:, 1]] + w2[:, None] * V2[tri[:, 2]]
    Nn = L.normalize(w0[:, None] * N2[tri[:, 0]] + w1[:, None] * N2[tri[:, 1]] + w2[:, None] * N2[tri[:, 2]])
    Fn = L.normalize(np.cross(V2[F2[:, 1]] - V2[F2[:, 0]], V2[F2[:, 2]] - V2[F2[:, 0]]))[t]
    e1 = V2[F2[:, 1]] - V2[F2[:, 0]]; e2 = V2[F2[:, 2]] - V2[F2[:, 0]]
    d1 = uv[F2[:, 1]] - uv[F2[:, 0]]; d2 = uv[F2[:, 2]] - uv[F2[:, 0]]
    r = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; r = np.where(np.abs(r) < 1e-14, 1e-14, r)
    Tf = (e1 * d2[:, 1:2] - e2 * d1[:, 1:2]) / r[:, None]; Bf = (e2 * d1[:, 0:1] - e1 * d2[:, 0:1]) / r[:, None]
    T = Tf[t]; B = Bf[t]
    T = L.normalize(T - Nn * np.einsum("ij,ij->i", T, Nn)[:, None]); B = L.normalize(B - Nn * np.einsum("ij,ij->i", B, Nn)[:, None])
    col = np.zeros((len(t), 3)); nrm = np.zeros((len(t), 3)); emi = np.zeros(len(t))
    lab = GL[t]
    byname = {s.name: s for s in sparts}
    for li, (gname, v, f, src, w) in enumerate(games):
        s = lab == li
        if not s.any():
            continue
        spt = byname[src]
        k = 12
        d, j = spt.tree.query(P[s], k=k)
        agree = np.einsum("ijk,ik->ij", spt.NB[j], Fn[s]) > 0.25
        wgt = (1 / np.maximum(d, 1e-5) ** 2) * agree
        none = wgt.sum(1) == 0
        wgt[none, 0] = 1.0
        wgt = wgt / wgt.sum(1, keepdims=True)
        col[s] = np.einsum("ij,ijk->ik", wgt, spt.C[j])
        nrm[s] = L.normalize(np.einsum("ij,ijk->ik", wgt, spt.N[j]))
        if spt.E is not None:
            emi[s] = np.einsum("ij,ij->i", wgt, spt.E[j])
    tn = np.c_[np.einsum("ij,ij->i", nrm, T), np.einsum("ij,ij->i", nrm, B), np.einsum("ij,ij->i", nrm, Nn)]
    tn[:, 2] = np.maximum(tn[:, 2], 0.05); tn = L.normalize(tn)
    cimg = np.zeros((H, W, 3), np.float32); nimg = np.zeros((H, W, 3), np.float32); eimg = np.zeros((H, W), np.float32)
    cimg[rr, cc] = col; nimg[rr, cc] = tn * 0.5 + 0.5; eimg[rr, cc] = emi
    pi = nd.distance_transform_edt(~cov, return_distances=False, return_indices=True)
    cimg = cimg[pi[0], pi[1]]; nimg = nimg[pi[0], pi[1]]; eimg = eimg[pi[0], pi[1]]
    cimg = np.clip(cimg, 0, 255).astype(np.uint8); nimg = np.clip(nimg * 255, 0, 255).astype(np.uint8)
    emap = np.clip(cimg.astype(np.float32) * eimg[..., None], 0, 255).astype(np.uint8) if eimg.max() > 0 else None
    # texels per cm on each game part (for the report)
    dens = {}
    for li, (gname, v, f, src, w) in enumerate(games):
        sel = GL == li
        if not sel.any():
            continue
        Fs = F2[sel]
        a3 = 0.5 * np.linalg.norm(np.cross(V2[Fs[:, 1]] - V2[Fs[:, 0]], V2[Fs[:, 2]] - V2[Fs[:, 0]]), axis=1).sum()
        du = uv[Fs[:, 1]] - uv[Fs[:, 0]]; dv = uv[Fs[:, 2]] - uv[Fs[:, 0]]
        a2 = 0.5 * np.abs(du[:, 0] * dv[:, 1] - du[:, 1] * dv[:, 0]).sum() * size * size
        dens[gname] = round(float(np.sqrt(a2 / max(a3, 1e-9))), 1)
    return dict(V=V2, N=N2, F=F2, uv=uv, color=cimg, normal=nimg, emissive=emap, coverage=cov.mean()), GL, dens


# ------------------------------------------------------------------ main
def main():
    t0 = time.time()
    os.makedirs(SCR, exist_ok=True)
    sparts, games = [], []

    # ---------------- blade
    P, loops = blade_points(0.036, 0.011, 0.016, 0.014, fine=True)
    T = triangulate(P)
    f = blade_fields(P[:, 0], P[:, 1])
    hb = f["h"]; hd = hb - f["detail"]
    # colours and fine relief: each face (and the walls) its own
    n = len(P)
    Cf, rf_ = blade_colour(P[:, 0], P[:, 1], np.ones(n), f, 1)
    Cb, rb_ = blade_colour(P[:, 0], P[:, 1], -np.ones(n), f, 2)
    Vb, Vd, F, face = blade_mesh(P, T, loops, hb, np.maximum(hd - rf_, EDGE_T / 4), h_det_back=np.maximum(hd - rb_, EDGE_T / 4))
    C = np.zeros((len(Vb), 3)); C[:n] = Cf; C[n:2 * n] = Cb
    Wp = Vb[2 * n:, :2]
    fw = blade_fields(Wp[:, 0], Wp[:, 1])
    C[2 * n:] = blade_colour(Wp[:, 0], Wp[:, 1], np.zeros(len(Wp)), fw, 3)[0]
    toW = lambda V: np.c_[V[:, 0] + XOFF, V[:, 1] + GUARD_TOP, V[:, 2]]
    sparts.append(SPart("blade", toW(Vb), toW(Vd), F, C))
    print(f"  blade sculpt: {len(F):,} triangles, {len(P):,} points per face ({time.time() - t0:.0f} s)")
    # thinnest web in the groove
    web = 2 * hd[f["fd"] > 0].min() * 10 if (f["fd"] > 0).any() else 0
    print(f"  thinnest steel under the groove: {web:.2f} mm; at hole rims: "
          + ", ".join(f"{2 * hb[(f['hid'] == i) & (np.abs(f['dr']) < 0.003)].mean() * 10:.2f}" for i in range(5)) + " mm")

    # game blade, split into three stretches for texture share
    Pg, loops_g = blade_points(1.1, 0.0, 1.0, 0.75, fine=False, game=True)
    Tg = triangulate(Pg)
    fg = blade_fields(Pg[:, 0], Pg[:, 1])
    Vg, _, Fg, _ = blade_mesh(Pg, Tg, loops_g, fg["h"], fg["h"], rows=(3, 2, 2))
    Vg = toW(Vg)
    cu = Vg[Fg].mean(1)[:, 1] - GUARD_TOP
    for gname, lo, hi, w in (("blade_base", -9, 6, 1.8), ("blade_mid", 6, 27, 0.75), ("blade_comet", 27, 53, 1.8),
                             ("blade_tip", 53, 99, 1.1)):
        sel = (cu >= lo) & (cu < hi)
        fs = Fg[sel]; used = np.unique(fs); rm = -np.ones(len(Vg), np.int64); rm[used] = np.arange(len(used))
        games.append((gname, Vg[used], rm[fs], "blade", w))
    print(f"  game blade: {len(Fg)} triangles")

    # ---------------- guard
    tg = time.time()
    GVb, GFb = guard_mesh(0.02)
    import trimesh
    tm = trimesh.Trimesh(GVb, GFb, process=True); GVb, GFb = np.asarray(tm.vertices), np.asarray(tm.faces, np.int64)
    ggv, ggf = thin(*guard_mesh(0.04), 2100)      # the game guard: a coarse copy of the same shape, thinned
    for it in range(2):
        cen = GVb[GFb].mean(1)
        sel = np.nonzero((np.abs(cen[:, 2]) > FACE_Z) & (np.hypot(cen[:, 0] - GSTAR_C[0], cen[:, 1] - GSTAR_C[1]) < 0.5))[0]
        GVb, GFb = trimesh.remesh.subdivide(GVb, GFb, face_index=sel)
    GN = L.vertex_normals(GVb, GFb)
    sq = np.full(len(GVb), 9.0)
    sel = (np.abs(GVb[:, 2]) > FACE_Z) & (np.hypot(GVb[:, 0] - GSTAR_C[0], GVb[:, 1] - GSTAR_C[1]) < 0.6)
    sq[sel] = seg_dist(GVb[sel, 0], GVb[sel, 1], GSTAR)
    eng = 0.015 * np.clip(1 - (sq / 0.02) ** 2, 0, 1)
    GC, grel = guard_colour(GVb, GN, GVb)
    GVd = GVb - GN * (eng + grel)[:, None]
    sparts.append(SPart("guard", GVb, GVd, GFb, GC))
    games.append(("guard", ggv, ggf, "guard", 1.4))
    print(f"  guard sculpt: {len(GFb):,} triangles, game {len(ggf)} ({time.time() - tg:.0f} s)")

    # ---------------- grip
    gb, gF, (gV, gf) = grip_mesh(500, 620)
    gF = fix_out(gb, gF)
    sparts.append(SPart("grip", gb, gV, gF, grip_colour(gf, gV)))
    gbg, gFg, _ = grip_mesh(24, 12, detail=False)
    games.append(("grip", gbg, fix_out(gbg, gFg), "grip", 1.3))
    print(f"  grip sculpt: {len(gF):,} triangles; wire covers {gf['wire'].mean() * 100:.1f}% of the leather")

    # ---------------- rings
    ae, be = grip_axes(GRIP_Y)
    NPH = 440
    for nm, y0, sg in (("ring_top", GRIP_Y, 1), ("ring_bottom", -GRIP_Y, -1)):
        dr, yp, kd = ring_profile(y0, sg, 8)
        V, Fr = oval_lathe(dr, yp, ae + 0.2, be + 0.2, NPH)
        kind = np.repeat(kd, NPH)
        dark = np.clip(1 - np.abs(V[:, 1] - y0) / 0.04, 0, 1) * 0.5
        Cr, Vrd = brass_lathe_colour(V, Fr, kind, 600 + sg, dark)
        sparts.append(SPart(nm, V, Vrd, Fr, Cr))
        drg, ypg = ring_profile_game(y0, sg)
        Vg_, Fg_ = oval_lathe(drg, ypg, ae + 0.2, be + 0.2, 24)
        games.append((nm, Vg_, Fg_, nm, 1.15))

    # ---------------- cup
    cr, cy, ck = cup_profile(8)
    V, Fc = oval_lathe(cr, cy, 0.0, 0.0, NPH)
    kind = np.repeat(ck, NPH)
    kind_c = np.select([np.isin(kind, [1, 3]), kind == 4, kind == 0], [4, 3, 0], 5)
    dark = (np.clip(1 - (CUP_TOP - V[:, 1]) / 0.15, 0, 1) * 0.6 + 0.25 * (kind == 2) * np.clip((V[:, 1] - CUP_LIP) / 1.2, 0, 1)
            + 0.45 * (kind == 4))
    Ccup, Vcd = brass_lathe_colour(V, Fc, kind_c, 700, dark, dings=4)
    sparts.append(SPart("cup", V, Vcd, Fc, Ccup))
    crg, cyg = cup_profile_game()
    Vcg, Fcg = oval_lathe(crg, cyg, 0.0, 0.0, 24)
    games.append(("cup", Vcg, Fcg, "cup", 1.25))

    # ---------------- claws
    for k, ph in enumerate(np.radians([0, 90, 180, 270])):
        V, Fk = claw_mesh(ph, 120, 48)
        t_along = np.repeat(np.linspace(0, 1, 120), 48)
        t_along = np.r_[t_along, 0, 1]
        Cc, Vkd = brass_lathe_colour(V, Fk, np.full(len(V), 1), 800 + k, dings=0)
        Cc = mix(Cc, BRASS_HI, np.clip((t_along - 0.55) / 0.45, 0, 1) * 0.6)
        Cc = mix(Cc, BRASS_LO, np.clip(1 - t_along / 0.12, 0, 1) * 0.5)
        sparts.append(SPart(f"claw{k}", V, Vkd, Fk, Cc))
        Vg_, Fg_ = claw_mesh(ph, 6, 6)
        games.append((f"claw{k}", Vg_, Fg_, f"claw{k}", 1.2))

    # ---------------- crystal
    V, Fy, fk = crystal_faces(110)
    Cy, Ey = crystal_colour(V, fk)
    sparts.append(SPart("crystal", V, V, Fy, Cy, E=Ey))
    Vh, Fh, fh = crystal_faces(10, lower=False)          # the hidden point inside the cup (sculpt only)
    sparts.append(SPart("crystal_hidden", Vh, Vh, Fh, crystal_colour(Vh, fh)[0]))
    Vyg, Fyg, _ = crystal_faces(2)
    games.append(("crystal", Vyg, Fyg, "crystal", 1.8))
    for s_ in sparts:
        if s_.E is None and s_.name != "crystal":
            s_.E = np.zeros(len(s_.B))

    tot = sum(s.ntri for s in sparts)
    print(f"  sculpt total {tot:,} triangles: " + ", ".join(f"{s.name} {s.ntri:,}" for s in sparts))
    g, GL, dens = bake(sparts, games, 1024)
    print("  texels per cm:", dens)
    if DEBUG:
        Image.fromarray(g["color"]).save(f"{SCR}/dbg_color.png"); Image.fromarray(g["normal"]).save(f"{SCR}/dbg_normal.png")
        if g["emissive"] is not None:
            Image.fromarray(g["emissive"]).save(f"{SCR}/dbg_glow.png")
    M = np.eye(3) * 0.01
    g2 = L.transform_game(g, M, np.zeros(3))
    names = [gm[0] for gm in games]
    gidx = {"blade": [i for i, nm in enumerate(names) if nm.startswith("blade")],
            "hilt": [i for i, nm in enumerate(names) if not nm.startswith("blade")]}
    path = os.path.join(kit.OUTROOT, NAME + ".glb")
    kb = L.write_glb_nodes(path, g2, GL, TITLE, gidx, normal_px=1024) / 1024
    bb = g2["V"].max(0) - g2["V"].min(0)
    node_tris = {k: int(np.isin(GL, v).sum()) for k, v in gidx.items()}

    # ---------------- blade points for effects (metres)
    us = np.linspace(0, U_TIP, 400)
    cl = np.c_[mid_x(us) + XOFF, us + GUARD_TOP]
    sl = np.r_[0, np.cumsum(np.hypot(*np.diff(cl, axis=0).T))]
    pick = np.interp(np.linspace(0, sl[-1], 16), sl, np.arange(len(us)))
    c16 = np.c_[np.interp(pick, np.arange(len(us)), cl[:, 0]), np.interp(pick, np.arange(len(us)), cl[:, 1])]
    m = lambda p: [round(float(x) * 0.01, 4) for x in p]
    base = [float(mid_x(0.0)) + XOFF, GUARD_TOP, 0.0]; tip = [TIPX + XOFF, GUARD_TOP + U_TIP, 0.0]
    extra = dict(catalog_id="D1", owner=None, kind="falchion", group_label="Blades", described=True,
                 origin="The middle of the grip (between the two brass rings), where the hand holds it. The blade points "
                        "up (+Y), the cutting edge faces +X, the front face +Z. Built from the written description in "
                        "descriptions.md; there is no picture.",
                 size_note="78 cm from the point to the crystal's point: blade 60 cm (3.8 cm wide at the guard, 5.6 cm at "
                           "its widest), guard 12 cm across, grip 10.4 cm between two 6 mm rings, pommel 4.2 cm, as the "
                           "description gives them (proposal).",
                 pic_view={"roll": -45},
                 blade_base=m(base), tip=m(tip),
                 blade_length_m=round(float(np.hypot(tip[0] - base[0], tip[1] - base[1]) * 0.01), 4),
                 blade_half_width_base_m=round(W0 / 2 * 0.01, 4),
                 blade_thickness_base_m=0.006,
                 blade_curve_m=[m([x, y, 0.0]) for x, y in c16],
                 blade_curve_length_m=round(float(sl[-1] * 0.01), 4),
                 grip_point=[0.0, 0.0, 0.0], grip_length_m=0.104,
                 holes_m=[dict(centre=m([hx + XOFF, hu + GUARD_TOP, 0.0]), diameter=round(2 * r * 0.01, 4)) for hx, hu, r in HC],
                 glow_note="the crystal pommel")
    info = dict(id=NAME, name=TITLE, group="blades", file=NAME + ".glb", sculpt_triangles=int(tot),
                triangles=int(len(g2["F"])), node_triangles=node_tris, kb=round(kb),
                size_m=[round(float(x), 4) for x in bb], seconds=round(time.time() - t0))
    info.update(extra)
    os.makedirs(kit.STATS, exist_ok=True)
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
    print({k: info[k] for k in ("sculpt_triangles", "triangles", "node_triangles", "kb", "size_m", "seconds")})
    print("  game per part:", {gm[0]: len(gm[2]) for gm in games})


if __name__ == "__main__":
    main()
