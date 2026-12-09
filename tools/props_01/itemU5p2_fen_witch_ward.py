"""U5-p2 Fen Witch Ward (a prop from The Peat-Cutter's Hut): sculpt, paint, bake.

(The full reading of his picture is written here once the build is checked.)
"""
import os, sys, time, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L
from cutout import load, make_mask, bleed, save_cutout

NAME, TITLE = "u5-p2-fen-witch-ward", "Fen Witch Ward"
REL = "refs/u5-the-peat-cutters-hut/objects/fen-witch-ward.png"
SCR = "/home/claude/work/props01/u5-p2-fen-witch-ward"
MODE = os.environ.get("U5P2_MODE", "build")        # "seg": only the check pictures of the reading
RES = float(os.environ.get("U5P2_RES", "1"))       # sculpt density (1 = the full sculpt)
HEIGHT_M = 0.38                                    # proposal: top of the loop to the bottom of the stone

# ------------------------------------------------------------------ landmarks (pixels of his picture)
TOP_ROW, BOTTOM_ROW = 11.5, 1185.5                 # top of the loop, bottom of the stone
HANG = (636.0, 33.0)                               # inside top of the loop: where a nail holds it
HAG_HOLE = (585, 960)                              # a point inside the stone's hole
RING_HOLE = (655, 697)                             # a point inside the bell's ring

# the bundle (the "core"): the bound sheaf of twigs between the top binding and below the lower knot, drawn
# narrower inside each binding so the binding wraps round it
CORE_POLY = [(612, 238), (652, 238), (655, 262), (664, 290), (657, 330), (647, 352), (641, 380), (633, 440),
             (620, 485), (613, 500), (613, 528), (616, 560), (607, 610), (586, 642), (551, 642), (532, 610),
             (537, 560), (552, 528), (552, 492), (543, 480), (540, 430), (545, 380), (555, 352), (556, 335),
             (566, 300), (596, 266), (608, 262)]
# rows of the three bindings and their zones
TOPBIND = (189, 264, 594, 670)        # row0, row1, col0, col1
XBIND = (331, 378, 540, 668)
LOWKNOT = (486, 531, 538, 628)
STONEKNOT = (811, 874, 538, 652)
BEADKNOT_T = (634, 661, 554, 598)
BEADKNOT_B = (749, 790, 543, 592)
BELLKNOT = (621, 690, 604, 664)
# the hanging cords' middle lines (read by eye, then each point snapped to the cord's red middle on its row)
CORD_L = [(587, 529), (580, 573), (577, 613), (575, 637), (574, 650), (571, 705), (567, 760), (570, 780),
          (575, 795), (583, 817), (589, 842)]
CORD_R = [(602, 529), (615, 573), (627, 607), (631, 630), (634, 650), (626, 668), (618, 684), (614, 720),
          (612, 750), (607, 790), (602, 820), (597, 842)]
CORD_RAD = 6.4
# the bead: a barrel on the left cord
BEAD_ROWS = (656.0, 754.0)
# the bell: ring, crown, body tipped so its mouth looks down, to the right and toward the viewer
BELL_POLY = [(628, 672), (684, 672), (690, 710), (722, 722), (744, 748), (754, 775), (750, 792), (716, 812),
             (704, 832), (660, 832), (630, 818), (626, 780), (629, 732)]
BELL_CROWN = (661.0, 711.0)
BELL_ROLL, BELL_TIP = 21.0, 30.0      # degrees: the axis leans right in the picture, and the mouth turns toward us
RING_C, RING_R, RING_T = (655.5, 696.0), 19.5, 3.8
# feathers: the quill of each (root hidden under the middle binding, to the tip), tracked as the bright thin ridge of
# the shaft and smoothed. The right feather (B) lies IN FRONT of the left one (A): its left vane's ragged edge is
# painted over A's right vane (B_EDGE).
QUILL_A = [(630, 350), (643, 400), (660, 440), (681, 480), (704, 520), (727, 560), (750, 600), (772, 640), (788, 680),
           (800, 720), (810, 755), (817, 780), (821, 798)]
QUILL_B = [(645, 345), (672, 370), (698, 390), (723, 410), (745, 435), (770, 475), (795, 515), (818, 555), (840, 600),
           (858, 640), (875, 665), (889, 685)]
B_EDGE = [(640, 340), (648, 352), (668, 388), (688, 420), (720, 470), (745, 520), (772, 560), (800, 600), (830, 645),
          (862, 690), (885, 702)]
FEATHER_ZONE = [(626, 338), (700, 300), (800, 375), (865, 470), (906, 600), (906, 700), (872, 718), (852, 812),
                (800, 818), (760, 802), (747, 758), (726, 726), (700, 694), (664, 692), (659, 640), (641, 622),
                (636, 580), (629, 524), (621, 470), (619, 400)]
DOWN_ZONE = [(640, 300), (662, 278), (705, 276), (740, 300), (772, 330), (770, 352), (700, 352), (662, 344),
             (648, 336)]
STONE_TOP = 866                       # the stone starts below the knot


def poly(shape, pts):
    return kit.poly(shape, pts)


def hsv_of(img, sigma=0.0):
    f = img.astype(np.float32)
    if sigma:
        f = np.stack([nd.gaussian_filter(f[..., k], sigma) for k in range(3)], -1)
    hs = np.asarray(Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert("HSV")).astype(np.float32)
    return hs[..., 0] * 360 / 255, hs[..., 1] / 255, hs[..., 2] / 255


def ward_mask(img):
    """The usual cut-out (brighter than the black), but only pin-holes are filled: the gaps between the strands of
    heather, grass and twigs are real gaps; the stone's hole and the bell's ring stay open; the dark inside of the
    bell's mouth is filled (it is the bell, not background)."""
    m = make_mask(img, thr=12, hole_max=60)
    holes = nd.binary_fill_holes(m) & ~m
    lab, n = nd.label(holes)
    bell = poly(m.shape, BELL_POLY)
    keep = {lab[HAG_HOLE[1], HAG_HOLE[0]], lab[RING_HOLE[1], RING_HOLE[0]]} - {0}
    for i in range(1, n + 1):
        if i in keep:
            continue
        ys, xs = np.nonzero(lab == i)
        if bell[int(ys.mean()), int(xs.mean())]:
            m |= lab == i
    return m


def snap_path(pts, red, rad=10):
    """Move each point of a cord's path sideways to the middle of the red cord on its row (when it is clear)."""
    out = []
    for x, y in pts:
        row = red[int(round(y)), int(x) - rad:int(x) + rad + 1]
        xs = np.nonzero(row)[0]
        if len(xs) >= 6 and xs.max() - xs.min() <= 2 * rad - 2:
            out.append((float(x - rad + 0.5 * (xs.min() + xs.max())), float(y)))
        else:
            out.append((float(x), float(y)))
    return np.array(out)


def seg_dist(x, y, p0, p1):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = p1 - p0
    t = np.clip(((x - p0[0]) * d[0] + (y - p0[1]) * d[1]) / (d @ d), 0, 1)
    return np.hypot(x - p0[0] - t * d[0], y - p0[1] - t * d[1])


def path_dist(x, y, pts):
    pts = np.asarray(pts, float)
    return np.min([seg_dist(x, y, a, b) for a, b in zip(pts[:-1], pts[1:])], axis=0)


def row_extent(mask, r0, r1):
    """Left and right edge of a mask on each row r0..r1 (NaN where empty)."""
    out = []
    for r in range(r0, r1 + 1):
        xs = np.nonzero(mask[r])[0]
        out.append((xs.min(), xs.max()) if len(xs) else (np.nan, np.nan))
    return np.array(out, float)


def regions(img, M):
    """Split his picture into the ward's parts (pixel masks), and read the cords' paths."""
    H, W = M.shape
    rows, cols = np.mgrid[0:H, 0:W]
    h, s, v = hsv_of(img, 0.8)
    red = M & ((h < 22) | (h > 335)) & (s > 0.42) & (v > 0.12)
    R = {"red": red}
    # the loop: the red cord above the top binding
    loop_zone = poly(M.shape, [(570, 0), (712, 0), (712, 196), (592, 196), (586, 140), (570, 100)])
    R["loop"] = kit.largest(red & loop_zone)
    # bindings and knots: the red cord in each zone
    def zone(z):
        r0, r1, c0, c1 = z
        q = np.zeros(M.shape, bool); q[r0:r1 + 1, c0:c1 + 1] = True
        return q
    for k, z in (("topbind", TOPBIND), ("xbind", XBIND), ("lowknot", LOWKNOT), ("stoneknot", STONEKNOT),
                 ("beadknot_t", BEADKNOT_T), ("beadknot_b", BEADKNOT_B), ("bellknot", BELLKNOT)):
        q = red & zone(z)
        q = nd.binary_closing(q, iterations=2) & M & zone(z)
        R[k] = kit.largest(nd.binary_opening(q, iterations=1))
    # the hanging cords
    cl = snap_path(CORD_L, red); cr = snap_path(CORD_R, red)
    R["cord_l_path"], R["cord_r_path"] = cl, cr
    near_l = path_dist(cols, rows, cl) < CORD_RAD + 2.5
    near_r = path_dist(cols, rows, cr) < CORD_RAD + 2.5
    band = (rows > 526) & (rows < 845)
    R["cord_l"] = M & near_l & band & red
    R["cord_r"] = M & near_r & band & red
    # the bead (cream, between its two knots) and the bell
    bead_zone = poly(M.shape, [(538, 652), (604, 652), (604, 760), (536, 760)])
    R["bead"] = M & bead_zone & ~red & (rows >= BEAD_ROWS[0]) & (rows <= BEAD_ROWS[1])
    R["bead"] = kit.largest(nd.binary_opening(R["bead"], iterations=1))
    bz = poly(M.shape, BELL_POLY)
    R["bell"] = M & bz & ~(red & (cols < 640))
    # the stone and its lashing
    st = M & (rows >= STONE_TOP)
    R["lash"] = st & red & (s > 0.5) & (v > 0.18)
    stone = st & ~red
    stone = kit.largest(nd.binary_opening(stone, iterations=2))
    hole = ~stone & nd.binary_fill_holes(stone)
    lab, n = nd.label(hole)
    hag = lab == lab[HAG_HOLE[1], HAG_HOLE[0]]
    stone = nd.binary_fill_holes(stone)                     # the cords lying on it are filled in ...
    stone = nd.binary_opening(stone, iterations=4)          # ... the cords sticking out past its edge cut off
    sdf = nd.gaussian_filter(L.sdf_of_mask(stone), 2.0)     # a smooth pebble outline
    stone = (sdf > 0) & ~hag
    R["stone"], R["hag"] = stone, hag
    # feathers and the down at their root
    fz = poly(M.shape, FEATHER_ZONE)
    cord_px = (path_dist(cols, rows, cr) < CORD_RAD + 2.0) | R["bellknot"] | R["xbind"]
    fea = M & fz & ~cord_px & ~R["bell"]
    fea = kit.largest(nd.binary_opening(fea, iterations=1))
    bpoly = poly(M.shape, B_EDGE + [(910, 702), (910, 560), (805, 365), (700, 296), (632, 318)])
    R["feather_b"] = fea & bpoly
    R["feather_a_seen"] = fea & ~bpoly
    R["feather_a"] = R["feather_a_seen"] | (R["feather_b"] & nd.binary_dilation(R["feather_a_seen"], iterations=10))
    dz = poly(M.shape, DOWN_ZONE)
    R["down"] = M & dz & ~red & ~fea & (s < 0.55)
    R["down"] = nd.binary_opening(R["down"], iterations=1)
    # the bundle (with the red cords lying along its sides)
    core_poly = poly(M.shape, CORE_POLY)
    R["core_poly"] = core_poly
    hang = ((path_dist(cols, rows, cl) < CORD_RAD + 3.0) | (path_dist(cols, rows, cr) < CORD_RAD + 3.0)) & band
    R["hang"] = hang
    side_red = red & nd.binary_dilation(core_poly, iterations=12) & (rows > 262) & (rows < 530) & ~hang
    R["core"] = (core_poly & nd.binary_dilation(M, iterations=2)) | side_red
    # everything else on the left and at the top: the heather, the grass and the twigs that fan out of the bundle
    taken = np.zeros(M.shape, bool)
    for k in ("loop", "topbind", "xbind", "lowknot", "stoneknot", "beadknot_t", "beadknot_b", "bellknot", "cord_l",
              "cord_r", "bead", "bell", "lash", "stone", "feather_a", "feather_b", "down", "core"):
        taken |= R[k]
    taken |= hang | nd.binary_dilation(R["bead"] | R["bell"], iterations=2)
    fan = M & ~taken & (rows > 130) & (rows < 870) & (cols < 700)
    fan = nd.binary_opening(fan, iterations=1)
    lab, n = nd.label(fan)
    sz = nd.sum(fan, lab, range(1, n + 1))
    big = np.zeros(n + 1, bool); big[1:] = sz >= 25
    fan = big[lab]
    R["fan"] = fan
    # heather: the pink florets and the olive stems that carry them (colour, cleaned)
    H2, S2, V2 = hsv_of(img, 1.2)
    pink = ((H2 > 290) | (H2 < 14)) & (S2 > 0.12) & (V2 > 0.22)
    gold = (H2 >= 26) & (H2 < 55) & (S2 > 0.42) & (V2 > 0.33)
    olive = (H2 >= 40) & (H2 < 90) & (S2 > 0.25) & (V2 <= 0.45) & ~gold
    hz = (cols < 562) & (rows > 318) & (rows < 790)
    he = fan & (pink | olive) & hz
    he = nd.median_filter(he.astype(np.uint8), size=5).astype(bool) & fan
    lab, n = nd.label(he)
    sz = nd.sum(he, lab, range(1, n + 1))
    keep = np.zeros(n + 1, bool); keep[1:] = sz >= 40
    he = keep[lab]
    small_holes = nd.binary_fill_holes(he) & ~he
    lab, n = nd.label(small_holes)
    sz = nd.sum(small_holes, lab, range(1, n + 1))
    fill = np.zeros(n + 1, bool); fill[1:] = sz < 30
    he = (he | fill[lab]) & fan
    R["heather"] = he
    rest = fan & ~he
    # where a grass blade or twig passes behind a narrow heather sprig it is carried on underneath (hidden)
    disk = lambda r: (np.hypot(*np.mgrid[-r:r + 1, -r:r + 1]) <= r)
    rest_fill = rest | (nd.binary_closing(rest, structure=disk(3)) & he)
    R["rest"], R["rest_fill"] = rest, rest_fill
    R["rest_comp"] = merge_small(rest_fill, 150)
    R["heather_comp"] = merge_small(he, 60)
    return R


def merge_small(mask, min_px):
    """Label the separate pieces of a mask (8-connected); pieces smaller than min_px join the nearest big one."""
    lab, n = nd.label(mask, structure=np.ones((3, 3)))
    if n == 0:
        return lab
    sz = nd.sum(mask, lab, range(1, n + 1))
    bigl = np.zeros(n + 1, bool); bigl[1:] = sz >= min_px
    if not bigl[1:].any():
        return lab
    bl = np.where(bigl[lab], lab, 0)
    idx = nd.distance_transform_edt(bl == 0, return_distances=False, return_indices=True)
    near = bl[idx[0], idx[1]]
    out = np.where(mask, np.where(bigl[lab], lab, near), 0)
    u = np.unique(out[out > 0]); remap = np.zeros(out.max() + 1, np.int32); remap[u] = np.arange(1, len(u) + 1)
    return remap[out]


def debug_regions(img, M, R):
    pal = {"loop": (255, 40, 40), "topbind": (255, 140, 0), "xbind": (255, 200, 0), "lowknot": (255, 255, 0),
           "stoneknot": (200, 255, 0), "beadknot_t": (0, 255, 120), "beadknot_b": (0, 255, 200),
           "bellknot": (0, 200, 255), "cord_l": (255, 0, 255), "cord_r": (160, 0, 255), "bead": (255, 255, 255),
           "bell": (255, 215, 0), "lash": (255, 0, 120), "stone": (120, 120, 160), "feather_a": (100, 180, 255),
           "feather_b": (60, 100, 200), "down": (230, 230, 230), "core": (120, 70, 30)}
    out = (img * 0.35).astype(np.float32)
    for k, c in pal.items():
        m = R[k]
        out[m] = 0.45 * out[m] + 0.55 * np.array(c)
    o = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(o)
    for k in ("cord_l_path", "cord_r_path"):
        d.line([tuple(p) for p in R[k]], fill=(0, 255, 0), width=1)
    for q in (QUILL_A, QUILL_B):
        d.line([tuple(p) for p in q], fill=(0, 255, 255), width=1)
    o.crop((300, 0, 920, 1200)).save(os.path.join(SCR, "dbg_regions.png"))
    rng = np.random.default_rng(3)
    out = (img * 0.25).astype(np.float32)
    for key, base in (("rest_comp", None), ("heather_comp", (255, 80, 255))):
        lab = R[key]
        for i in range(1, lab.max() + 1):
            c = rng.integers(60, 255, 3) if base is None else np.array(base) * rng.uniform(0.5, 1.0)
            m = lab == i
            out[m] = 0.3 * out[m] + 0.7 * c
    out[R["core"]] = 0.5 * out[R["core"]] + 0.5 * np.array([120, 70, 30])
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).crop((300, 120, 720, 880)).resize((840, 1520), Image.NEAREST).save(
        os.path.join(SCR, "dbg_fan.png"))
    print("rest pieces", R["rest_comp"].max(), "heather pieces", R["heather_comp"].max())


def main():
    os.makedirs(SCR, exist_ok=True)
    img = load(REL)
    M = ward_mask(img)
    R = regions(img, M)
    if MODE == "seg":
        debug_regions(img, M, R)
        return


if __name__ == "__main__":
    main()
