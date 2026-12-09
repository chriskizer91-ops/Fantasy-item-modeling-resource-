"""U1 The Broken Watchtower: sculpt, paint, bake. The second building, the first round one.

HOW HIS PICTURES WERE READ (all in collections/altar-pieces-and-places/art/; the background is dark plum)

  exterior-four-views.png   FRONT (top left) and REAR (top right): straight-on elevations of the tower.
  side-views-left-and-right.png   LEFT SIDE and RIGHT SIDE (the same pixels as the bottom half of the four-views
                            sheet). All four views are drawn to one scale and share their rows: the ground, the
                            three carved bands and the top line up within 6 pixels. So there is one ruler:
                              across: 56.25 pixels a metre (the tower is 360 px across at the door's middle
                                      height, and that is set to 6.4 m, below);
                              up:     row 913 is the ground at the foot of the steps, row 880 the threshold,
                                      row 20 the top of the highest stub; 56.25 px a metre, except between the
                                      threshold and the bottom band (rows 880 to 797), which is drawn 1.17 times
                                      taller in the model because the door is made person-sized (below).
                            Each view's three bands (their middle rows: front 777, 453, 289; right 776, 454, 282;
                            rear 778, 450, 284; left 777, 448, 283) are pinned to the same heights, so the stone
                            courses run level all the way round.
                            Each view paints the quarter of the tower that faces it (45 degrees each side of its
                            middle), blended over 10 degrees where two quarters meet, and each view's colours are
                            evened out toward the others' at each height so the seams don't show.
                            A point on the wall at angle t (from the door, toward the right side) and radius R is
                            at column  middle + 56.25 * R * sin(t - the view's own angle).
  u1-out-the-broken-watchtower.png   the main painting, from the front-left, a little above. It is the "same
                            angle" check. It draws no door: the front view's door is used.
  interior-four-walls.png   FRONT·ENTRY, LEFT, BACK, RIGHT inside walls, each a flat strip of the round wall.
                            They paint the inside of the wall: each one its quarter, at its own scale (top two
                            71.7 px a metre, bottom two 77.8; floor rows 440 and 955), with the stone kept its
                            own shape (the same scale across and up). The inside door and its columns come from
                            FRONT·ENTRY, the big arched recess with its shelves and stone table from RIGHT, the
                            ivy that hangs down the walls from the strips where two pictures meet.
  empty-interior.png        the empty room from the doorway: paints the floor and its chalk moon circle (un-
                            perspectived with a warp fitted to the circle and the foot of the back wall), and the
                            stair's treads and risers.
  u1-in-the-broken-watchtower.png   the furnished room: not modelled (the furniture is not part of this job).

  Breach    a wide ragged HOLE in the front-left of the wall (FRONT view and main painting; all three outside
            views draw the wall standing on above it, with a slit window): from about 22 to 108 degrees left of
            the door, its sill 4.4 to 5.0 m up, its top 10.4 to 11.4 m up. Every edge steps in or out block by
            block (0.42 m courses). Through it the shaft's inside wall is the warm brown stone his outside views
            paint there, laid block by block from the main painting's inside of the breach, glowing amber round
            its windows; near the top it cools back to the lilac grey stone the main painting shows inside the
            broken top.
  Windows   the slit windows are where the four views draw them, each read at three times size from its glowing
            sill to its tip: front at 14 degrees (3.84 to 5.15 m and 5.86 to 7.30 m: two slits with 0.7 m of wall
            between) and 28; rear at 166, 179, -170, -179; right side at 85, 99 (two), 105; left side at -48 (a
            short one below the breach); and one above the breach at -26 (FRONT view, main painting). They go
            right through the wall, wider inside (0.5 m) than outside (0.21 m), with a warm glowing pane painted
            from the front view's lowest slit.
  Hidden faces  the broken edges and tops of the wall, the sides of the door and windows through the wall, the
            stair's open side and the outside steps are painted block by block from his plain lilac-grey wall
            stone (FRONT and REAR views, the ivy, moss, windows and trees left out); the stair's underside from the
            warm stone of the breach. The stair's side and underside glow a little so they never go black.
  Niche     above the door and to the right (18 to 44 degrees, 11.8 to 13.4 m), from the FRONT view; the bowl's
            violet flame glows.
  Recess    the big arched recess with two stone shelves and a stone table is on the right inside (96 to 136
            degrees), from the inside RIGHT picture, moved round so it misses the slit window at 84 degrees.
  Stair     starts on the floor at -50 degrees (left of the door, inside) and climbs round the wall with the angle
            falling: the left wall, the back, the right, over the door, and breaks off 9.1 m up at -378 degrees,
            just past the breach's right-hand edge, so it is seen through the breach. His FRONT view draws it
            much steeper (5.5 to 8.5 m on the back-left wall, too steep to climb) and his inside LEFT picture
            ends it about 3.5 m up; the outside decides, at a pitch a person can climb.
  Trees     the FRONT, RIGHT and REAR views give the trunk lines and crown boxes (see the props section);
            the top tree grows out of the wall top above the breach (-60 degrees), as the FRONT view, the main
            painting and the REAR view draw it. Twisted trunks, curving branches, thin twigs, and round airy crowns
            of many small sprays of his brightest blossom (which glows a little, as his does).
  Ground    a heap of tumbled stone and moss against the wall's foot, highest (1.4 m) under the breach and 0.75 m
            elsewhere, with 26 big fallen blocks and 22 small ones on it; the straight path to the steps stays
            flat and clear.

  Where the outside and inside pictures disagree, the OUTSIDE decides the shape and the inside is painted to fit:
  the inside pictures draw the wall ending in sky about 4.9 m up and the windows lower down; the outside makes
  the tower 16.1 m tall with its slit windows where the outside views put them. The breach is where the FRONT
  view and the main painting put it (front-left); the LEFT and REAR views draw it further round toward the back.

  SIZE (PROPOSAL; Christopher, Dec 9 2026: rooms should feel bigger from now on): the round room inside is 5.0 m
  across, the wall 0.7 m thick at the door, so the tower is 6.4 m across there. The tower's shape and proportions
  are his: 16.1 m to the top of the highest stub (not the 21 to 23 m first guessed: his views draw the tower 2.5
  times as tall as it is wide). The door is person-sized instead of as big as it would come out: his door is
  shrunk about its bottom middle to 1.21 m wide, 1.96 m to where the arch starts and 2.56 m to its crown, with its
  columns and arch shrunk with it; the wall round it is his wall stone. The floor inside is 0.6 m above the ground
  at the foot of the steps (three steps of 0.2 m). The stair: treads 1.1 m wide at the foot and 1.0 m at the
  broken end (the wall leans in as it rises), 0.185 m risers, 0.25 m going on the walking line.

  Nodes     house (the tower, floor, stair, recess, niche), roof (the two fallen beams across the top),
            door and door_2 (the two door leaves, each turning on its own hinge), props (trees, fallen blocks,
            the leaning slab), ground (the mound and the steps).
  Origin    middle of the round floor plan, at the outside ground at the foot of the steps; +Y up; the door
            faces +Z; the breach is toward -X/+Z (left of the door, seen from outside).
"""
import os, sys, time, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L, bld as B
from cutout import save_cutout

NAME, TITLE = "u1-the-broken-watchtower", "The Broken Watchtower"
QUICK = os.environ.get("QUICK") == "1"
SK = 2.6 if QUICK else float(os.environ.get("SK", "1.5"))   # sculpt spacing multiplier (1.5: about 2.5 million triangles)
TEX_BIG = int(os.environ.get("TEX", "1024" if QUICK else "4096"))
TEX_SMALL = TEX_BIG // 2
# U1_PREVIEW=1: write the GLB and the numbers to /home/claude/work/ruins01/u1/preview/ (not the models folder) and leave
# the cutouts alone; used while a finished model in the models folder must not be touched.
PREVIEW = os.environ.get("U1_PREVIEW") == "1"
if PREVIEW:
    kit.OUTROOT = kit.STATS = "/home/claude/work/ruins01/u1/preview"
WORK = "/home/claude/work/ruins01"
t0 = time.time()
rng = np.random.default_rng(11)
D2R = np.pi / 180

# ------------------------------------------------------------------ size (PROPOSAL)
PPM = 56.25                       # pixels a metre in the outside views
DK = 1.17                         # the door and its surround are drawn this much bigger than in his view
FLOOR = 0.60                      # inside floor and threshold, above the ground at the foot of the steps
R0 = 3.0                          # face coordinates: u = angle (radians) x R0


def y_of_row(row):
    """The front view's rows -> height in metres (the canonical ruler)."""
    row = np.asarray(row, float)
    return np.where(row >= 880, (913 - row) / 55.0,
                    np.where(row >= 797, FLOOR + (880 - row) / (PPM / DK), 2.326 + (797 - row) / PPM))


def row_of_y(y):
    y = np.asarray(y, float)
    return np.where(y <= FLOOR, 913 - y * 55.0,
                    np.where(y <= 2.326, 880 - (y - FLOOR) * (PPM / DK), 797 - (y - 2.326) * PPM))


BAND_Y = [float(y_of_row(r)) for r in (777, 453, 289)]                     # middles of the three outside bands
BANDS = [(2.326, 3.037), (8.157, 8.725), (11.06, 11.66)]                     # bottom and top of each band (m)
TOP = float(y_of_row(20))                                                    # the highest stub: 16.1 m

# outside radius: read off the four views' outlines (half the width in pixels / 56.25), widening to the foot
_RY = [-0.6, 0.0, 0.6, 1.0, 1.85, 2.26, 2.63, 3.16, 4.05, 5.83, 8.41, 11.16, 17.0]
_RR = [3.50, 3.47, 3.34, 3.27, 3.20, 3.164, 3.147, 3.022, 2.933, 2.898, 2.844, 2.809, 2.78]
def R_out(y):
    return np.interp(np.asarray(y, float), _RY, _RR)
def R_in(y):
    """Inside radius: 2.5 m at the floor (a room 5.0 m across), the wall thinning a little upward."""
    return 2.5 - 0.01 * np.maximum(np.asarray(y, float) - FLOOR, 0)


# the door (in metres, x across the front, y up)
DOOR = dict(x=0.603, y0=FLOOR, spring=FLOOR + 1.96, crown=FLOOR + 2.56)
DOOR_PIC = (429.0, 880.0)                     # his door's bottom middle in the front view (column, row)
def door_pic(x, y):
    """A point of the door and its surround -> the front view's pixel, his door shrunk about its bottom middle."""
    return DOOR_PIC[0] + np.asarray(x) * PPM / DK, DOOR_PIC[1] - (np.asarray(y) - FLOOR) * PPM / DK

# the stair: starts on the floor at the left (-50 degrees), climbs round the wall to the right (the angle falling)
STAIR = dict(t0=-50.0, dt=7.2, rise=0.185, n=46, r0=1.4, r1=2.5, soffit=0.42)
def stair_h(t):
    """Top of the tread at angle t (degrees, unwrapped downward from -50)."""
    i = np.floor((STAIR["t0"] - np.asarray(t, float)) / STAIR["dt"])
    return FLOOR + (i + 1) * STAIR["rise"]

# the slit windows: (angle in degrees, bottom, top in metres), read off the four views
# (each read off its view at three times size: the sill row and the tip row of the glowing slit; the FRONT view's
# two middle slits are 0.7 m of wall apart: 3.84 to 5.15 m and 5.86 to 7.30 m)
SLITS = [(28, 8.9, 10.5), (14, 5.86, 7.30), (14, 3.84, 5.15),                       # front
         (166, 11.9, 13.25), (179, 8.9, 10.3), (-170, 5.4, 6.8), (-179, 3.2, 4.6),  # rear
         (99, 11.95, 13.4), (99, 9.0, 10.45), (105, 5.9, 7.35), (85, 3.35, 4.75),    # right
         (-48, 3.15, 3.85),                                                          # left (below the breach)
         (-26, 12.2, 13.3)]                                                          # above the breach (FRONT, main)
SLIT_W, SLIT_WIN = 0.21, 0.50                 # width at the outside face, and at the inside face (splayed)
NICHE = dict(t0=18.5, t1=44.0, y0=11.80, spring=12.85, crown=13.38, depth=0.30)
RECESS = dict(t0=96.0, t1=136.0, y0=FLOOR + 0.02, spring=FLOOR + 3.0, crown=FLOOR + 3.8, depth=0.40)

# ------------------------------------------------------------------ the broken top and the breach
# The breach, as his FRONT view and main painting draw it: a wide ragged hole in the front-left of the wall (not a
# slot open to the sky). Its near edge (by the ivy) is about 22 degrees left of the door, its far edge about 108
# degrees (where the wall turns away out of sight in the FRONT view); its sill is 4.4 to 5.0 m up and its top
# 10.4 to 11.4 m up, and the wall stands on above it to the crown (with a slit window, as all three of his outside
# views draw it). Every edge steps block by block (0.42 m courses, blocks 0.25 to 0.5 m long), at random, as his
# views draw them.
# Crown heights round the top (degrees -> metres, from -70 round to 290), read off the four views' outlines and the
# main painting; the crown is then broken up block by block (see outline()).
CROWN = [(-70, -62, 12.7), (-62, -50, 13.0), (-50, -36, 13.4), (-36, -19, 13.7), (-19, -4, 13.9), (-4, 15, 14.5),
         (15, 35, 15.3), (35, 56, 14.4), (56, 75, 16.0), (75, 90, 14.8), (90, 107, 14.4), (107, 120, 14.0),
         (120, 135, 15.5), (135, 138, 14.0), (138, 167, 15.2), (167, 186, 14.6), (186, 200, 14.3), (200, 213, 13.8),
         (213, 226, 13.3), (226, 238, 12.8), (238, 248, 12.3), (248, 262, 11.9), (262, 276, 12.2), (276, 290, 12.5)]
BREACH_NEAR, BREACH_FAR = -22.0, -108.0
BREACH_BOTTOM = [(-22, 5.0), (-30, 4.8), (-40, 4.55), (-50, 4.45), (-60, 4.4), (-70, 4.6), (-80, 4.75), (-92, 4.5),
                 (-102, 4.6), (-112, 4.8)]
BREACH_TOP = [(-22, 11.3), (-35, 11.4), (-50, 11.1), (-65, 10.9), (-80, 10.8), (-95, 10.6), (-112, 10.4)]
SEAM = -70.0                       # where the round wall is cut open for its face coordinates (in the breach)
COURSE = 0.42                      # the stone courses, for the broken edges
# the crown keeps clear of what stands under it: (from, to degrees, lowest the crown may come there)
CROWN_FLOOR = [(10, 52, 14.25), (-16, -4, 13.2), (145, 155, 13.5), (107, 117, 12.2), (200, 210, 12.9),
               (-32, -20, 13.75), (160, 172, 13.8), (93, 105, 13.95)]


def _prof(tab, t):
    tab = np.array(tab, float); o = np.argsort(tab[:, 0])
    return np.interp(t, tab[o, 0], tab[o, 1])


def outline(bottom):
    """The wall's outline in face coordinates (u = angle x R0, v = height), counter-clockwise, cut open at
    -70 degrees in the middle of the breach (the cut runs up the wall below and above the hole). The broken edges
    step block by block, with a little randomness, as his views draw them; the crown's blocks are broken off at
    slants and a few are knocked down to stubs. Edges are kept under 0.3 so the inside and outside faces of the
    wall share their edge points (their tops and broken edges are joined by caps)."""
    r = np.random.default_rng(5)
    def edge(base, lo, hi, y0, y1):
        """a broken side edge going up from y0 to y1: [(y, t)] stepping a block in or out each course"""
        out = []; off = 0.0; y = y0
        while y < y1 - 1e-6:
            out.append((y, base + off))
            y = min(y + (COURSE if r.random() < 0.75 else COURSE / 2), y1)
            off = float(np.clip(0.55 * off + r.choice([-7.0, -4.0, 0.0, 0.0, 4.0, 7.0]), lo - base, hi - base))
        out.append((y1, out[-1][1]))
        return out
    def blocks(t0, t1, prof, steps, wmin=5.0, wmax=9.5):
        """blocks from t0 to t1 (degrees, increasing): [(ta, tb, y)]"""
        out = []; t = t0
        while t < t1 - 1e-6:
            w = r.uniform(wmin, wmax); tb = min(t + w, t1)
            if t1 - tb < 2.5:
                tb = t1
            out.append((t, tb, float(_prof(prof, (t + tb) / 2)) + float(r.choice(steps))))
            t = tb
        return out
    yb_far, yb_near = _prof(BREACH_BOTTOM, BREACH_FAR), _prof(BREACH_BOTTOM, BREACH_NEAR)
    yt_far, yt_near = _prof(BREACH_TOP, BREACH_FAR), _prof(BREACH_TOP, BREACH_NEAR)
    far = edge(BREACH_FAR, -116.0, -100.0, yb_far, yt_far)
    near = edge(BREACH_NEAR, -27.0, -18.5, yb_near, yt_near)
    bot = blocks(far[0][1], near[0][1], BREACH_BOTTOM, [-0.21, 0.0, 0.0, 0.21])
    top = blocks(far[-1][1], near[-1][1], BREACH_TOP, [-0.42, -0.21, 0.0, 0.0, 0.21])
    # the right-hand piece (angles below -70 are written +360) and the left-hand piece of the bottom and top
    def split(bl):
        rgt = [(max(a, -1e9) + 360, min(b, SEAM) + 360, y) for a, b, y in bl if a < SEAM]
        lft = [(max(a, SEAM), b, y) for a, b, y in bl if b > SEAM]
        return rgt, lft
    bot_r, bot_l = split(bot); top_r, top_l = split(top)
    pts = [(SEAM, bottom), (SEAM + 360, bottom)]
    for a, b, y in bot_r[::-1]:                                       # sill, right piece, going left
        pts += [(b, y), (a, y)]
    for (y, t), (y2, _) in zip(far[:-1], far[1:]):                    # far edge, going up
        pts += [(t + 360, y), (t + 360, y2)]
    for a, b, y in top_r:                                             # top of the hole, right piece, going right
        pts += [(a, y), (b, y)]
    # the crown, from 290 round to -70, each block broken off at a slant, a few knocked down to stubs
    for a, b, h in CROWN[::-1]:
        k = max(1, int(round((b - a) / r.uniform(5.5, 9.0))))
        edges = np.linspace(b, a, k + 1)
        for e0, e1 in zip(edges[:-1], edges[1:]):
            dh = float(r.choice([-COURSE, -COURSE / 2, 0.0, 0.0, 0.0, COURSE / 2, COURSE]))
            if r.random() < 0.14:
                dh -= r.uniform(0.55, 0.9)                            # a block knocked down to a stub
            lo = max([f for f0, f1, f in CROWN_FLOOR if f0 - 3 < (e0 + e1) / 2 < f1 + 3] + [0.0])
            hl = max(h + dh + r.uniform(-0.13, 0.13), lo); hr = max(h + dh + r.uniform(-0.13, 0.13), lo)
            hm = max(0.5 * (hl + hr) + r.uniform(-0.10, 0.12), lo)
            pts += [(e0, hl), (0.5 * (e0 + e1), hm), (e1, hr)]
    for a, b, y in top_l:                                             # top of the hole, left piece, going right
        pts += [(a, y), (b, y)]
    for (y2, _), (y, t) in zip(near[::-1][:-1], near[::-1][1:]):      # near edge, going down
        pts += [(t, y2), (t, y)]
    for a, b, y in bot_l[::-1]:                                       # sill, left piece, going left
        pts += [(b, y), (a, y)]
    pts += [(SEAM, pts[-1][1])]
    P = np.array(pts, float)
    P[:, 0] *= D2R * R0
    keep = np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1e-6]      # drop repeated points
    P = P[keep]
    if np.linalg.norm(P[-1] - P[0]) < 1e-6:
        P = P[:-1]
    # break every edge of the top and the breach into pieces under 0.3 (the inside and outside faces then share them)
    out = [P[0], P[1]]
    for a, b in zip(P[1:], np.r_[P[2:], P[:1]]):
        n = max(1, int(np.ceil(np.linalg.norm(b - a) / 0.28)))
        if abs(a[1] - bottom) < 1e-6 and abs(b[1] - bottom) < 1e-6:
            n = 1
        if (abs(a[0] - SEAM * D2R * R0) < 1e-6 and abs(b[0] - SEAM * D2R * R0) < 1e-6) or \
           (abs(a[0] - (SEAM + 360) * D2R * R0) < 1e-6 and abs(b[0] - (SEAM + 360) * D2R * R0) < 1e-6):
            n = 1                                                            # the cut-open seam: face2d breaks it
        for k in range(1, n + 1):
            out.append(a + (b - a) * k / n)
    out = np.array(out[:-1])
    return out


def is_cap_edge(a, b, bottom):
    """True for the edges of the top and the breach (not the bottom, not the cut-open seam)."""
    if abs(a[1] - bottom) < 1e-6 and abs(b[1] - bottom) < 1e-6:
        return False
    for s in (SEAM, SEAM + 360):
        u = s * D2R * R0
        if abs(a[0] - u) < 1e-6 and abs(b[0] - u) < 1e-6:
            return False
    return True


def wall_top_at(t):
    """The height of the wall's top at angle t (degrees), from the outline: used to keep things on the wall."""
    P = OUTLINE_OUT
    th = np.mod(np.asarray(t, float) - SEAM, 360) + SEAM
    out = np.full(np.shape(th), -1.0)
    u = th * D2R * R0
    for a, b in zip(P, np.roll(P, -1, 0)):
        if not is_cap_edge(a, b, -0.3):
            continue
        lo, hi = min(a[0], b[0]), max(a[0], b[0])
        if hi - lo < 1e-9:
            continue
        s = (u >= lo) & (u <= hi)
        y = a[1] + (u - a[0]) / (b[0] - a[0]) * (b[1] - a[1])
        out = np.where(s, np.maximum(out, y), out)
    return out


OUTLINE_OUT = outline(-0.30)
OUTLINE_IN = outline(FLOOR - 0.05)


def wall_here(t, y):
    """Is there wall at angle t (degrees), height y? (below the breach bottom, or under the top)."""
    th = np.mod(np.asarray(t, float) - SEAM, 360) + SEAM
    yy = np.asarray(y, float) + 0 * th
    P = np.c_[th.ravel() * D2R * R0, yy.ravel()]
    return B.inpoly(P, [OUTLINE_OUT]).reshape(np.shape(th))


# ------------------------------------------------------------------ pictures and rulers
REF = "refs/u1-the-broken-watchtower/"
FOUR = B.Picture(REF + "exterior-four-views.png")
SIDE = B.Picture(REF + "side-views-left-and-right.png")
INS = B.Picture(REF + "interior-four-walls.png", mask=False)
EMPTY = B.Picture(REF + "empty-interior.png", mask=False)
MAIN = B.Picture("u1-out-the-broken-watchtower.png")
if not PREVIEW:
    save_cutout("u1-front", FOUR.img[0:960, 60:800], FOUR.fg[0:960, 60:800])
    save_cutout("u1-rear", FOUR.img[0:960, 760:1500], FOUR.fg[0:960, 760:1500])
    save_cutout("u1-left", SIDE.img[0:960, 40:700], SIDE.fg[0:960, 40:700])
    save_cutout("u1-right", SIDE.img[0:960, 800:1480], SIDE.fg[0:960, 800:1480])
    save_cutout("u1-main-three-quarter", MAIN.img, MAIN.fg)

# each outside view: its picture, the column of the tower's middle, the angle it looks from, its bands' rows
VIEWS = {"front": dict(pic=FOUR, cx=430.0, a=0.0, bands=(777, 453, 289)),
         "right": dict(pic=SIDE, cx=1129.0, a=90.0, bands=(776, 454, 282)),
         "rear": dict(pic=FOUR, cx=1085.0, a=180.0, bands=(778, 450, 284)),
         "left": dict(pic=SIDE, cx=421.0, a=-90.0, bands=(777, 448, 283))}
for v in VIEWS.values():
    d = np.array(v["bands"], float) - (777, 453, 289)
    v["dy"] = (np.r_[0.0, BAND_Y, 30.0], np.r_[0.0, d, d[-1]])


def view_row(v, y):
    return row_of_y(y) + np.interp(y, *v["dy"])


def view_col(v, t, R):
    """t in degrees; R the radius of the point."""
    return v["cx"] + PPM * R * np.sin((t - v["a"]) * D2R)


def wrap180(d):
    return (np.asarray(d, float) + 180) % 360 - 180


def view_weight(a, t, half=45.0, blend=5.0):
    return 1 - B.smoothstep(half - blend, half + blend, np.abs(wrap180(t - a)))


def poly_mask(shape, polys):
    from PIL import ImageDraw
    im = Image.new("L", (shape[1], shape[0]), 0); d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon([tuple(map(float, q)) for q in p], fill=255)
    return np.asarray(im) > 0


def hsv(img):
    a = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("HSV")).astype(np.float32)
    return a[..., 0] * 360 / 255, a[..., 1] / 255, a[..., 2] / 255


def leafy(img):
    """Pixels that are leaves or flowers rather than stone: the maroon and olive ivy leaves, pale and pink
    flowers among them, the dark stems (his stone is a low-saturation lilac grey)."""
    h, s, v = hsv(img)
    maroon = ((h > 320) | (h < 14)) & (s > 0.42) & (v > 0.12)
    olive = (h >= 14) & (h < 160) & (s > 0.40) & (v > 0.10) & (v < 0.80)
    pink = (h > 270) & (h <= 320) & (s > 0.20) & (v > 0.45)
    return maroon | olive | pink


# Things drawn in front of the wall in a view, or drawn where this model has something else, are replaced by
# the wall stone next to them in a copy of the view (never his file): the trees (they are modelled), the door
# and its surround and the niche (painted straight from his door and niche instead), the slit windows (they
# are real openings), and in the LEFT view the breach, which it draws further back than the FRONT view does.
DOOR_SURROUND = None      # filled in below (door coordinates)


def arch_outline(x0, x1, y0, ys, yc, n=24):
    return B.arch_poly(x0, x1, y0, ys, yc, n)


def surround_poly():
    """The door's columns and moulded arch (and the gold cross on its crown), in door metres."""
    a = arch_outline(-1.30, 1.28, FLOOR, FLOOR + 1.95, FLOOR + 3.12, 30)
    a = a[[0, 1] + list(range(2, len(a)))]
    top = a[2:]
    k = np.argmax(top[:, 1])
    cross = [[0.25, top[k, 1] - 0.05], [0.25, FLOOR + 3.40], [-0.25, FLOOR + 3.40], [-0.25, top[k, 1] - 0.05]]
    return np.r_[a[:2], top[:k], cross, top[k + 1:]]


DOOR_SURROUND = surround_poly()
NICHE_PIC = np.array([(456, 274), (557, 274), (557, 198), (549, 174), (532, 156), (516, 150), (516, 116),
                      (496, 116), (496, 150), (480, 157), (464, 174), (456, 198)], float)

TREES_PIC = {
    "front": [[(490, 495), (680, 495), (680, 625), (632, 625), (632, 905), (528, 905), (528, 625), (490, 625)],
              [(180, 15), (420, 15), (420, 140), (340, 140), (330, 215), (280, 215), (270, 140), (180, 140)]],
    "rear": [[(880, 505), (1100, 505), (1100, 630), (1045, 630), (1045, 905), (928, 905), (928, 630), (880, 630)],
             [(1110, 15), (1330, 15), (1330, 160), (1240, 160), (1230, 215), (1170, 215), (1160, 160), (1110, 160)]],
    "right": [[(905, 505), (1150, 505), (1150, 630), (1078, 630), (1078, 905), (955, 905), (955, 630), (905, 630)],
              [(1085, 25), (1295, 25), (1295, 165), (1215, 165), (1210, 195), (1170, 195), (1165, 165), (1085, 165)]],
    "left": [[(105, 15), (345, 15), (345, 160), (270, 160), (265, 215), (220, 215), (215, 160), (105, 160)],
             [(180, 135), (378, 135), (378, 705), (180, 705)]]}          # the left view's breach
IVY_PIC = {
    "front": [[(318, 190), (428, 190), (432, 700), (428, 908), (192, 908), (198, 700), (312, 700)]],
    "rear": [[(895, 165), (975, 165), (975, 885), (895, 885)], [(1175, 195), (1320, 195), (1320, 860), (1175, 860)]],
    "right": [[(1168, 140), (1268, 140), (1268, 885), (1168, 885)], [(905, 640), (1010, 640), (1010, 880), (905, 880)]],
    "left": [[(335, 185), (478, 185), (478, 885), (335, 885)]]}


def slit_boxes(vn):
    v = VIEWS[vn]; out = []
    for t, y0, y1 in SLITS:
        d = wrap180(t - v["a"])
        if abs(d) > 70:
            continue
        R = R_out((y0 + y1) / 2); c = view_col(v, t, R); hw = (0.20 * np.cos(d * D2R) + 0.03) * PPM + 3
        r0, r1 = view_row(v, y1 + 0.25), view_row(v, y0 - 0.12)
        out.append([(c - hw, r0), (c + hw, r0), (c + hw, r1), (c - hw, r1)])
    return out


VIEWS_BANDS = {k: v["bands"] for k, v in VIEWS.items()}
VIEWS_CX = {k: v["cx"] for k, v in VIEWS.items()}


def wall_copy(pic, names):
    polys = []
    for vn in names:
        polys += TREES_PIC[vn] + slit_boxes(vn)
        if vn == "front":
            sp = np.c_[door_pic(DOOR_SURROUND[:, 0] * 1.04, FLOOR + (DOOR_SURROUND[:, 1] - FLOOR) * 1.02)]
            polys += [sp, NICHE_PIC]
    repl = poly_mask(pic.fg.shape, polys)
    # every warm glowing window his views draw (the model's own slit windows are cut where the list says),
    # but not the gold of the carved bands
    h, s_, v_ = hsv(pic.pic)
    glow = (h > 18) & (h < 50) & (s_ > 0.5) & (v_ > 0.6)
    rows = np.arange(pic.fg.shape[0])[:, None]
    for vn in names:
        for b in VIEWS_BANDS[vn]:
            glow &= ~((rows > b - 26) & (rows < b + 26) & (np.abs(np.arange(pic.fg.shape[1])[None] - VIEWS_CX[vn]) < 190))
    glow = nd.binary_opening(glow, iterations=1)
    glow = nd.binary_dilation(glow, iterations=5)
    repl |= glow
    mask = pic.fg & ~nd.binary_dilation(repl, iterations=2)
    return B.OnlyFrom(pic, mask, period=(54, 27)), repl


W_FOUR, REPL_FOUR = wall_copy(FOUR, ["front", "rear"])
W_SIDE, REPL_SIDE = wall_copy(SIDE, ["left", "right"])
for vn, v in VIEWS.items():
    v["W"] = W_FOUR if v["pic"] is FOUR else W_SIDE
    ivy = poly_mask(v["pic"].fg.shape, IVY_PIC[vn]) & v["pic"].fg
    lf = (leafy(v["pic"].pic) & ivy).astype(np.float32)
    v["leaf"] = np.clip(nd.gaussian_filter(lf, 4.0) * 1.6, 0, 1) * ivy
v_leaf_all = {}
for nm_, pic_ in (("FOUR", FOUR), ("SIDE", SIDE)):
    acc = np.zeros(pic_.fg.shape, np.float32)
    for vn, v in VIEWS.items():
        if v["pic"] is pic_:
            acc = np.maximum(acc, v["leaf"])
    v_leaf_all[nm_] = acc
for v in VIEWS.values():
    v["leaf"] = v_leaf_all["FOUR" if v["pic"] is FOUR else "SIDE"]
print(f"pictures {time.time() - t0:.0f} s")

STONE = [(0.015, 0.12, 0.028), (0.005, 0.025, 0.005)]      # stone relief: (small, big, amount) in metres
STONE_IN = [(0.004, 0.03, 0.005)]       # inside: only the fine grain from his picture (the blocks are made below)
DOOR_REL = [(0.004, 0.03, 0.008), (0.002, 0.01, 0.002)]


def band_bump(y):
    """The three carved bands stand 7 cm proud of the wall, with rounded edges."""
    out = np.zeros_like(np.asarray(y, float))
    for y0, y1 in BANDS:
        out += 0.07 * (B.smoothstep(y0, y0 + 0.06, y) - B.smoothstep(y1 - 0.06, y1, y))
    return out


# colour levelling: each view's average colour at each height is moved toward the average of all four
def _level():
    ys = np.arange(-0.2, 16.6, 0.1); means = {}
    for vn, v in VIEWS.items():
        ts = np.arange(v["a"] - 40, v["a"] + 41, 1.5)
        T, Y = np.meshgrid(ts, ys, indexing="ij")
        c = view_col(v, T, R_out(Y)); r = view_row(v, Y)
        C = v["W"].colour(c.ravel(), r.ravel()).reshape(len(ts), len(ys), 3)
        ok = (wall_here(T, Y) & (L.bilinear(v["leaf"], c.ravel(), r.ravel()).reshape(T.shape) < 0.2))
        m = np.full((len(ys), 3), np.nan)
        for j in range(len(ys)):
            if ok[:, j].sum() > 5:
                m[j] = np.median(C[ok[:, j], j], 0)
        good = ~np.isnan(m[:, 0])
        for ch in range(3):
            m[:, ch] = np.interp(np.arange(len(ys)), np.nonzero(good)[0], m[good, ch])
        means[vn] = nd.gaussian_filter1d(m, 6, axis=0)
    target = np.mean(list(means.values()), 0)
    for vn, v in VIEWS.items():
        v["lev"] = (ys, 0.8 * (target - means[vn]))
_level()


def outer_paint(Q, overlays=True, colour=True):
    """The outside face of the wall at face coordinates Q -> colour, height (metres, outward)."""
    t = Q[:, 0] / R0 / D2R; y = Q[:, 1]; R = R_out(y)
    n = len(Q)
    C = np.zeros((n, 3)) if colour else None; h = np.zeros(n); leaf = np.zeros(n); ws = np.zeros(n)
    for vn, v in VIEWS.items():
        w = view_weight(v["a"], t); s = w > 1e-4
        if not s.any():
            continue
        c = view_col(v, t[s], R[s]); r = view_row(v, y[s])
        if colour:
            lev = np.c_[[np.interp(y[s], v["lev"][0], v["lev"][1][:, k]) for k in range(3)]].T
            C[s] += w[s, None] * (v["W"].colour(c, r) + lev)
        h[s] += w[s] * v["W"].bump(c, r, PPM, STONE)
        leaf[s] += w[s] * L.bilinear(v["leaf"], c, r)
        ws[s] += w[s]
    ws = np.maximum(ws, 1e-6)
    if colour:
        C /= ws[:, None]
    h /= ws; leaf /= ws
    h = h + band_bump(y) + 0.09 * leaf ** 0.7
    if overlays:
        # the door's columns and arch, straight from his door (shrunk about its bottom middle)
        X = R * np.sin(t * D2R)
        near = (np.abs(X) < 1.5) & (np.abs(t) < 40) & (y < FLOOR + 3.6)
        if near.any():
            P2 = np.c_[X[near], y[near]]
            inside = B.inpoly(P2, [DOOR_SURROUND])
            if inside.any():
                idx = np.nonzero(near)[0][inside]
                Xs, ys_ = X[idx], y[idx]
                dc, dr = door_pic(Xs, ys_)
                col_ = np.abs(Xs) - 0.99
                colm = np.where((np.abs(col_) < 0.31) & (ys_ < FLOOR + 1.95), 0.10 * np.sqrt(np.clip(1 - (col_ / 0.31) ** 2, 0, 1)), 0)
                hh = 0.05 + colm + FOUR.bump(dc, dr, PPM / DK, DOOR_REL)
                h[idx] = hh
                if colour:
                    C[idx] = FOUR.colour(dc, dr)
        # the niche's gold columns and arch, straight from the front view
        near = (t > 10) & (t < 52) & (y > 11.4) & (y < 14.5)
        if near.any():
            v = VIEWS["front"]
            c = view_col(v, t[near], R[near]); r = view_row(v, y[near])
            inside = B.inpoly(np.c_[c, r], [NICHE_PIC])
            if inside.any():
                idx = np.nonzero(near)[0][inside]
                cc, rr = c[inside], r[inside]
                colx = np.minimum(np.abs(cc - 470.5), np.abs(cc - 545.0))
                colm = np.where((colx < 8) & (rr > 196) & (rr < 272), 0.06 * np.sqrt(np.clip(1 - (colx / 8) ** 2, 0, 1)), 0)
                h[idx] = 0.04 + colm + FOUR.bump(cc, rr, PPM, DOOR_REL)
                if colour:
                    C[idx] = FOUR.colour(cc, rr)
    return C, h


def outer_macro(Q):
    """The big shapes of the outside face kept in the game model: the bands, the ivy cushions, the door's
    and the niche's columns and arches."""
    t = Q[:, 0] / R0 / D2R; y = Q[:, 1]; R = R_out(y)
    leaf = np.zeros(len(Q)); ws = np.zeros(len(Q))
    for v in VIEWS.values():
        w = view_weight(v["a"], t); s = w > 1e-4
        if s.any():
            leaf[s] += w[s] * L.bilinear(v["leaf"], view_col(v, t[s], R[s]), view_row(v, y[s])); ws[s] += w[s]
    h = band_bump(y) + 0.09 * (leaf / np.maximum(ws, 1e-6)) ** 0.7
    X = R * np.sin(t * D2R)
    near = (np.abs(X) < 1.5) & (np.abs(t) < 40) & (y < FLOOR + 3.6)
    if near.any():
        inside = B.inpoly(np.c_[X[near], y[near]], [DOOR_SURROUND])
        idx = np.nonzero(near)[0][inside]
        col_ = np.abs(X[idx]) - 0.99
        h[idx] = 0.05 + np.where((np.abs(col_) < 0.31) & (y[idx] < FLOOR + 1.95), 0.10 * np.sqrt(np.clip(1 - (col_ / 0.31) ** 2, 0, 1)), 0)
    near = (t > 10) & (t < 52) & (y > 11.4) & (y < 14.5)
    if near.any():
        v = VIEWS["front"]; c = view_col(v, t[near], R[near]); r = view_row(v, y[near])
        inside = B.inpoly(np.c_[c, r], [NICHE_PIC])
        h[np.nonzero(near)[0][inside]] = 0.04
    return h


# ------------------------------------------------------------------ the inside pictures
# each inside wall: the angle it faces from, its middle column, the floor's row, pixels a metre, the top row
# that is still wall (above it his pictures show the broken top and the sky)
PANELS = {"front": dict(a=0.0, cx=388.0, floor=440.0, k=71.7, top=134.0, rep=(205.0, 430.0)),
          "left": dict(a=-90.0, cx=1150.0, floor=440.0, k=71.7, top=134.0, rep=(205.0, 430.0)),
          "back": dict(a=180.0, cx=385.0, floor=955.0, k=77.8, top=616.0, rep=(700.0, 945.0)),
          "right": dict(a=90.0, cx=1150.0, floor=955.0, k=77.8, top=616.0, rep=(700.0, 945.0))}
IN_BAND = (4.13, 4.57)                        # the carved band round the inside (rows 155-186 / 649-683)
# what is not plain wall in the inside pictures (replaced by the wall next to it in a copy): the door and its
# columns, the stair (modelled), the windows (the model's windows are where the outside puts them), the recess
IN_REPL = [
    [(275, 445), (488, 445), (488, 300), (476, 250), (436, 212), (388, 196), (340, 212), (300, 250), (286, 300)],
    [(136, 214), (184, 214), (184, 340), (136, 340)], [(586, 214), (630, 214), (630, 340), (586, 340)],
    [(358, 100), (396, 100), (396, 205), (358, 205)],
    [(780, 455), (1010, 455), (1010, 302), (1100, 268), (1200, 232), (1320, 212), (1335, 145), (1240, 120),
     (1100, 140), (1000, 170), (900, 205), (830, 235), (780, 270)],
    [(780, 380), (830, 330), (900, 280), (1000, 232), (1075, 200), (1075, 245), (1000, 268), (900, 310),
     (830, 355), (780, 405)],
    [(860, 84), (903, 84), (903, 186), (860, 186)], [(1010, 88), (1053, 88), (1053, 170), (1010, 170)],
    [(980, 284), (1021, 284), (1021, 380), (980, 380)], [(1080, 250), (1125, 250), (1125, 350), (1080, 350)],
    [(1346, 250), (1398, 250), (1398, 350), (1346, 350)],
    [(144, 672), (214, 672), (214, 878), (144, 878)], [(346, 672), (414, 672), (414, 878), (346, 878)],
    [(542, 672), (606, 672), (606, 878), (542, 878)],
    [(982, 958), (1302, 958), (1302, 700), (1252, 648), (1150, 624), (1040, 648), (988, 700)],
    [(874, 720), (924, 720), (924, 855), (874, 855)], [(1366, 720), (1412, 720), (1412, 855), (1366, 855)]]
_ins_wall = np.zeros(INS.fg.shape, bool)
_ins_wall[122:437, 35:720] = True; _ins_wall[122:437, 800:1500] = True
_ins_wall[604:952, 35:720] = True; _ins_wall[604:952, 800:1500] = True
_in_leafy = leafy(INS.pic)
_in_leaf = np.clip(nd.gaussian_filter(_in_leafy.astype(np.float32), 3.0) * 1.6, 0, 1)
_ivy_cols = np.zeros(INS.fg.shape, bool)
for _c0, _c1 in ((30, 125), (160, 235), (660, 735), (780, 870), (940, 1000), (1110, 1215), (1280, 1345), (1425, 1505)):
    _ivy_cols[:, _c0:_c1] = True
IN_W = B.OnlyFrom(INS, _ins_wall & ~poly_mask(INS.fg.shape, IN_REPL)
                  & ~(nd.binary_dilation(_in_leafy, iterations=3) & _ivy_cols), period=(44, 26))
# the ivy that hangs down the inside walls where two of his inside pictures meet: (angle, picture column of
# the ivy's middle, which picture's rows)
IN_IVY = [(45.0, 62.0, "front"), (-45.0, 818.0, "left"), (-135.0, 62.0, "back"), (135.0, 822.0, "right")]

class BlockStone:
    """Stone laid block by block: each block of a wall's grid takes its face from its own block-sized piece of one
    of his pictures, a piece where only that stone shows (chosen at random among every such piece), its light
    evened out a little toward the others. Stone from stone, whole blocks, no smear and no mirrored repeats."""
    def __init__(self, pic, mask, ppm, bw, ch, cover=0.9):
        self.pic, self.ppm, self.bw, self.ch = pic, ppm, bw, ch
        pw, ph = int(np.ceil(bw * ppm)) + 2, int(np.ceil(ch * ppm)) + 2
        ii = np.pad(mask.astype(np.int64).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
        rr, cc = np.mgrid[0:mask.shape[0] - ph:2, 0:mask.shape[1] - pw:2]
        area = ii[rr + ph, cc + pw] - ii[rr, cc + pw] - ii[rr + ph, cc] + ii[rr, cc]
        ok = area >= cover * pw * ph
        self.org = np.c_[cc[ok], rr[ok]].astype(float)
        assert len(self.org) > 50, len(self.org)
        P = pic.pic.astype(np.float64) * mask[..., None]
        iiC = np.pad(P.cumsum(0).cumsum(1), ((1, 0), (1, 0), (0, 0)))
        r0, c0 = rr[ok], cc[ok]
        sums = iiC[r0 + ph, c0 + pw] - iiC[r0, c0 + pw] - iiC[r0 + ph, c0] + iiC[r0, c0]
        self.mean = sums / np.maximum(area[ok], 1)[:, None]
        self.target = np.median(self.mean, 0)

    def colour(self, key, lx, ly, even=0.6):
        """key: a number per block; lx, ly: metres from the block's left end and its top."""
        k = (np.mod(np.asarray(key, float), 1.0) * len(self.org)).astype(int)
        c = self.org[k, 0] + 1 + np.asarray(lx) * self.ppm; r = self.org[k, 1] + 1 + np.asarray(ly) * self.ppm
        gain = (self.target / np.maximum(self.mean[k], 1.0)) ** even
        return L.bilinear(self.pic.pic, c, r) * gain


# The shaft's inside wall above the room, as his outside views show it through the breach: warm brown stone lit
# amber by the windows. Each block takes its face from a block-sized piece of the main painting's inside of the
# breach (above and under the stair, without the stair, its rail, the windows and the ivy), at 64 pixels a metre,
# the size of his blocks there.
_mh, _ms, _mv = hsv(MAIN.pic)
_wreg = poly_mask(MAIN.fg.shape, [[(300, 480), (445, 474), (445, 605), (300, 698)],
                                  [(355, 790), (425, 765), (425, 925), (360, 925)]])
_wreg &= ~poly_mask(MAIN.fg.shape, [[(396, 494), (422, 494), (422, 596), (396, 596)],
                                    [(323, 556), (348, 556), (348, 644), (323, 644)],
                                    [(374, 796), (401, 796), (401, 894), (374, 894)]])
_wglow = nd.binary_dilation((_mh > 15) & (_mh < 55) & (_ms > 0.5) & (_mv > 0.62), iterations=5)
WARM_PPM, WARM_Y = 64.0, (4.55, 5.3)          # scale; where it takes over from his inside pictures' stone
WARM_B = BlockStone(MAIN, _wreg & ~_wglow & ((_mh < 60) | (_mh > 330)) & (_mv > 0.10), WARM_PPM, 0.50, 0.35)
# Plain lilac-grey wall stone (no ivy, moss, windows or trees), block by block from the FRONT and REAR views' walls:
# for the hidden faces his views never show straight on (the broken wall edges and tops, the sides of the door and
# the windows through the wall, the stair's side) and the inside of the broken top.
_fh, _fs, _fv = hsv(FOUR.pic)
_bodies = poly_mask(FOUR.fg.shape, [[(255, 100), (600, 100), (600, 870), (255, 870)],
                                    [(900, 100), (1270, 100), (1270, 870), (900, 870)]])
_lichen_ok = nd.binary_opening(leafy(FOUR.pic), iterations=2)          # leaves, not the stone's small ochre spots
GREY_B = BlockStone(FOUR, W_FOUR.mask & _bodies & ~nd.binary_dilation(v_leaf_all["FOUR"] > 0.10, iterations=4)
                    & ~nd.binary_dilation(_lichen_ok, iterations=2) & (_fv > 0.12), PPM, 0.50, 0.35, cover=0.85)


def grid_paint(bs, u, v, seed=0.0, joint=0.2, relief=False):
    """Paint a face at its own coordinates (u along, v up, metres) block by block from a BlockStone (and, with
    relief, the blocks' relief: faces a little proud, joints sunk)."""
    u = np.asarray(u, float); v = np.asarray(v, float)
    ci = np.floor(v / bs.ch); x = u + _h01(ci, 5.0 + seed) * bs.bw
    bi = np.floor(x / bs.bw); lx = x - bi * bs.bw; ly = (ci + 1) * bs.ch - v
    col = bs.colour(_h01(ci * 57.0 + bi, 13.0 + seed), lx, ly)
    e = np.minimum(np.minimum(lx, bs.bw - lx), np.minimum(ly, bs.ch - ly))
    j = 1 - B.smoothstep(0.006, 0.02, e)
    col = col * (1 - joint * j)[:, None]
    if relief:
        return col, 0.008 * B.smoothstep(0.0, 0.06, e) - 0.012 * j
    return col


def _h01(a, b):
    x = np.sin(np.asarray(a, float) * 12.9898 + np.asarray(b, float) * 78.233) * 43758.5453
    return x - np.floor(x)


def slit_halo(t, y):
    """0..1: the amber light round each window on the shaft's inside wall above the room (his outside views
    paint the inner wall glowing round its slits)."""
    t = np.asarray(t, float); y = np.asarray(y, float); out = np.zeros(np.shape(t))
    for tc, y0, y1 in SLITS:
        dh = np.maximum(np.abs(wrap180(t - tc)) * D2R * R_in(y) - SLIT_WIN / 2, 0)
        dv = np.maximum(np.maximum(y0 - 0.10 - y, y - (y1 + 0.12)), 0)
        out = np.maximum(out, np.exp(-(dh ** 2 + dv ** 2) / 0.5 ** 2))
    return out * B.smoothstep(WARM_Y[0], WARM_Y[1], y)


def slit_halo_glow(P):
    return 0.35 * slit_halo(np.arctan2(P[:, 0], P[:, 2]) / D2R, P[:, 1])


IN_COURSE = 0.35
def block_relief(t, y):
    """Squared blocks in level courses all round the inside (his inside pictures: 0.35 m courses, blocks 0.35 to
    0.5 m long, each course's joints moved along from the one below): each block's face stands a little proud,
    the joints are sunk 1.5 cm. Returns (relief in metres, joint 0..1, block shade -1..1). The blocks fit the
    round a whole number of times, so they meet where the wall is cut open."""
    t = np.asarray(t, float); y = np.asarray(y, float)
    q = (y - FLOOR) / IN_COURSE; ci = np.floor(q); fy = q - ci
    circ = 2 * np.pi * 2.45
    n = np.round(circ / (0.36 + 0.14 * _h01(ci, 2.0)))
    Lb = circ / n
    s_ = np.mod(t, 360.0) * D2R * 2.45 + _h01(ci, 1.0) * Lb
    bx = s_ / Lb; bi = np.floor(bx); fx = bx - bi
    bi = np.mod(bi, n)
    dx = np.minimum(fx, 1 - fx) * Lb; dy = np.minimum(fy, 1 - fy) * IN_COURSE
    e = np.minimum(dx, dy)
    joint = 1 - B.smoothstep(0.006, 0.02, e)
    shade = _h01(ci * 131.0 + bi, 3.0) * 2 - 1
    face = B.smoothstep(0.0, 0.07, e) * (0.009 + 0.003 * shade) + 0.004 * np.sin(fx * np.pi) * np.sin(fy * np.pi)
    block_relief.grid = (_h01(ci * 57.0 + bi, 11.0), fx * Lb, (1 - fy) * IN_COURSE)     # which block, where in it
    return face - 0.015 * joint, joint, shade


def stair_band_fade(t):
    """The inside band stops where the stair climbs across it (it would stand in a walker's way)."""
    tt = wrap180(np.asarray(t, float) + 120) - 120          # -300 .. 60
    tt = np.where(tt > 0, tt - 360, tt)
    return B.smoothstep(-240, -232, tt) * (1 - B.smoothstep(-113, -105, tt))


def panel_rows(p, y):
    """Height -> the inside picture's row; above the top of his painted wall, rows from the lower wall are
    repeated (each repeat a little to the side), so the shaft above the room is the same stone."""
    row = p["floor"] - p["k"] * (y - FLOOR)
    ra, rb = p["rep"]; span = rb - ra
    over = p["top"] + 8 - row                       # pixels above the last wall row
    m = np.mod(np.maximum(over, 0), 2 * span)
    row2 = np.where(over > 0, rb - np.where(m < span, m, 2 * span - m), row)      # mirrored back and forth
    return row, row2, np.maximum(over, 0) * 0.35, B.smoothstep(0, 12, over)


def _level_in():
    ys = np.arange(FLOOR, 16.6, 0.1); means = {}
    for pn, p in PANELS.items():
        ts = np.arange(p["a"] - 40, p["a"] + 41, 1.5)
        T, Y = np.meshgrid(ts, ys, indexing="ij")
        col = p["cx"] - p["k"] * R_in(Y) * wrap180(T - p["a"]) * D2R
        row, row2, rep, k_ = panel_rows(p, Y)
        C = IN_W.colour(col.ravel(), np.where(k_ > 0.5, row2, row).ravel()).reshape(len(ts), len(ys), 3)
        means[pn] = nd.gaussian_filter1d(np.median(C, 0), 6, axis=0)
    target = np.mean(list(means.values()), 0)
    for pn, p in PANELS.items():
        p["lev"] = (ys, 0.85 * (target - means[pn]))


def inner_paint(Q, colour=True):
    """The inside face of the wall at face coordinates Q -> colour, height (metres, into the shaft)."""
    t = Q[:, 0] / R0 / D2R; y = Q[:, 1]; R = R_in(y)
    n = len(Q)
    C = np.zeros((n, 3)) if colour else None; h = np.zeros(n); ws = np.zeros(n); leaf = np.zeros(n)
    fade = stair_band_fade(t)
    inband = (y > IN_BAND[0] - 0.02) & (y < IN_BAND[1] + 0.02)
    for pn, p in PANELS.items():
        w = view_weight(p["a"], t); s = w > 1e-4
        if not s.any():
            continue
        col = p["cx"] - p["k"] * R[s] * wrap180(t[s] - p["a"]) * D2R
        row, row2, rep, k_ = panel_rows(p, y[s])
        col2 = col + rep + 31
        # where the band is stopped by the stair, the stone half a metre below it shows instead
        bs = inband[s] & (fade[s] < 0.999)
        rowb = row.copy(); rowb[bs] = row[bs] + (1 - fade[s][bs]) * 0.55 * p["k"]
        if colour:
            ca = IN_W.colour(col, rowb); cb = IN_W.colour(col2, row2)
            lev = np.c_[[np.interp(y[s], p["lev"][0], p["lev"][1][:, k]) for k in range(3)]].T
            C[s] += w[s, None] * (ca * (1 - k_[:, None]) + cb * k_[:, None] + lev)
        ha = IN_W.bump(col, rowb, p["k"], STONE_IN); hb = IN_W.bump(col2, row2, p["k"], STONE_IN)
        h[s] += w[s] * (ha * (1 - k_) + hb * k_)
        ws[s] += w[s]
    ws = np.maximum(ws, 1e-6)
    if colour:
        C /= ws[:, None]
    h /= ws
    # squared blocks in level courses (the relief his inside pictures paint)
    br, bj, bs = block_relief(t, y)
    bkey, blx, bly = block_relief.grid
    # above the room the shaft's stone is the warm stone his outside views show through the breach, block by block;
    # near the top it cools back to the lilac grey stone the main painting shows inside the broken top
    kw = B.smoothstep(WARM_Y[0], WARM_Y[1], y)
    sw = kw > 0
    if sw.any():
        h[sw] = h[sw] * (1 - kw[sw])
        if colour:
            cw = WARM_B.colour(bkey[sw], blx[sw], bly[sw])
            kc = B.smoothstep(11.8, 13.4, y[sw])[:, None]
            if (kc > 0).any():
                cw = cw * (1 - kc) + 0.82 * GREY_B.colour(bkey[sw] * 7.31, blx[sw], bly[sw]) * kc
            C[sw] = C[sw] * (1 - kw[sw, None]) + cw * kw[sw, None]
    h = h + br
    if colour:
        C *= (1 - 0.20 * bj)[:, None] * (1 + 0.05 * bs)[:, None]
        hl = slit_halo(t, y)
        C = C * (1 + 0.45 * hl)[:, None] + np.array([60.0, 28.0, 5.0]) * hl[:, None]
    h = h + 0.05 * fade * (B.smoothstep(IN_BAND[0], IN_BAND[0] + 0.05, y) - B.smoothstep(IN_BAND[1] - 0.05, IN_BAND[1], y))
    # ivy hanging down the walls
    for tc, cc, pn in IN_IVY:
        p = PANELS[pn]
        off = R * wrap180(t - tc) * D2R
        s = np.abs(off) < 0.42
        if not s.any():
            continue
        col = cc - p["k"] * off[s]
        row, row2, rep, k_ = panel_rows(p, y[s])
        lf = L.bilinear(_in_leaf, col, row) * (1 - k_) + L.bilinear(_in_leaf, col, row2) * k_
        lf = lf * (1 - B.smoothstep(0.30, 0.42, np.abs(off[s])))
        if colour:
            ci = INS.colour(col, row) * (1 - k_[:, None]) + INS.colour(col, row2) * k_[:, None]
            C[s] = C[s] * (1 - lf[:, None]) + ci * lf[:, None]
        h[s] += 0.04 * lf ** 0.7 + lf * INS.bump(col, np.where(k_ > 0.5, row2, row), p["k"], [(0.004, 0.03, 0.01)])
    # the inside of the door: its columns and arch, from FRONT·ENTRY
    X = R * np.sin(t * D2R)
    near = (np.abs(X) < 1.2) & (np.abs(t) < 35) & (y < FLOOR + 3.7)
    if near.any():
        inside = B.inpoly(np.c_[X[near], y[near]], [IN_DOOR_SURROUND])
        if inside.any():
            idx = np.nonzero(near)[0][inside]
            dc, dr = in_door_pic(X[idx], y[idx])
            col_ = np.abs(X[idx]) - 0.81
            colm = np.where((np.abs(col_) < 0.19) & (y[idx] < FLOOR + 2.1), 0.07 * np.sqrt(np.clip(1 - (col_ / 0.19) ** 2, 0, 1)), 0)
            h[idx] = 0.04 + colm + INS.bump(dc, dr, 80.0, DOOR_REL)
            if colour:
                C[idx] = INS.colour(dc, dr)
    return C, h


_level_in()


def in_door_pic(x, y):
    """The inside of the door: FRONT·ENTRY draws it 92 px a metre across and 67 up (x is mirrored: from
    inside, the tower's +X is on the left)."""
    return 381.5 - np.asarray(x) * 92.0, 440.0 - (np.asarray(y) - FLOOR) * 67.2


IN_DOOR_SURROUND = np.r_[B.arch_poly(-1.0, 1.0, FLOOR, FLOOR + 2.09, FLOOR + 3.16, 30)[:2],
                         [[0.0, 0.0]]][:0]
_a = B.arch_poly(-1.0, 1.0, FLOOR, FLOOR + 2.09, FLOOR + 3.16, 30)
_top = _a[2:]; _k = np.argmax(_top[:, 1])
IN_DOOR_SURROUND = np.r_[_a[:2], _top[:_k], [[0.18, _top[_k, 1] - 0.05], [0.18, FLOOR + 3.5], [-0.18, FLOOR + 3.5],
                                            [-0.18, _top[_k, 1] - 0.05]], _top[_k + 1:]]


def inner_macro(Q):
    t = Q[:, 0] / R0 / D2R; y = Q[:, 1]; R = R_in(y)
    h = 0.05 * stair_band_fade(t) * (B.smoothstep(IN_BAND[0], IN_BAND[0] + 0.05, y) - B.smoothstep(IN_BAND[1] - 0.05, IN_BAND[1], y))
    X = R * np.sin(t * D2R)
    near = (np.abs(X) < 1.2) & (np.abs(t) < 35) & (y < FLOOR + 3.7)
    if near.any():
        inside = B.inpoly(np.c_[X[near], y[near]], [IN_DOOR_SURROUND])
        h[np.nonzero(near)[0][inside]] = 0.04
    return h


def unrolled(paint, t0_, t1_, y0_, y1_, ppm=40):
    """A flat picture of a painted round face (for checking): angle across, height up."""
    ts = np.linspace(t0_, t1_, int((t1_ - t0_) * D2R * R0 * ppm))
    ys = np.linspace(y1_, y0_, int((y1_ - y0_) * ppm))
    T, Y = np.meshgrid(ts, ys)
    Q = np.c_[T.ravel() * D2R * R0, Y.ravel()]
    C, h = paint(Q)
    return np.clip(C.reshape(len(ys), len(ts), 3), 0, 255).astype(np.uint8), h.reshape(len(ys), len(ts))


if os.environ.get("UNROLL"):
    for nm_, f_ in (("out", outer_paint), ("in", inner_paint)):
        im, hh = unrolled(f_, -180, 180, 0 if nm_ == "out" else FLOOR, 16.2, 30)
        Image.fromarray(im).save(os.path.join(WORK, f"u1/unrolled_{nm_}.jpg"), quality=85)
        g = np.clip(128 + (hh - nd.gaussian_filter(hh, 3)) * 2500, 0, 255).astype(np.uint8)
        Image.fromarray(g).save(os.path.join(WORK, f"u1/unrolled_{nm_}_h.jpg"), quality=85)
    print("unrolled pictures written"); sys.exit(0)


# ------------------------------------------------------------------ parts
PARTS = []
MATS = ("outside_low", "outside_high", "inside_low", "inside_high", "props", "ground")
OL, OH, IL, IH, PR, GR = range(6)
RING_OUT = B.Ring(R_out, R0, SEAM * D2R)
RING_IN = B.Ring(R_in, R0, SEAM * D2R, inward=True)


def add(name, V, F, C, node, mat, weight=1.0, game=None, budget=None, emis=None):
    p = L.Part(name, V, F, budget=budget or 400, game=game)
    p.C = np.clip(np.asarray(C, float), 0, 255); p.node = node; p.mat = mat; p.weight = weight
    p.emissive = emis if emis is not None else False
    PARTS.append(p)
    return p


def densify(poly, step, closed=True):
    P = np.asarray(poly, float); out = []
    nxt = np.r_[P[1:], P[:1]] if closed else P[1:]
    for a, b in zip(P[:len(nxt)], nxt):
        n = max(1, int(np.ceil(np.linalg.norm(b - a) / step - 1e-9)))
        out += [a + (b - a) * k / n for k in range(n)]
    if not closed:
        out.append(P[-1])
    return np.array(out)


def flat(name, outline_, holes, to3d, normal, paint, node, mat, step, weight=1.0, game_step=0.45):
    """A flat face (the house's way): built in its own 2D coordinates, painted texel by texel from his picture."""
    P2, F = B.face2d(outline_, holes, step)
    V0 = to3d(P2)
    F = B.orient(V0, F, normal)
    C, disp = paint(P2)
    V = V0 + np.asarray(normal, float) * disp[:, None]
    def game():
        Pg, Fg = B.face2d(outline_, holes, game_step)
        Vg = to3d(Pg); return Vg, B.orient(Vg, Fg, normal)
    p = add(name, V, F, C, node, mat, weight, game=game)
    one = np.ones((len(P2), 1))
    p.paint2d = paint
    p.fit2d = np.linalg.lstsq(np.c_[V0, one], P2, rcond=None)[0]
    fw = np.linalg.lstsq(np.c_[P2, one], V0, rcond=None)[0]
    p.axes2d = (fw[0], fw[1], L.normalize(np.asarray(normal, float)[None])[0])
    p.C0 = p.C.copy()
    return p


def uv_part(name, V, F, st, uvpaint, node, mat, weight=1.0, game=None, emis=None, budget=None):
    """A part painted at its own coordinates st (the bake paints each texel there, from his picture)."""
    p = add(name, V, F, uvpaint(st), node, mat, weight, game=game, emis=emis, budget=budget)
    p.st = np.asarray(st, float); p.uvpaint = uvpaint
    return p


def tq(t_deg, R):
    """angle (degrees), radius -> unit direction pieces"""
    return np.sin(t_deg * D2R) * R, np.cos(t_deg * D2R) * R


# ---- the holes through the wall, in face coordinates (u = angle x R0, v = height)
def door_xy(inset=0.0, n_side=8, n_arch=10, n_bot=5):
    """The door opening (x, y) going round: bottom, right side up, the arch, left side down."""
    x = DOOR["x"] - inset
    bot = np.c_[np.linspace(-x, x, n_bot + 1)[:-1], np.full(n_bot, DOOR["y0"] + inset * 0)]
    side_r = np.c_[np.full(n_side, x), np.linspace(DOOR["y0"], DOOR["spring"], n_side + 1)[:-1]]
    half = DOOR["x"]; rise = DOOR["crown"] - DOOR["spring"]
    Rr = (half ** 2 + rise ** 2) / (2 * rise); cy = DOOR["crown"] - Rr
    a0 = np.arctan2(DOOR["spring"] - cy, half)
    ang = np.linspace(a0, np.pi - a0, n_arch + 1)[:-1]
    arch = np.c_[np.cos(ang) * (Rr - inset), cy + np.sin(ang) * (Rr - inset)]
    side_l = np.c_[np.full(n_side, -x), np.linspace(DOOR["spring"], DOOR["y0"], n_side + 1)[:-1]]
    return np.r_[bot, side_r, arch, side_l]


def xy_to_q(xy, R):
    return np.c_[np.arcsin(np.clip(xy[:, 0] / R(xy[:, 1]), -1, 1)) * R0, xy[:, 1]]


def slit_sy(w, y0, y1, peak, n_side=6):
    """A slit window's outline (across in metres, height): bottom, right side, pointed top, left side."""
    bot = np.c_[[-w / 2, 0.0], [y0, y0]]
    ys = np.linspace(y0, y1 - peak, n_side + 1)
    right = np.c_[np.full(n_side, w / 2), ys[:-1]]
    top = np.c_[[w / 2, w / 4, 0.0, -w / 4], [y1 - peak, y1 - peak * 0.35, y1, y1 - peak * 0.35]]
    left = np.c_[np.full(n_side, -w / 2), ys[::-1][:-1]]
    return np.r_[bot, right, top, left]


def sy_to_q(sy, tc, R):
    return np.c_[tc * D2R * R0 + sy[:, 0] / R(sy[:, 1]) * R0, sy[:, 1]]


DOOR_XY = door_xy()
DOOR_Q_OUT = xy_to_q(DOOR_XY, R_out); DOOR_Q_IN = xy_to_q(DOOR_XY, R_in)
SLIT_Q = []
for tc, y0, y1 in SLITS:
    so = slit_sy(SLIT_W, y0, y1, 0.22); si = slit_sy(SLIT_WIN, y0 - 0.10, y1 + 0.12, 0.32)
    SLIT_Q.append((tc, y0, y1, sy_to_q(so, tc, R_out), sy_to_q(si, tc, R_in)))
_nc = (NICHE["t0"] + NICHE["t1"]) / 2
_nw = (NICHE["t1"] - NICHE["t0"]) / 2 * D2R * float(R_out(12.5))
NICHE_SY = densify(B.arch_poly(-_nw, _nw, NICHE["y0"], NICHE["spring"], NICHE["crown"], 10), 0.25)
NICHE_Q = sy_to_q(NICHE_SY, _nc, R_out)
_rc = (RECESS["t0"] + RECESS["t1"]) / 2
_rw = (RECESS["t1"] - RECESS["t0"]) / 2 * D2R * 2.5
RECESS_SY = densify(B.arch_poly(-_rw, _rw, RECESS["y0"], RECESS["spring"], RECESS["crown"], 12), 0.25)
RECESS_Q = sy_to_q(RECESS_SY, _rc, R_in)
HOLES_OUT = [DOOR_Q_OUT, NICHE_Q] + [q[3] for q in SLIT_Q]
HOLES_IN = [DOOR_Q_IN, RECESS_Q] + [q[4] for q in SLIT_Q]
GSTEP_OUT, GSTEP_IN = 0.33, 0.40
SPLIT_Y = 5.0                                   # the walls' lower and upper texture sets meet here


def wall(name, ring, outline_, holes, paint, macro, step, gstep, rows, mats, weights):
    """A round face of the wall: the sculpt (fine, with the stones' relief) and the game model (coarse, keeping
    the bands, the ivy cushions and the door's columns), split into a lower and an upper part."""
    t = time.time()
    P2, F = B.face2d(outline_, holes, step)
    Cs, hs = paint(P2)
    V = ring.to3d(P2, hs)
    F = B.orient(V, F, ring.frame(P2[F].mean(1))[2])
    Pg, Fg = B.face2d_rows(outline_, holes, gstep, rows=rows, along=gstep * 0.8)
    Vg = ring.to3d(Pg, macro(Pg))
    Fg = B.orient(Vg, Fg, ring.frame(Pg[Fg].mean(1))[2])
    out = []
    for k, (sel_s, sel_g) in enumerate(((P2[F].mean(1)[:, 1] < SPLIT_Y, Pg[Fg].mean(1)[:, 1] < SPLIT_Y),
                                        (P2[F].mean(1)[:, 1] >= SPLIT_Y, Pg[Fg].mean(1)[:, 1] >= SPLIT_Y))):
        f = F[sel_s]; used = np.unique(f); rm = -np.ones(len(V), np.int64); rm[used] = np.arange(len(used))
        fg = Fg[sel_g]; ug = np.unique(fg); rg = -np.ones(len(Vg), np.int64); rg[ug] = np.arange(len(ug))
        game = (lambda a=Vg[ug], b=rg[fg]: (a, b))
        p = add(f"{name}_{'low' if k == 0 else 'high'}", V[used], rm[f], Cs[used], "house", mats[k], weights[k], game=game)
        p.to2d = ring.to2d; p.paint2d = paint; p.height2d = (lambda Q, f_=paint: f_(Q, colour=False)[1]); p.C0 = p.C
        out.append(p)
    print(f"  {name}: sculpt {len(F):,} triangles, game {len(Fg):,} ({time.time() - t:.0f} s)")
    return out, (Pg, Vg)


band_rows = sorted([b for y0, y1 in BANDS for b in (y0, y0 + 0.06, y1 - 0.06, y1)] + [SPLIT_Y])
WALL_OUT, GAME_OUT = wall("wall_out", RING_OUT, OUTLINE_OUT, HOLES_OUT, outer_paint, outer_macro, 0.02 * SK,
                          GSTEP_OUT, band_rows, (OL, OH), (1.0, 0.55))
WALL_IN, GAME_IN = wall("wall_in", RING_IN, OUTLINE_IN, HOLES_IN, inner_paint, inner_macro, 0.025 * SK,
                        GSTEP_IN, [IN_BAND[0], IN_BAND[0] + 0.05, IN_BAND[1] - 0.05, IN_BAND[1], SPLIT_Y], (IL, IH), (1.0, 0.6))
for _p in WALL_IN:
    _p.emissive = slit_halo_glow                  # the amber round the windows glows a little
print(f"walls {time.time() - t0:.0f} s")


# ---- caps: the broken top of the wall and the broken edges of the breach, joining the outside face to the inside
def outward2d(Q, closed=False):
    """The outward normal (into the open) of an outline going counter-clockwise, at each point."""
    d = np.gradient(Q, axis=0) if not closed else (np.roll(Q, -1, 0) - np.roll(Q, 1, 0))
    n = np.c_[d[:, 1], -d[:, 0]]
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)


def to3d_dir(Q, n2):
    """A direction in face coordinates (along the wall, up) -> a world direction."""
    t = Q[:, 0] / R0
    return L.normalize(np.c_[np.cos(t), np.zeros(len(t)), -np.sin(t)] * n2[:, :1] + np.c_[0 * t, np.ones(len(t)), 0 * t] * n2[:, 1:2])


def stone_fold(Q, n_in, t, depth):
    """Where a hidden face (a broken wall top, a reveal) is painted from: the outside face just beside its
    edge, folded over: stone from stone (the copy of the views with the door, niche and windows filled)."""
    return Q + n_in * (t * depth)[:, None]


def outer_stone(st):
    return outer_paint(np.asarray(st, float)[:, :2], overlays=False)[0]


def cap_stone(st):
    """The broken edges and tops of the wall, and the sides of the holes through it: plain stone, block by block."""
    st = np.asarray(st, float)
    return grid_paint(GREY_B, st[:, 0], st[:, 1], seed=1.0)


CAP_Q = OUTLINE_OUT[2:]
assert np.allclose(CAP_Q, OUTLINE_IN[2:]), "the inside and outside outlines must share their top"
def cap_runs(Q):
    """The outline's top and broken edges, as runs of points between the places where it runs up or down the
    cut-open seam (the seam is inside whole wall: it gets no cap)."""
    runs, cur = [], [Q[0]]
    for a, b in zip(Q[:-1], Q[1:]):
        if is_cap_edge(a, b, -999.0):
            cur.append(b)
        else:
            if len(cur) > 1:
                runs.append(np.array(cur))
            cur = [b]
    if len(cur) > 1:
        runs.append(np.array(cur))
    return runs
def caps():
    Vgs, Fgs, Vs, Fs, Ss = [], [], [], [], []
    for Qg in cap_runs(CAP_Q):
        Pg_out = RING_OUT.to3d(Qg, outer_macro(Qg)); Pg_in = RING_IN.to3d(Qg, inner_macro(Qg))
        Vg, Fg, _, _ = B.loft(Pg_out, Pg_in, 2)
        ng = outward2d(Qg)
        Fg = B.orient(Vg, Fg, np.repeat(to3d_dir(Qg, ng), 2, 0)[Fg].mean(1))
        Qs = densify(Qg, 0.02 * SK, closed=False)
        ns = outward2d(Qs)
        _, hs_o = outer_paint(Qs, colour=False); _, hs_i = inner_paint(Qs, colour=False)
        Ps_out = RING_OUT.to3d(Qs, hs_o); Ps_in = RING_IN.to3d(Qs, hs_i)
        na = max(4, int(np.ceil(0.7 / (0.02 * SK))))
        V, F, s, tt = B.loft(Ps_out, Ps_in, na)
        Qrep = np.repeat(Qs, na, 0); nrep = np.repeat(ns, na, 0)
        st = stone_fold(Qrep, -nrep, tt, 0.55)
        _, hb = outer_paint(st, overlays=False, colour=False)
        n3 = np.repeat(to3d_dir(Qs, ns), na, 0)
        V = V + n3 * (0.6 * (hb - band_bump(st[:, 1])) * np.sin(np.pi * np.clip(tt, 0, 1)) ** 0.3)[:, None]
        F = B.orient(V, F, n3[F].mean(1))
        Fgs.append(Fg + sum(len(v) for v in Vgs)); Vgs.append(Vg)
        Fs.append(F + sum(len(v) for v in Vs)); Vs.append(V); Ss.append(st)
    Vg, Fg = np.concatenate(Vgs), np.concatenate(Fgs)
    return uv_part("caps", np.concatenate(Vs), np.concatenate(Fs), np.concatenate(Ss), cap_stone, "house", OH, 0.6,
                   game=lambda: (Vg, Fg))
caps()


# ---- reveals: the sides of the door, the slit windows and the niche, through the wall
def reveal(name, Qo, Qi, ring_o, ring_i, macro_o, macro_i, hole_xy, to_q, mat, weight, depth_fold=0.4, game_n=2):
    """A strip from the hole's edge on one face to the same edge on the other face, facing into the hole,
    painted with the wall stone folded in from round the hole."""
    Pgo = ring_o.to3d(Qo, macro_o(Qo)); Pgi = ring_i.to3d(Qi, macro_i(Qi))
    Vg, Fg, _, _ = B.loft(Pgo, Pgi, game_n, closed=True)
    cen_g = np.repeat((Pgo + Pgi) / 2, game_n, 0)
    axis_c = (Pgo.mean(0) + Pgi.mean(0)) / 2
    def want(V, F):
        c = V[F].mean(1)
        return axis_c - c
    Fg = B.orient(Vg, Fg, want(Vg, Fg))
    k = max(1, int(np.ceil(np.max(np.linalg.norm(np.diff(np.r_[hole_xy, hole_xy[:1]], axis=0), axis=1)) / (0.012 * SK))))
    def fine(P):
        P = np.asarray(P, float); out = []
        for a, b in zip(P, np.r_[P[1:], P[:1]]):
            out += [a + (b - a) * j / k for j in range(k)]
        return np.array(out)
    xy_f = fine(hole_xy); Qo_f = fine(Qo); Qi_f = fine(Qi)
    na = max(4, int(np.ceil(np.linalg.norm(Pgo - Pgi, axis=1).max() / (0.015 * SK))))
    V, F, s, tt = B.loft(ring_o.to3d(Qo_f, macro_o(Qo_f)), ring_i.to3d(Qi_f, macro_i(Qi_f)), na, closed=True)
    F = B.orient(V, F, want(V, F))
    n_out = outward2d(xy_f, closed=True)                            # away from the hole, into the wall
    st_xy = np.repeat(xy_f, na, 0) + np.repeat(n_out, na, 0) * (tt * depth_fold)[:, None]
    st = to_q(st_xy)
    return uv_part(name, V, F, st, cap_stone, "house", mat, weight, game=lambda: (Vg, Fg))


ident = lambda Q: np.zeros(len(Q))
reveal("door_reveal", DOOR_Q_OUT, DOOR_Q_IN, RING_OUT, RING_IN, outer_macro, inner_macro, DOOR_XY,
       lambda xy: xy_to_q(xy, R_out), OL, 1.0)
GLOW_PIC = (469.0, 727.0, 100.0)            # the front view's lowest slit: its middle column, bottom row, height
def glow_paint_fn(y0, y1):
    def paint(P2):
        c = GLOW_PIC[0] + P2[:, 0] * PPM * 0.85
        r = GLOW_PIC[1] - (P2[:, 1] - y0) / (y1 - y0 + 0.12) * GLOW_PIC[2]
        C = FOUR.colour(c, r)
        C = np.maximum(C, np.array([150.0, 80, 20]))           # the slit's glass glows warm all over
        return C, np.zeros(len(P2))
    return paint
for k, (tc, y0, y1, Qo, Qi) in enumerate(SLIT_Q):
    so = slit_sy(SLIT_W, y0, y1, 0.22); si = slit_sy(SLIT_WIN, y0 - 0.10, y1 + 0.12, 0.32)
    mat = OL if y1 < SPLIT_Y + 0.6 else OH
    reveal(f"slit{k}", Qo, Qi, RING_OUT, RING_IN, outer_macro, inner_macro, so,
           (lambda xy, tc=tc: sy_to_q(xy, tc, R_out)), mat, 0.8 if mat == OL else 0.5, depth_fold=0.3)
    # the warm glass: a thin glowing pane a quarter of the way in, lit on both sides
    card = so * 0.75 + si * 0.25
    R_c = float(R_out((y0 + y1) / 2)) * 0.75 + float(R_in((y0 + y1) / 2)) * 0.25
    e_t = np.array([np.cos(tc * D2R), 0, -np.sin(tc * D2R)]); n_r = np.array([np.sin(tc * D2R), 0, np.cos(tc * D2R)])
    for side, off in ((1, 0.005), (-1, -0.005)):
        to3d = (lambda P2, R_c=R_c, e_t=e_t, n_r=n_r, off=off: n_r * (R_c + off) + P2[:, :1] * e_t + np.c_[0 * P2[:, 0], P2[:, 1], 0 * P2[:, 0]])
        flat(f"slit{k}_glass{'_in' if side < 0 else ''}", card, [], to3d, n_r * side, glow_paint_fn(y0, y1), "house", mat,
             0.02 * SK, 0.3, game_step=0.5).emissive = True

# ---- the niche over the door: a recess 0.3 m deep with a bowl holding a violet flame
RING_NB = B.Ring(lambda y: R_out(y) - NICHE["depth"], R0, SEAM * D2R)
reveal("niche_sides", NICHE_Q, NICHE_Q, RING_OUT, RING_NB, outer_macro, ident, NICHE_SY,
       lambda xy: sy_to_q(xy, _nc, R_out), OH, 0.8, depth_fold=0.3)
def front_proj(P, N=None):
    """Paint by looking at the point straight from the front view (the niche, its bowl and flame)."""
    t = np.arctan2(P[:, 0], P[:, 2]) / D2R
    v = VIEWS["front"]
    return FOUR.colour(view_col(v, t, R_out(P[:, 1])), view_row(v, P[:, 1]))
_Pn, _Fn = B.face2d(NICHE_Q, [], 0.012 * SK)
_Vn = RING_NB.to3d(_Pn)
_pn = add("niche_back", _Vn, B.orient(_Vn, _Fn, RING_NB.frame(_Pn[_Fn].mean(1))[2]), front_proj(_Vn), "house", OH, 0.8,
          game=lambda: (lambda P, F: (RING_NB.to3d(P), B.orient(RING_NB.to3d(P), F, RING_NB.frame(P[F].mean(1))[2])))(*B.face2d(NICHE_Q, [], 0.3)))
_pn.paint3d = front_proj
_nb = np.array([np.sin(_nc * D2R), 0, np.cos(_nc * D2R)]) * (float(R_out(12.0)) - 0.17)
Vb, Fb = L.lathe(np.array([0, 0.05, 0.04, 0.05, 0.16, 0.19, 0.17, 0.0]), np.array([0, 0, 0.10, 0.14, 0.22, 0.30, 0.31, 0.25]),
                 None, [_nb[0], NICHE["y0"], _nb[2]], n_theta=int(64 / SK))
_pb = add("niche_bowl", Vb, Fb, front_proj(Vb), "house", OH, 0.6, budget=120)
_pb.paint3d = front_proj
_fy = np.linspace(0, 1, 24)
Vf, Ff = L.lathe(np.r_[0, 0.11 * np.sin(np.pi * _fy[1:-1] ** 0.7) * (1 - _fy[1:-1]) ** 0.5, 0], NICHE["y0"] + 0.30 + _fy * 0.75,
                 None, [_nb[0], 0, _nb[2]], n_theta=int(48 / SK), rmod=lambda I, T: 0.012 * np.sin(3 * T + I * 0.5))
_pf = add("niche_flame", Vf, Ff, front_proj(Vf), "house", OH, 0.8, budget=100, emis=True)
_pf.paint3d = lambda P, N: np.maximum(front_proj(P), [120.0, 60, 160])
print(f"caps, reveals, slits, niche {time.time() - t0:.0f} s")


# ---- the steps up to the door (three steps of 0.2 m), painted from the steps under his door
STEPS = [(1.40, 0.40, 0.597, 3.72, 880.0, 895.0), (1.65, 0.20, 0.40, 4.07, 895.0, 912.0), (1.90, -0.10, 0.20, 4.42, 912.0, 930.0)]
def step_paint(face, y0, y1, zf, r0, r1):
    """The steps: big blocks of his plain wall stone (his FRONT view draws them only 15 pixels high, with flowers
    at their ends, too small to stretch over a step), each step its own course of blocks."""
    k = STEPS.index(next(st for st in STEPS if st[1] == y0))
    def paint(P2):
        if face == "front":            # P2 = (x, y)
            u, v = P2[:, 0], 0.30 - (P2[:, 1] - y0) / (y1 - y0) * 0.25
        elif face == "top":            # P2 = (x, z)
            u, v = P2[:, 0], 0.32 - np.clip(zf - P2[:, 1], 0, 0.34) * 0.9
        else:                          # the ends: P2 = (z, y)
            u, v = P2[:, 0] * (1 if face == "right" else -1), 0.30 - (P2[:, 1] - y0) / (y1 - y0) * 0.25
        return grid_paint(GREY_B, u + 0.37 * k, v, seed=20.0 + k + (0.5 if face == "top" else 0), relief=True)
    return paint
for k, (w, y0, y1, zf, r0, r1) in enumerate(STEPS):
    zb = 3.0
    flat(f"step{k}_front", [[-w, y0], [w, y0], [w, y1], [-w, y1]], [], lambda P, zf=zf: np.c_[P[:, 0], P[:, 1], np.full(len(P), zf)],
         [0, 0, 1.0], step_paint("front", y0, y1, zf, r0, r1), "ground", OL, 0.012 * SK, 1.0, game_step=0.5)
    flat(f"step{k}_top", [[-w, zb], [w, zb], [w, zf], [-w, zf]], [], lambda P, y1=y1: np.c_[P[:, 0], np.full(len(P), y1), P[:, 1]],
         [0, 1.0, 0], step_paint("top", y0, y1, zf, r0, r1), "ground", OL, 0.012 * SK, 1.0, game_step=0.5)
    for sgn, nm in ((1, "right"), (-1, "left")):
        flat(f"step{k}_{nm}", [[zb, y0], [zf, y0], [zf, y1], [zb, y1]], [],
             lambda P, w=w, sgn=sgn: np.c_[np.full(len(P), sgn * w), P[:, 1], P[:, 0]], [sgn, 0, 0],
             step_paint(nm, y0, y1, zf, r0, r1), "ground", OL, 0.015 * SK, 0.6, game_step=0.5)


# ---- the floor: the empty-interior picture un-perspectived (a warp fitted to the chalk moon circle, taken as
# 2.4 m across, and to the foot of the back wall)
def homog_fit(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y, -u]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y, -v])
    return np.linalg.svd(np.array(A, float))[2][-1].reshape(3, 3)
HF = homog_fit([(-1.2, 0), (1.2, 0), (0, 1.2), (0, -1.2), (0, -2.45), (-1.7, -1.7), (1.7, -1.7)],
               [(655, 815), (1050, 815), (852, 860), (852, 770), (850, 690), (560, 720), (1150, 720)])
_fl = poly_mask(EMPTY.fg.shape, [[(500, 695), (1480, 695), (1540, 820), (1530, 941), (250, 941), (300, 880), (480, 860), (490, 760)]])
_h, _s, _v = hsv(EMPTY.pic)
_moon = poly_mask(EMPTY.fg.shape, [[(640, 760), (1065, 760), (1065, 872), (640, 872)]])
_light = (_v > 0.62) & (_s < 0.32) & ~_moon                   # the pools of moonlight on the floor: not paint
FLOOR_W = B.OnlyFrom(EMPTY, _fl & ~nd.binary_dilation(_light, iterations=4), period=(40, 25))
def floor_paint(P2):
    X, Z = P2[:, 0], P2[:, 1]
    q = np.c_[X, Z, np.ones(len(X))] @ HF.T
    c, r = q[:, 0] / q[:, 2], q[:, 1] / q[:, 2]
    r = np.where(r > 936, 936 - (r - 936), r)
    return FLOOR_W.colour(c, r), FLOOR_W.bump(c, r, 60.0, [(0.01, 0.08, 0.012), (0.004, 0.02, 0.003)])
_circ = np.c_[np.sin(np.linspace(0, 2 * np.pi, 96, endpoint=False)), np.cos(np.linspace(0, 2 * np.pi, 96, endpoint=False))] * 2.53
flat("floor", _circ, [], lambda P: np.c_[P[:, 0], np.full(len(P), FLOOR), P[:, 1]], [0, 1.0, 0], floor_paint, "house", IL,
     0.012 * SK, 1.0, game_step=0.35)


# ---- the stair: 46 treads, 1.0 m wide, climbing round the wall from -50 degrees, breaking off over the door
S_ = STAIR; NS = S_["n"]
TREAD_SW = (200.0, 470.0, 758.0, 778.0)       # empty-interior: a tread's top (columns: wall end .. open end; rows)
RISER_SW = (200.0, 470.0, 780.0, 812.0)
def tri(x):
    return 1 - np.abs(np.mod(x, 2) - 1)
def tread_uv(st):            # st = (r, arc along the walking line, tread number)
    c = TREAD_SW[1] - (st[:, 0] - S_["r0"]) / (S_["r1"] - S_["r0"]) * (TREAD_SW[1] - TREAD_SW[0])
    r = TREAD_SW[2] + tri(st[:, 1] / 0.25) * (TREAD_SW[3] - TREAD_SW[2]) + 0 * st[:, 2]
    return EMPTY.colour(c + 37 * np.mod(st[:, 2], 3), r)
def riser_uv(st):            # st = (r, height up the riser 0..1, tread number)
    c = RISER_SW[1] - (st[:, 0] - S_["r0"]) / (S_["r1"] - S_["r0"]) * (RISER_SW[1] - RISER_SW[0])
    r = RISER_SW[3] - st[:, 1] * (RISER_SW[3] - RISER_SW[2])
    return EMPTY.colour(c + 37 * np.mod(st[:, 2], 3), r)
def in_stone(st):            # st = (along, up) in metres: the inside wall's stone (LEFT picture), mirrored back and forth
    c = 1010 + tri(st[:, 0] * 71.7 / 260) * 260; r = 430 - tri(st[:, 1] * 71.7 / 220) * 220
    return IN_W.colour(c, r)
def stair_stone(st):         # st = (along, up) in metres: the stair's side, plain stone block by block
    st = np.asarray(st, float)
    return 0.9 * grid_paint(GREY_B, st[:, 0], st[:, 1], seed=2.0)
def soffit_stone(st):        # st = (along, out from the open edge): under the stair, the warm stone of the breach
    st = np.asarray(st, float)
    return grid_paint(WARM_B, st[:, 0], st[:, 1], seed=3.0, joint=0.25)
STAIR_GLOW = lambda P: np.full(len(P), 0.22)      # the stair's sides and underside are lit from below (no black)
def phi_end(r):              # the last tread is broken off on a slant: whole at the wall, a third at the open edge
    return S_["t0"] - (NS - 1) * S_["dt"] - S_["dt"] * (0.35 + 0.65 * (r - S_["r0"]) / (S_["r1"] - S_["r0"]))
def r_wall(y):
    return R_in(y) + 0.04
def polar(r, ph, y):
    return np.c_[r * np.sin(ph * D2R), y, r * np.cos(ph * D2R)]
g_ = 0.02 * SK
TV, TF, TS, RV, RF, RS = [], [], [], [], [], []
TG, RG = [], []
for i in range(NS):
    pa = S_["t0"] - i * S_["dt"]; pb = pa - S_["dt"]; h = FLOOR + (i + 1) * S_["rise"]; hb = h - S_["rise"]
    rw = float(r_wall(h))
    nr = max(3, int(np.ceil((rw - S_["r0"]) / g_)) + 1); nphi = max(3, int(np.ceil(S_["dt"] * D2R * 2.0 / g_)) + 1)
    rr_ = np.linspace(S_["r0"], rw, nr); uu = np.linspace(0, 1, nphi)
    R2, U2 = np.meshgrid(rr_, uu, indexing="ij")
    pend = phi_end(R2) if i == NS - 1 else pb
    PH = pa + (pend - pa) * U2
    V = polar(R2.ravel(), PH.ravel(), np.full(R2.size, h))
    ids = np.arange(R2.size).reshape(nr, nphi)
    F = np.r_[np.c_[ids[:-1, :-1].ravel(), ids[1:, :-1].ravel(), ids[:-1, 1:].ravel()],
              np.c_[ids[1:, :-1].ravel(), ids[1:, 1:].ravel(), ids[:-1, 1:].ravel()]]
    o = sum(len(v) for v in TV); TV.append(V); TF.append(F + o)
    TS.append(np.c_[R2.ravel(), (pa - PH.ravel()) * D2R * 2.0, np.full(R2.size, i)])
    # game: two pieces along, one across
    Rg, Ug = np.meshgrid([S_["r0"], rw], [0, 0.5, 1], indexing="ij")
    PHg = pa + ((phi_end(Rg) if i == NS - 1 else pb) - pa) * Ug
    TG.append(polar(Rg.ravel(), PHg.ravel(), np.full(Rg.size, h)))
    # riser at the front of the tread
    ny = max(2, int(np.ceil(S_["rise"] / g_)) + 1)
    R3, Y3 = np.meshgrid(rr_, np.linspace(hb, h, ny), indexing="ij")
    V = polar(R3.ravel(), np.full(R3.size, pa), Y3.ravel())
    ids = np.arange(R3.size).reshape(nr, ny)
    F = np.r_[np.c_[ids[:-1, :-1].ravel(), ids[1:, :-1].ravel(), ids[:-1, 1:].ravel()],
              np.c_[ids[1:, :-1].ravel(), ids[1:, 1:].ravel(), ids[:-1, 1:].ravel()]]
    o = sum(len(v) for v in RV); RV.append(V); RF.append(F + o)
    RS.append(np.c_[R3.ravel(), (Y3.ravel() - hb) / S_["rise"], np.full(R3.size, i)])
    RG.append(polar(np.array([S_["r0"], rw, S_["r0"], rw]), np.full(4, pa), np.array([hb, hb, h, h])))
def grid_faces(k, a, b):
    ids = np.arange(a * b).reshape(a, b) + k
    return np.r_[np.c_[ids[:-1, :-1].ravel(), ids[1:, :-1].ravel(), ids[:-1, 1:].ravel()],
                 np.c_[ids[1:, :-1].ravel(), ids[1:, 1:].ravel(), ids[:-1, 1:].ravel()]]
V = np.concatenate(TV); F = np.concatenate(TF)
F = B.orient(V, F, [0, 1.0, 0])
TGV = np.concatenate(TG); TGF = np.concatenate([grid_faces(6 * k, 2, 3) for k in range(NS)])
uv_part("stair_treads", V, F, np.concatenate(TS), tread_uv, "house", IL, 1.0,
        game=lambda: (TGV, B.orient(TGV, TGF, [0, 1.0, 0])))
V = np.concatenate(RV); F = np.concatenate(RF)
def riser_want(V, F):
    c = V[F].mean(1); ph = np.arctan2(c[:, 0], c[:, 2])
    return np.c_[np.cos(ph), np.zeros(len(ph)), -np.sin(ph)]          # facing the way you come up (angle rising)
F = B.orient(V, F, riser_want(V, F))
RGV = np.concatenate(RG); RGF = np.concatenate([np.array([[0, 1, 2], [1, 3, 2]]) + 4 * k for k in range(NS)])
uv_part("stair_risers", V, F, np.concatenate(RS), riser_uv, "house", IL, 1.0,
        game=lambda: (RGV, B.orient(RGV, RGF, riser_want(RGV, RGF))))
# the stair's open side (radius 1.5 m) and its underside: a smooth spiral 0.42 m under the line of the steps
def pitch(ph):
    return FLOOR + (S_["t0"] - ph) / S_["dt"] * S_["rise"]
ph_floor = S_["t0"] - (S_["soffit"] / S_["rise"]) * S_["dt"]
ph_last = float(phi_end(S_["r0"]))
pts = [(S_["t0"], FLOOR), (S_["t0"], FLOOR + S_["rise"])]
for i in range(NS):
    pa = S_["t0"] - i * S_["dt"]; pb = max(pa - S_["dt"], ph_last) if i == NS - 1 else pa - S_["dt"]
    h = FLOOR + (i + 1) * S_["rise"]
    if i > 0:
        pts.append((pa, h))
    pts.append((pb, h))
nsoff = max(8, int((ph_last - ph_floor) / -2.0))
for ph in np.linspace(ph_last, ph_floor, nsoff):
    pts.append((ph, max(pitch(ph) - S_["soffit"], FLOOR)))
SIDE_POLY = np.array([(-ph * D2R * S_["r0"], y) for ph, y in pts])
SIDE_POLY = SIDE_POLY[np.r_[True, np.linalg.norm(np.diff(SIDE_POLY, axis=0), axis=1) > 1e-6]]
def side3d(P2):
    return polar(np.full(len(P2), S_["r0"]), -P2[:, 0] / (D2R * S_["r0"]), P2[:, 1])
def side_want(V):
    return -L.normalize(np.c_[V[:, 0], 0 * V[:, 0], V[:, 2]])
Ps, Fs = B.face2d(SIDE_POLY, [], g_)
Vs = side3d(Ps); Fs = B.orient(Vs, Fs, side_want(Vs[Fs].mean(1)))
def side_game():
    Pg, Fg = B.face2d(densify(SIDE_POLY, 0.3), [], 0.3); Vg = side3d(Pg)
    return Vg, B.orient(Vg, Fg, side_want(Vg[Fg].mean(1)))
uv_part("stair_side", Vs, Fs, Ps, stair_stone, "house", IL, 0.8, game=side_game, emis=STAIR_GLOW)
# underside
nph = int(abs(ph_last - ph_floor) * D2R * 2.0 / g_) + 2; nr = int(1.0 / g_) + 2
PHs, Rs_ = np.meshgrid(np.linspace(ph_floor, ph_last, nph), np.linspace(S_["r0"], 2.55, nr), indexing="ij")
Ys = pitch(PHs) - S_["soffit"]
Vu = polar(Rs_.ravel(), PHs.ravel(), Ys.ravel()); Fu = grid_faces(0, nph, nr)
Fu = B.orient(Vu, Fu, [0, -1.0, 0])
PHg, Rg_ = np.meshgrid(np.linspace(ph_floor, ph_last, int(abs(ph_last - ph_floor) / 7.2) + 2), [S_["r0"], 2.55], indexing="ij")
Vug = polar(Rg_.ravel(), PHg.ravel(), (pitch(PHg) - S_["soffit"]).ravel()); Fug = grid_faces(0, PHg.shape[0], 2)
uv_part("stair_under", Vu, Fu, np.c_[-PHs.ravel() * D2R * 2.0, Rs_.ravel() - S_["r0"]], soffit_stone, "house", IL, 0.5,
        game=lambda: (Vug, B.orient(Vug, Fug, [0, -1.0, 0])), emis=STAIR_GLOW)
# the broken end: a rough slanted face from the underside up to the last tread
rr_ = np.linspace(S_["r0"], 2.5, 12); pe = phi_end(rr_)
ytop = FLOOR + NS * S_["rise"]; ybot = pitch(pe) - S_["soffit"]
ne = max(4, int(0.8 / g_))
E_R, E_T = np.meshgrid(np.linspace(S_["r0"], 2.5, int(1.0 / g_) + 2), np.linspace(0, 1, ne), indexing="ij")
E_P = phi_end(E_R) - 1.5 * np.sin(E_R * 17) * np.sin(E_T * 9)          # ragged
E_Y = pitch(phi_end(E_R)) - S_["soffit"] + E_T * (ytop - (pitch(phi_end(E_R)) - S_["soffit"]))
Ve = polar(E_R.ravel(), E_P.ravel(), E_Y.ravel()); Fe = grid_faces(0, *E_R.shape)
end_dir = -np.array([np.cos(ph_last * D2R), 0, -np.sin(ph_last * D2R)])
Fe = B.orient(Ve, Fe, end_dir)
E_Rg, E_Tg = np.meshgrid([S_["r0"], 2.0, 2.5], [0, 1], indexing="ij")
Veg = polar(E_Rg.ravel(), phi_end(E_Rg).ravel(), (pitch(phi_end(E_Rg)) - S_["soffit"] + E_Tg * (ytop - pitch(phi_end(E_Rg)) + S_["soffit"])).ravel())
uv_part("stair_end", Ve, Fe, np.c_[E_R.ravel() * 2, E_Y.ravel()], stair_stone, "house", IL, 0.6,
        game=lambda: (Veg, B.orient(Veg, grid_faces(0, 3, 2), end_dir)), emis=STAIR_GLOW)
print(f"steps, floor, stair {time.time() - t0:.0f} s")


# ---- the arched recess on the right inside, with two stone shelves and a stone table (RIGHT picture)
RING_RB = B.Ring(lambda y: R_in(y) + 0.32, R0, SEAM * D2R, inward=True)
REC_PIC = (1145.0, 953.0, 84.0)               # the recess in the RIGHT picture: middle column, floor row, px a metre
def rec_proj(P, N=None):
    t = np.arctan2(P[:, 0], P[:, 2]) / D2R
    s = wrap180(t - _rc) * D2R * 2.6
    return IN_W.colour(REC_PIC[0] - s * REC_PIC[2], REC_PIC[1] - (P[:, 1] - FLOOR) * REC_PIC[2])
def rec_stone(st):
    return rec_proj(RING_IN.to3d(np.asarray(st)[:, :2]))
reveal("recess_sides", RECESS_Q, RECESS_Q, RING_IN, RING_RB, inner_macro, ident, RECESS_SY,
       lambda xy: sy_to_q(xy, _rc, R_in), IL, 0.8, depth_fold=0.3).uvpaint = rec_stone
PARTS[-1].C = rec_stone(PARTS[-1].st)
_Pr, _Fr = B.face2d(RECESS_Q, [], 0.015 * SK)
_Vr = RING_RB.to3d(_Pr)
_pr = add("recess_back", _Vr, B.orient(_Vr, _Fr, RING_RB.frame(_Pr[_Fr].mean(1))[2]), rec_proj(_Vr), "house", IL, 0.9,
          game=lambda: (lambda P, F: (RING_RB.to3d(P), B.orient(RING_RB.to3d(P), F, RING_RB.frame(P[F].mean(1))[2])))(*B.face2d(RECESS_Q, [], 0.35)))
_pr.paint3d = rec_proj
def sector_box(name, t0_, t1_, r0_, r1_, y0_, y1_, paint, mat=IL, n=24):
    """A curved stone slab (a shelf, the table top, a leg): an annular piece between two angles and radii."""
    ts = np.linspace(t0_, t1_, n); out_V, out_F = [], []
    def ring_pts(r, y):
        return polar(np.full(n, r), ts, np.full(n, y))
    loops = [ring_pts(r0_, y0_), ring_pts(r1_, y0_), ring_pts(r1_, y1_), ring_pts(r0_, y1_)]
    V = np.concatenate(loops); F = []
    for k in range(4):
        a = np.arange(n) + k * n; b = np.arange(n) + ((k + 1) % 4) * n
        F += [np.c_[a[:-1], b[:-1], a[1:]], np.c_[b[:-1], b[1:], a[1:]]]
    for e in (0, n - 1):
        F.append(np.array([[e, n + e, 2 * n + e], [e, 2 * n + e, 3 * n + e]]))
    F = np.concatenate(F)
    c = np.array([np.mean(V[:, 0]), (y0_ + y1_) / 2, np.mean(V[:, 2])])
    mid = polar(np.array([(r0_ + r1_) / 2]), np.array([(t0_ + t1_) / 2]), np.array([(y0_ + y1_) / 2]))[0]
    cen = V[F].mean(1)
    ph = np.arctan2(cen[:, 0], cen[:, 2]); rr = np.hypot(cen[:, 0], cen[:, 2])
    want = cen - polar(np.full(len(cen), (r0_ + r1_) / 2), ph / D2R, np.full(len(cen), (y0_ + y1_) / 2))
    F = B.orient(V, F, want)
    Vs_, Fs_ = V, F
    for _ in range(3 if not QUICK else 2):                                  # subdivide for the sculpt
        e = np.r_[Fs_[:, [0, 1]], Fs_[:, [1, 2]], Fs_[:, [2, 0]]]; e.sort(1)
        ue, inv = np.unique(e, axis=0, return_inverse=True)
        mids = (Vs_[ue[:, 0]] + Vs_[ue[:, 1]]) / 2
        m = inv.reshape(3, -1).T + len(Vs_)
        Vs_ = np.r_[Vs_, mids]
        Fs_ = np.r_[np.c_[Fs_[:, 0], m[:, 0], m[:, 2]], np.c_[m[:, 0], Fs_[:, 1], m[:, 1]], np.c_[m[:, 2], m[:, 1], Fs_[:, 2]], m]
    p = add(name, Vs_, Fs_, paint(Vs_), "house", mat, 0.8, game=lambda: (V, F))
    p.paint3d = paint
    return p
_rt0, _rt1 = RECESS["t0"] + 1.0, RECESS["t1"] - 1.0
def slab_paint(seed):
    """The shelves and the table top are stone slabs: painted from the inside wall's stone (a copy of the LEFT
    picture holding only wall stone), so their tops, fronts and ends all show real painted stone."""
    def f(P, N=None):
        s = wrap180(np.arctan2(P[:, 0], P[:, 2]) / D2R - _rc) * D2R * 2.6
        return in_stone(np.c_[s + seed, (np.hypot(P[:, 0], P[:, 2]) + P[:, 1]) * 0.7])
    return f
sector_box("shelf_low", _rt0, _rt1, 2.50, 2.83, FLOOR + 1.76, FLOOR + 1.84, slab_paint(0.0))
sector_box("shelf_high", _rt0 + 2, _rt1 - 2, 2.50, 2.83, FLOOR + 2.56, FLOOR + 2.64, slab_paint(1.3))
sector_box("table_top", _rt0 + 2.5, _rt1 - 2.5, 2.28, 2.80, FLOOR + 0.84, FLOOR + 0.96, slab_paint(2.1))
def leg_paint(c0):
    def f(P, N=None):
        return INS.colour(c0 + 10 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 40), 945 - (P[:, 1] - FLOOR) * 84 * 0.95)
    return f
sector_box("table_leg_a", _rt0 + 4.0, _rt0 + 9.0, 2.38, 2.72, FLOOR, FLOOR + 0.84, leg_paint(1012.0))
sector_box("table_leg_b", _rt1 - 9.0, _rt1 - 4.0, 2.38, 2.72, FLOOR, FLOOR + 0.84, leg_paint(1275.0))


# ---- the two door leaves, each its own node turning on its own hinge; both swing inward
ZD_IN, ZD_OUT = 2.46, 2.54                       # the leaves' inside and outside faces
_Rr = (DOOR["x"] ** 2 + (DOOR["crown"] - DOOR["spring"]) ** 2) / (2 * (DOOR["crown"] - DOOR["spring"]))
_cy = DOOR["crown"] - _Rr
def arch_y(x):
    return _cy + np.sqrt(np.maximum(_Rr ** 2 - np.asarray(x) ** 2, 0))
def leaf(name, sgn):
    xs = np.linspace(0.56, 0.006, 14) * sgn
    out = np.r_[[[0.006 * sgn, FLOOR + 0.008], [0.56 * sgn, FLOOR + 0.008]], np.c_[xs, arch_y(xs) - 0.03]]
    if sgn < 0:
        out = out[::-1]
    def front(P2):
        c, r = door_pic(P2[:, 0], P2[:, 1])
        return FOUR.colour(c, r), FOUR.bump(c, r, PPM / DK, [(0.004, 0.04, 0.012), (0.0015, 0.008, 0.002)])
    def back(P2):
        c, r = in_door_pic(P2[:, 0], P2[:, 1])
        return INS.colour(c, r), INS.bump(c, r, 80.0, [(0.004, 0.04, 0.010), (0.0015, 0.008, 0.002)])
    pf = flat(f"{name}_out", out, [], lambda P: np.c_[P[:, 0], P[:, 1], np.full(len(P), ZD_OUT)], [0, 0, 1.0], front,
              name, OL, 0.008 * SK, 1.0, game_step=0.3)
    pb = flat(f"{name}_in", out, [], lambda P: np.c_[P[:, 0], P[:, 1], np.full(len(P), ZD_IN)], [0, 0, -1.0], back,
              name, OL, 0.008 * SK, 0.9, game_step=0.3)
    ring_o = np.c_[out, np.full(len(out), ZD_OUT)]; ring_i = np.c_[out, np.full(len(out), ZD_IN)]
    od = densify(out, 0.3)
    Vg, Fg, _, _ = B.loft(np.c_[od, np.full(len(od), ZD_OUT)], np.c_[od, np.full(len(od), ZD_IN)], 2, closed=True)
    cen = np.array([0.28 * sgn, FLOOR + 1.2, 2.5])
    Fg = B.orient(Vg, Fg, Vg[Fg].mean(1) - cen)
    of = densify(out, 0.01 * SK)
    V, F, s, tt = B.loft(np.c_[of, np.full(len(of), ZD_OUT)], np.c_[of, np.full(len(of), ZD_IN)], 6, closed=True)
    F = B.orient(V, F, V[F].mean(1) - cen)
    pe = add(f"{name}_edge", V, F, FOUR.colour(*door_pic(V[:, 0] * 0.9, V[:, 1])), name, OL, 0.4, game=lambda: (Vg, Fg))
    pe.paint3d = lambda P, N: FOUR.colour(*door_pic(P[:, 0] * 0.9, P[:, 1]))
leaf("door", 1); leaf("door_2", -1)
HINGE = (0.56, FLOOR, ZD_IN); HINGE_2 = (-0.56, FLOOR, ZD_IN)
print(f"recess, door {time.time() - t0:.0f} s")


# ---- the ground: a heap of tumbled stone and moss round the foot, flat on the path to the steps
# His views heap the rubble up against the wall's foot, highest under the breach (front-left, where the leaning
# slab lies) and lower round the back and the right; the straight path from the steps is kept flat and clear.
# Painted from a copy of the main painting's foot that holds what lies on the ground between the blocks: mostly
# the stone and the moss (with dark earth between), and in patches the maroon and green ivy and small flowers
# (the blocks themselves are modelled).
_hG, _sG, _vG = hsv(MAIN.img)
_gfoot = poly_mask(MAIN.fg.shape, [[(100, 1180), (950, 1180), (950, 1500), (100, 1500)]])
_gflower = ((_hG > 270) & (_hG <= 320) & (_sG > 0.35) & (_vG > 0.45))
_gmaroon = ((_hG > 320) | (_hG < 14)) & (_sG > 0.42)
GROUND_PIC = B.OnlyFrom(MAIN, MAIN.fg & _gfoot & (leafy(MAIN.img) | ((_vG < 0.30) & (_vG > 0.08)))
                        & ~((_sG < 0.30) & (_vG > 0.30)), period=(19, 15))
GROUND_STONE = B.OnlyFrom(MAIN, MAIN.fg & _gfoot & ~_gflower & ~_gmaroon & (_vG > 0.12), period=(23, 17))
GROUND_SW = (520.0, 1290.0, 180.0, 150.0)        # the ivy and moss patch at the main painting's foot (col, row, w, h)
STONE_SW = (180.0, 1230.0, 560.0, 220.0)         # the stone and moss of the main painting's foot (col, row, w, h)
def ground_h(X, Z):
    r = np.hypot(X, Z); t = np.arctan2(X, Z) / D2R
    path = B.smoothstep(1.9, 1.3, np.abs(X)) * B.smoothstep(2.4, 3.2, Z)
    top = 0.75 + 0.65 * np.exp(-(wrap180(t + 72) / 40) ** 2)            # 1.4 m under the breach, 0.75 m elsewhere
    mound = top * B.smoothstep(7.2, 3.3, r) ** 1.4 * (1 - path)
    lumps = (0.10 * np.sin(X * 2.3 + 0.5) * np.sin(Z * 1.9) + 0.06 * np.sin(X * 4.7 + Z * 3.1)) * B.smoothstep(7.4, 4.5, r)
    return mound + (lumps + 0.03 * np.sin(X * 2.3) * np.sin(Z * 1.9)) * (1 - path) - 0.12 * B.smoothstep(7.0, 7.6, r)
def ground_paint(P2):
    X, Z = P2[:, 0], P2[:, 1]
    wx = X + 0.35 * np.sin(Z * 0.9 + 1.0); wz = Z + 0.35 * np.sin(X * 0.8 + 2.0)       # a gentle warp: no straight repeats
    c = GROUND_SW[0] + tri(wx * 60 / GROUND_SW[2]) * GROUND_SW[2]
    r = GROUND_SW[1] + tri(wz * 60 / GROUND_SW[3]) * GROUND_SW[3]
    cs_ = STONE_SW[0] + tri(wx * 60 / STONE_SW[2]) * STONE_SW[2]
    rs_ = STONE_SW[1] + tri(wz * 60 / STONE_SW[3]) * STONE_SW[3]
    ivy = B.smoothstep(0.25, 0.55, 0.5 + 0.5 * np.sin(X * 0.9 + 1.3) * np.sin(Z * 1.1 + 0.4))     # ivy in patches
    C = GROUND_STONE.colour(cs_, rs_) * (1 - ivy[:, None]) + GROUND_PIC.colour(c, r) * ivy[:, None]
    hgt = GROUND_STONE.bump(cs_, rs_, 60.0, [(0.012, 0.10, 0.04)]) * (1 - ivy) + GROUND_PIC.bump(c, r, 60.0, [(0.01, 0.08, 0.02)]) * ivy
    return C, hgt + ground_h(X, Z)
_go = np.c_[np.sin(np.linspace(0, 2 * np.pi, 120, endpoint=False)), np.cos(np.linspace(0, 2 * np.pi, 120, endpoint=False))]
_go = _go * (7.6 + 0.25 * np.sin(np.linspace(0, 2 * np.pi, 120, endpoint=False) * 5))[:, None]
_gh = np.c_[np.sin(np.linspace(0, 2 * np.pi, 64, endpoint=False)), np.cos(np.linspace(0, 2 * np.pi, 64, endpoint=False))] * 3.28
gp = flat("ground", _go, [_gh], lambda P: np.c_[P[:, 0], np.zeros(len(P)), P[:, 1]], [0, 1.0, 0], ground_paint, "ground", GR,
          0.03 * SK, 0.5, game_step=0.45)
def ground_game():
    Pg, Fg = B.face2d(_go, [_gh], 0.45)
    Vg = np.c_[Pg[:, 0], ground_h(Pg[:, 0], Pg[:, 1]), Pg[:, 1]]
    return Vg, B.orient(Vg, Fg, [0, 1, 0])
gp.game = ground_game
print(f"ground {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ props: trees, fallen blocks, the slab, the beams
# Each is painted from a copy of one of his pictures that holds that one material alone (never his file):
#   blossom  the main painting's two tree crowns, their pink-lilac flowers only: the plum background and the
#            twigs between the flowers are replaced by flowers next to them, so a crown is flowers all over
#   bark     the main painting's twisted trunks (the right-hand tree, columns 690-790, rows 900-1190, and the
#            top tree), brown bark pixels only
#   rubble   the big fallen blocks at the main painting's foot (the leaning slab, the blocks in front), their
#            stone and moss only (no flowers, ivy leaves or dark gaps)
#   wood     the big fallen beam across the top of the empty-interior picture (right of the moon)
# Where they stand: the FRONT, REAR and LEFT views give each tree's trunk line and crown box (in metres with
# the same rulers as the wall); the main painting gives the blocks and the slab, round the foot.
hM, sM, vM = hsv(MAIN.img)
_crowns = poly_mask(MAIN.fg.shape, [[(630, 730), (925, 730), (925, 915), (630, 915)],
                                    [(155, 30), (480, 30), (480, 215), (155, 215)]])
_blos = MAIN.fg & _crowns & (hM > 255) & (hM < 335) & (sM > 0.2) & (vM > 0.52)
BLOS = B.OnlyFrom(MAIN, _blos, period=(23, 17))           # his flowers at their brightest: pink-lilac petals only
_trunks = poly_mask(MAIN.fg.shape, [[(690, 900), (790, 900), (790, 1190), (690, 1190)],
                                    [(300, 190), (370, 190), (370, 330), (300, 330)]])
BARK = B.OnlyFrom(MAIN, MAIN.fg & _trunks & ((hM < 40) | (hM > 340)) & (sM > 0.25) & (vM > 0.10) & (vM < 0.65),
                  period=(9, 13))
_rub_boxes = [(352, 1300, 195, 92), (178, 1222, 118, 74), (688, 1262, 124, 70), (203, 1366, 138, 86),
              (687, 1374, 125, 62), (100, 1095, 130, 185)]
_rub = poly_mask(MAIN.fg.shape, [[(c, r), (c + w, r), (c + w, r + h), (c, r + h)] for c, r, w, h in _rub_boxes])
_flower = ((hM > 270) & (hM <= 320) & (sM > 0.35) & (vM > 0.45)) | (((hM > 320) | (hM < 14)) & (sM > 0.55))
RUB = B.OnlyFrom(MAIN, MAIN.fg & _rub & ~_flower & (vM > 0.16), period=(31, 23))
_hE, _sE, _vE = hsv(EMPTY.img)
_beam = poly_mask(EMPTY.img.shape, [[(1018, 0), (1078, 0), (1142, 148), (1102, 170), (1030, 30)]])
WOOD = B.OnlyFrom(EMPTY, _beam & ((_hE < 45) | (_hE > 320)) & (_vE > 0.08) & (_sE > 0.12), period=(11, 9))
WOOD_SW = (WOOD, (1043, 18), (1112, 142), 22, 100.0)          # the beam's centre line, half width (px), px a metre
BARK_SW = ((737, 1150), (760, 930), 13)                        # the right-hand trunk's centre line, half width (px)
M_PPM = 59.0                                                    # the main painting: pixels a metre at the foot


def save_material_checks():
    """Write each material copy beside his picture (scratch, for checking that only that material is there)."""
    for nm_, pic in (("blossom", BLOS), ("bark", BARK), ("rubble", RUB), ("wood", WOOD)):
        Image.fromarray(np.clip(pic.pic, 0, 255).astype(np.uint8)).save(os.path.join(WORK, "u1", f"mat_{nm_}.jpg"), quality=85)


def noise3(P, seed, f=1.0, k=3):
    """Smooth 3D noise about -1..1: a few sine waves in random directions, octave by octave."""
    rng = np.random.default_rng(seed); out = np.zeros(len(P)); a = 1.0; tot = 0.0
    for o in range(k):
        for _ in range(3):
            d = L.normalize(rng.normal(size=3)[None])[0]
            out += a * np.sin(P @ d * f * (2.1 ** o) * 2 * np.pi + rng.random() * 6.283); tot += a
        a *= 0.5
    return out / tot * 2.2


def triplanar(pic, box, ppm, P, N, off=(0.0, 0.0, 0.0), relief=None, k=4):
    """Paint from one box of a material-only copy, projected along the three axes and blended by the normal
    (so tops, sides and ends of a block or a blossom clump all get real painted stone or flowers)."""
    c0, r0, w, h = box
    Wt = np.abs(N) ** k; Wt /= Wt.sum(1, keepdims=True)
    P = P + np.asarray(off, float)
    col = np.zeros((len(P), 3)); hgt = np.zeros(len(P))
    for ax, (i, j) in enumerate(((2, 1), (0, 2), (0, 1))):
        c = c0 + tri(P[:, i] * ppm / w) * w; r = r0 + tri(-P[:, j] * ppm / h) * h
        col += Wt[:, ax:ax + 1] * pic.colour(c, r)
        if relief is not None:
            hgt += Wt[:, ax] * pic.bump(c, r, ppm, relief)
    return col, hgt


def cube_mesh(n):
    """A welded cube [-1,1]^3, each face an n x n grid, faces turned outward."""
    g = np.linspace(-1, 1, n); A, Bq = [m.ravel() for m in np.meshgrid(g, g, indexing="ij")]
    ids = np.arange(n * n).reshape(n, n)
    q = np.c_[ids[:-1, :-1].ravel(), ids[1:, :-1].ravel(), ids[:-1, 1:].ravel(), ids[1:, 1:].ravel()]
    Fq = np.r_[q[:, [0, 1, 2]], q[:, [1, 3, 2]]]
    Vs, Fs, off = [], [], 0
    for ax in range(3):
        for s in (-1.0, 1.0):
            P = np.zeros((n * n, 3)); P[:, ax] = s; P[:, (ax + 1) % 3] = A; P[:, (ax + 2) % 3] = Bq
            Vs.append(P); Fs.append(Fq + off); off += n * n
    V = np.concatenate(Vs); F = np.concatenate(Fs)
    _, idx, inv = np.unique(np.round(V * 1e5).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    V = V[idx]; F = inv.ravel()[F]
    F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    return V, B.orient(V, F, V[F].mean(1))


def rot_y(a_deg):
    a = a_deg * D2R
    return np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])


def rot_x(a_deg):
    a = a_deg * D2R
    return np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])


def block_tri(pic, box, dims, P, N, seed, relief=None, k=4):
    """Paint a block from one box of the rubble copy along the block's own three axes, each face fitted inside the
    box (squeezed if the face is bigger than the box at his scale), placed at a random spot in it: no mirrored
    repeats on a face."""
    c0, r0, w, h = box
    rng = np.random.default_rng(seed)
    Wt = np.abs(N) ** k; Wt /= Wt.sum(1, keepdims=True)
    col = np.zeros((len(P), 3)); hgt = np.zeros(len(P))
    for ax, (i, j) in enumerate(((2, 1), (0, 2), (0, 1))):
        pu = min(M_PPM, 0.94 * w / dims[i]); pv = min(M_PPM, 0.94 * h / dims[j])
        su = (w - dims[i] * pu) * rng.random(); sv = (h - dims[j] * pv) * rng.random()
        c = np.clip(c0 + su + (P[:, i] + dims[i] / 2) * pu, c0, c0 + w)
        r = np.clip(r0 + sv + (dims[j] / 2 - P[:, j]) * pv, r0, r0 + h)
        col += Wt[:, ax:ax + 1] * pic.colour(c, r)
        if relief is not None:
            hgt += Wt[:, ax] * pic.bump(c, r, M_PPM, relief)
    return col, hgt


def stone_block(name, centre, Rm, dims, seed, box, node="props", mat=PR, weight=0.5, budget=120):
    """A fallen block: a box with softly rounded edges, two to four corners knocked off, a little uneven,
    then the stone's own light and dark raised as relief; painted from the rubble copy along the block's own
    axes. Rm turns the block's axes into the world's (columns = the block's x, y, z)."""
    rng = np.random.default_rng(seed)
    dims = np.asarray(dims, float); e = dims / 2
    n = int(np.clip(max(dims) / (0.045 * SK), 8, 60))
    U, F = cube_mesh(n)
    q = U / (np.sum(np.abs(U) ** 6, 1) ** (1 / 6))[:, None] * e
    for _ in range(rng.integers(2, 5)):
        nc = L.normalize((rng.choice([-1.0, 1.0], 3) + rng.normal(0, 0.35, 3))[None])[0]
        d = np.abs(nc) @ e - rng.uniform(0.12, 0.30) * min(dims)
        ex = q @ nc - d; m = ex > 0; q[m] -= ex[m, None] * nc
    q += L.normalize(U) * (0.018 * min(dims) * noise3(q, seed, f=0.8))[:, None]
    Nl = L.vertex_normals(q, F)
    _, hgt = block_tri(RUB, box, dims, q, Nl, seed, relief=[(0.012, 0.08, 0.025), (0.004, 0.02, 0.005)])
    q = q + Nl * hgt[:, None]
    V = q @ Rm.T + np.asarray(centre, float)
    p = add(name, V, F, np.zeros((len(V), 3)), node, mat, weight, budget=budget)
    c_ = np.asarray(centre, float)
    p.paint3d = lambda P, N, c_=c_, Rm=Rm: block_tri(RUB, box, dims, (P - c_) @ Rm, N @ Rm, seed)[0]
    p.C = p.paint3d(V, L.vertex_normals(V, F))
    return p


def pt3(r, t_deg, y):
    return np.array([r * np.sin(t_deg * D2R), y, r * np.cos(t_deg * D2R)])


# ---- the fallen blocks round the foot (main painting: big ones at the foot of the breach and to the right, the
# rest scattered); the path to the steps is kept clear: nothing within 1 m of the door's middle line in front of it
BIG_BLOCKS = [(-36, 5.25, 2.2, 1.0, 1.2), (-62, 4.65, 1.6, 1.25, 1.3), (-84, 5.4, 1.9, 0.9, 1.1), (-101, 4.55, 1.2, 1.0, 1.0),
              (-22, 6.4, 1.2, 0.6, 0.9), (32, 5.1, 1.7, 1.0, 1.2), (52, 6.2, 1.1, 0.7, 0.9), (78, 4.65, 1.4, 0.9, 1.0),
              (98, 5.7, 1.0, 0.6, 0.8), (122, 4.75, 1.5, 0.9, 1.1), (160, 4.85, 1.3, 0.8, 1.0), (192, 5.5, 1.6, 0.8, 1.1),
              (215, 4.65, 1.1, 0.9, 0.9), (-150, 4.95, 1.4, 0.8, 1.0), (-172, 6.0, 1.0, 0.6, 0.8), (-78, 6.7, 1.0, 0.5, 0.7),
              (17, 6.7, 0.9, 0.5, 0.7),
              # heaped against the wall's foot (his views: big tumbled blocks rising against it, most under the breach)
              (-48, 4.25, 1.3, 0.9, 1.0), (-74, 4.15, 1.5, 1.0, 1.1), (-96, 4.25, 1.2, 0.9, 1.0), (-118, 4.3, 1.3, 0.8, 1.0),
              (-136, 4.2, 1.1, 0.8, 0.9), (62, 4.2, 1.2, 0.8, 1.0), (140, 4.15, 1.1, 0.7, 0.9), (-160, 4.2, 1.0, 0.7, 0.9),
              (180, 4.3, 1.2, 0.8, 1.0), (102, 4.2, 1.0, 0.7, 0.8), (-60, 5.1, 1.0, 0.7, 0.9), (-86, 4.9, 0.9, 0.6, 0.8),
              (-30, 4.5, 1.0, 0.7, 0.8), (35, 4.3, 1.0, 0.7, 0.9)]
BLOCKS = []                                     # (centre, footprint radius) for the clearance checks


def clear_of_path(c, rho):
    x, z = c[0], c[2]
    in_front = z + rho > 2.4 and abs(x) - rho < 1.0
    on_steps = z - rho < 4.5 and z + rho > 2.8 and abs(x) - rho < 1.95
    return not (in_front or on_steps) and np.hypot(x, z) - rho > 3.3


_rng = np.random.default_rng(11)
for k, (t_, r_, lx, ly, lz) in enumerate(BIG_BLOCKS):
    yaw = t_ + _rng.uniform(-35, 35); tilt = _rng.uniform(-9, 9)
    Rm = rot_y(yaw) @ rot_x(tilt)
    c = pt3(r_, t_, 0.0); rho = 0.55 * max(lx, lz) * 1.05
    if not clear_of_path(c, rho):
        continue
    c[1] = float(ground_h(c[0:1], c[2:3])[0]) + 0.30 * ly
    stone_block(f"block{k}", c, Rm, (lx, ly, lz), 100 + k, _rub_boxes[k % 5], budget=260)
    BLOCKS.append((c, rho))
n_small = 0
while n_small < 22:
    t_ = _rng.uniform(-180, 180); r_ = _rng.uniform(3.8, 7.2); s_ = _rng.uniform(0.25, 0.6)
    dims = (s_ * _rng.uniform(0.9, 1.6), s_ * _rng.uniform(0.5, 0.9), s_ * _rng.uniform(0.8, 1.3))
    c = pt3(r_, t_, 0.0); rho = 0.55 * max(dims[0], dims[2])
    if not clear_of_path(c, rho) or any(np.hypot(*(c - b)[[0, 2]]) < rho + 0.8 * br for b, br in BLOCKS):
        continue
    c[1] = float(ground_h(c[0:1], c[2:3])[0]) + 0.25 * dims[1]
    stone_block(f"chunk{n_small}", c, rot_y(_rng.uniform(0, 360)) @ rot_x(_rng.uniform(-15, 15)), dims, 300 + n_small,
                _rub_boxes[n_small % 5], budget=60)
    BLOCKS.append((c, rho)); n_small += 1

# ---- the leaning slab: a long fallen stone at the foot of the breach's far side, its top against the wall
_sb = pt3(5.75, -118, float(ground_h(np.array([pt3(5.75, -118, 0)[0]]), np.array([pt3(5.75, -118, 0)[2]]))[0]) + 0.1)
_st = pt3(float(R_out(3.2)) + 0.30, -118, 3.2)
_ax = L.normalize((_st - _sb)[None])[0]; _tan = np.array([np.cos(-118 * D2R), 0, -np.sin(-118 * D2R)])
_th = np.cross(_ax, _tan)
SLAB_RM = np.c_[_tan, _th, _ax]                    # the slab's x = across, y = thickness, z = along
stone_block("slab", (_sb + _st) / 2, SLAB_RM, (1.25, 0.42, np.linalg.norm(_st - _sb) + 0.35), 77, _rub_boxes[5], budget=300)
print(f"blocks {time.time() - t0:.0f} s")


# ---- the trees: twisted trunks painted from his bark, crowns of blossom clumps painted from his blossom
def limb(name, path, r0, r1, seed, strands=0.0, node="props", mat=PR, weight=0.5):
    """A trunk or branch along a smooth curve through `path`, tapering r0 -> r1, twisted strands for trunks."""
    from scipy.interpolate import CubicSpline
    P = np.asarray(path, float)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Ln = s[-1]
    cs = CubicSpline(s, P, bc_type="natural")
    step = 0.025 * SK
    n = max(4, int(Ln / step) + 1); ss = np.linspace(0, Ln, n)
    n_ar = int(np.clip(2 * np.pi * r0 / (0.6 * step), 8, 48))
    ph = np.random.default_rng(seed).random(3) * 6.283

    def rad(t, q, fine=True):
        r = r0 + (r1 - r0) * t
        if fine:
            r = r * (1 + strands * np.sin(3 * q + t * Ln * 4.0 + ph[0]) + 0.06 * np.sin(7 * q - t * Ln * 9 + ph[1]))
        else:
            r = r * (1 + 0.5 * strands)
        return r
    V, F = L.tube(cs(ss), rad, n_around=n_ar)
    i = np.r_[np.repeat(np.arange(n), n_ar), 0, n - 1]; j = np.r_[np.tile(np.arange(n_ar), n), 0, 0]
    ang = 2 * np.pi * j / n_ar
    st = np.c_[ss[i], np.cos(ang), np.sin(ang)]
    nq = 2 * max(1, int(round(2 * np.pi * r0 * M_PPM / (2 * BARK_SW[2] * 0.85) / 2)))     # swatch widths round it (even)

    def cr(st_):
        a = np.mod(np.arctan2(st_[:, 2], st_[:, 1]) / (2 * np.pi), 1.0)
        return B.swatch_paint(BARK, BARK_SW[0], BARK_SW[1], BARK_SW[2], st_[:, 0], a, Ln,
                              nq * 2 * BARK_SW[2] * 0.85 / M_PPM, M_PPM, offset=ph[2])
    c_, r_ = cr(st)
    Nv = L.vertex_normals(V, F)
    V = V + Nv * BARK.bump(c_, r_, M_PPM, [(0.008, 0.05, 0.012)])[:, None]

    def game():
        k = max(2, int(Ln / 0.45) + 1)
        return L.tube(cs(np.linspace(0, Ln, k)), lambda t, q: rad(t, q, False), n_around=8 if r0 > 0.07 else 5)
    return uv_part(name, V, F, st, lambda st_: BARK.colour(*cr(st_)), node, mat, weight, game=game)


def sphere_mesh(n):
    lat = np.linspace(0, np.pi, n + 1)[1:-1]; lon = np.linspace(0, 2 * np.pi, 2 * n, endpoint=False)
    La, Lo = np.meshgrid(lat, lon, indexing="ij")
    V = np.c_[(np.sin(La) * np.sin(Lo)).ravel(), np.cos(La).ravel(), (np.sin(La) * np.cos(Lo)).ravel()]
    V = np.r_[V, [[0, 1, 0], [0, -1, 0]]]
    ids = np.arange(len(lat) * len(lon)).reshape(len(lat), len(lon))
    a = ids[:-1]; b = np.roll(a, -1, 1); c = ids[1:]; d = np.roll(c, -1, 1)
    F = np.r_[np.c_[a.ravel(), c.ravel(), b.ravel()], np.c_[b.ravel(), c.ravel(), d.ravel()],
              np.c_[np.full(len(lon), len(V) - 2), ids[0], np.roll(ids[0], -1)],
              np.c_[np.full(len(lon), len(V) - 1), np.roll(ids[-1], -1), ids[-1]]]
    return V, B.orient(V, F, V[F].mean(1))


BLOS_BOX = (655.0, 745.0, 250.0, 150.0)        # the right-hand crown in the main painting


BLOOM_GLOW = lambda P: np.full(len(P), 0.18)     # his blossom is luminous: it never goes dark in the shade


def blossom_clump(name, centre, radii, yaw, seed, budget=44):
    """One small spray of blossom: a lumpy ball of flowers, its flowers raised from the blossom copy's light and
    dark (his crowns are airy: many small sprays with sky between them)."""
    n = int(np.clip(max(radii) * 2 * np.pi / (0.022 * SK) / 2, 6, 32))
    U, F = sphere_mesh(n)
    rr = 1 + 0.28 * noise3(U * 1.0, seed, f=1.1) + 0.10 * noise3(U * 3.0, seed + 1, f=1.0)
    q = U * rr[:, None] * np.asarray(radii, float)
    Rm = rot_y(yaw); V = q @ Rm.T + np.asarray(centre, float)
    Nv = L.vertex_normals(V, F)
    off = np.random.default_rng(seed).uniform(0, 4, 3)
    _, hgt = triplanar(BLOS, BLOS_BOX, M_PPM, V, Nv, off, relief=[(0.008, 0.04, 0.025)])
    V = V + Nv * hgt[:, None]
    p = add(name, V, F, np.zeros((len(V), 3)), "props", PR, 0.45, budget=budget, emis=BLOOM_GLOW)
    p.paint3d = lambda P, N, off=off: triplanar(BLOS, BLOS_BOX, M_PPM, P, N, off)[0]
    p.C = p.paint3d(V, L.vertex_normals(V, F))
    return p


def wiggle(path, amp, seed):
    """A trunk line made to wander and twist (his trunks bend this way and that, never straight)."""
    P = np.asarray(path, float); rng = np.random.default_rng(seed)
    out = [P[0]]
    for a, b in zip(P[:-1], P[1:]):
        d = b - a; side = L.normalize(np.cross(d, [0, 1.0, 0])[None])[0] if np.linalg.norm(np.cross(d, [0, 1.0, 0])) > 1e-6 else np.array([1.0, 0, 0])
        out.append(a + d * 0.5 + side * rng.uniform(-amp, amp) + np.array([0, 0, 0]))
        out.append(b)
    return np.array(out)


def tree(tag, trunk, clusters, r0, r1, seed, blobs=12):
    """A twisted trunk up the given points, a curving branch from its upper part to each cluster, and in each
    cluster a spray of thin twigs, each ending in small sprays of blossom (a round, airy crown)."""
    rng = np.random.default_rng(seed)
    T = wiggle(np.array([pt3(r, t, y) for t, r, y in trunk]), 0.10, seed)
    limb(f"{tag}_trunk", T, r0, r1, seed, strands=0.30)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]
    for k, (t, r, y) in enumerate(clusters):
        end = pt3(r, t, y)
        a = rng.uniform(0.70, 0.98) * s[-1]
        start = np.array([np.interp(a, s, T[:, i]) for i in range(3)])
        mid = (start + end) / 2 + np.array([rng.normal(0, 0.22), 0.30, rng.normal(0, 0.22)])
        limb(f"{tag}_branch{k}", [start, mid, end - (end - mid) * 0.15], r1 * 0.85, 0.026, seed * 10 + k, strands=0.12)
        for b in range(blobs):                       # small sprays in a loose round crown, with sky between them
            a_ = rng.uniform(0, 2 * np.pi); d_ = 0.70 * rng.uniform(0, 1) ** 0.6
            o = np.array([d_ * np.cos(a_), rng.uniform(-0.30, 0.38) * (1 - 0.4 * d_), d_ * np.sin(a_)]) if b else np.zeros(3)
            rs = rng.uniform(0.10, 0.17)
            rad = np.array([rs * rng.uniform(1.0, 1.3), rs * rng.uniform(0.8, 1.0), rs * rng.uniform(1.0, 1.3)])
            c = end + o + [0, 0.10, 0]
            rc = np.hypot(c[0], c[2]); tc = np.degrees(np.arctan2(c[0], c[2]))
            need = float(R_out(c[1])) + 0.07 + max(rad[0], rad[2]) - 0.08     # pressed against the wall at most,
            if rc < need and wall_here(tc, c[1] - rad[1]):                      # never through it into the shaft
                c[[0, 2]] *= need / rc
            if b and b % 3 == 0:                     # a thin twig out to every third spray
                tw0 = end + (c - end) * 0.15
                limb(f"{tag}_twig{k}_{b}", [tw0, (tw0 + c) / 2 + [0, 0.05, 0], c], 0.022, 0.010, seed * 1000 + k * 30 + b,
                     strands=0.0)
            blossom_clump(f"{tag}_bloom{k}_{b}", c, rad, rng.uniform(0, 360), seed * 100 + k * 10 + b)


# FRONT-RIGHT tree (FRONT view: the trunk climbs from column 560 at the foot to 590 at row 610 = 2.3 to 2.8 m right of
# the middle; RIGHT view: from column 1000 to 1055 = 2.3 to 1.3 m toward the front; so it climbs the wall from 46 to
# about 62 degrees, up to 5.3 m. Crown: FRONT columns 545-670, rows 505-620 = 2.0 to 4.3 m right, 5.5 to 7.5 m up;
# RIGHT columns 965-1145 = 2.9 m toward the front to 0.3 m behind the middle: it wraps the tower's right side)
G_FR = float(ground_h(np.array([pt3(3.78, 46, 0)[0]]), np.array([pt3(3.78, 46, 0)[2]]))[0])
tree("tree_front_right",
     [(46, 3.78, G_FR - 0.15), (49, 3.56, 1.0), (52, 3.44, 2.2), (56, 3.36, 3.4), (60, 3.32, 4.4), (62, 3.46, 5.3), (60, 3.7, 5.9)],
     [(52, 3.8, 7.2), (62, 4.1, 7.4), (74, 3.9, 7.0), (48, 4.4, 6.4), (66, 4.6, 6.1), (84, 3.7, 6.5), (40, 3.9, 6.0)],
     0.18, 0.07, 21, blobs=16)
# REAR tree (REAR view: the trunk climbs from column 965 at the foot to 1030 at row 600 = 2.1 to 1.0 m toward +X, so from
# about 141 to 163 degrees, up to 5.2 m; crown columns 950-1100, rows 525-610 = 2.4 m toward +X to 0.3 m past the middle,
# 5.6 to 7.2 m up; it stops short of the slit window beside it)
G_RR = float(ground_h(np.array([pt3(3.8, 141, 0)[0]]), np.array([pt3(3.8, 141, 0)[2]]))[0])
tree("tree_rear",
     [(141, 3.8, G_RR - 0.15), (144, 3.56, 1.2), (149, 3.44, 2.5), (154, 3.36, 3.6), (159, 3.33, 4.5), (163, 3.5, 5.2), (162, 3.75, 5.8)],
     [(160, 3.9, 7.0), (172, 3.8, 6.9), (147, 3.85, 6.6), (166, 4.5, 6.2), (140, 4.1, 6.0), (153, 4.6, 7.1)],
     0.17, 0.065, 22, blobs=16)
# TOP tree (FRONT view: trunk 1.6 to 2.8 m left of the middle, rows 140-215 = 12.7 to 14 m; crown 0.2 to 4.4 m left,
# 14 to 16.2 m up; main painting: its foot about 50 degrees round from the view's middle; REAR view: on its right-hand
# edge): it grows out of the wall top above the breach, at -60 degrees, and leans out over the breach
Y_TT = float(wall_top_at(-60.0))
tree("tree_top",
     [(-60, 2.62, Y_TT - 0.35), (-61, 2.75, Y_TT + 0.3), (-55, 2.95, Y_TT + 0.8), (-62, 3.25, Y_TT + 1.3),
      (-70, 3.45, Y_TT + 1.7), (-73, 3.7, Y_TT + 2.0)],
     [(-62, 4.2, 15.6), (-48, 3.6, 15.9), (-76, 4.0, 15.4), (-67, 4.9, 15.0), (-52, 4.3, 14.9), (-84, 4.4, 14.8),
      (-62, 3.4, 16.1), (-40, 3.3, 15.2)],
     0.13, 0.06, 23, blobs=16)
print(f"trees {time.time() - t0:.0f} s (top tree grows from the wall top at {Y_TT:.2f} m)")


# ---- the two fallen beams across the top of the shaft (empty-interior picture: two heavy beams leaning across
# where the wall ends). The outside decides the height, so they lie across the shaft 11.5 to 12.9 m up, each end
# resting in the inside of the wall, below the broken top there. Node "roof": the only roof-like thing left.
def beam_end(t_deg, y):
    return pt3(float(R_in(y)) + 0.22, t_deg, y)


BEAMS = [("beam_a", (150.0, 12.9), (-10.0, 12.45)), ("beam_b", (112.0, 11.5), (205.0, 12.2))]
for k, (nm_, (ta, ya), (tb, yb)) in enumerate(BEAMS):
    assert wall_top_at(ta) > ya + 0.4 and wall_top_at(tb) > yb + 0.4, nm_
    a, b = beam_end(ta, ya), beam_end(tb, yb)
    mid = (a + b) / 2 - [0, 0.06, 0]
    pic, p0, p1, hw, ppm = WOOD_SW
    V, F, along, around, game, length = B.beam([a, mid, b], 0.32, 0.30, up=(0, 1, 0), step=0.02 * SK, rough=0.10, seed=40 + k)
    perim = 2 * max(1, round(2 * (0.32 + 0.30) * ppm / (2 * hw * 0.85) / 2)) * 2 * hw * 0.85 / ppm   # no seam round it
    c_, r_ = B.swatch_paint(pic, p0, p1, hw, along, around, length, perim, ppm, offset=1.3 * k)
    V = V + L.vertex_normals(V, F) * pic.bump(c_, r_, ppm, [(0.004, 0.03, 0.008), (0.002, 0.01, 0.002)])[:, None]
    st = np.c_[along, np.cos(2 * np.pi * around), np.sin(2 * np.pi * around)]
    def _wp(st_, k=k, length=length, perim=perim):
        a_ = np.mod(np.arctan2(st_[:, 2], st_[:, 1]) / (2 * np.pi), 1.0)
        return pic.colour(*B.swatch_paint(pic, p0, p1, hw, st_[:, 0], a_, length, perim, ppm, offset=1.3 * k))
    uv_part(nm_, V, F, st, _wp, "roof", IH, 0.6, game=game)
_sa = [beam_end(150.0, 12.9), beam_end(-10.0, 12.45)]; _sb_ = [beam_end(112.0, 11.5), beam_end(205.0, 12.2)]
_u = np.linspace(0, 1, 200)
_gap = np.min(np.linalg.norm((_sa[0] + (_sa[1] - _sa[0]) * _u[:, None])[:, None] - (_sb_[0] + (_sb_[1] - _sb_[0]) * _u[:, None])[None], axis=2))
print(f"beams: {_gap:.2f} m between their middle lines where they cross (they must not touch: > 0.35)")
if os.environ.get("MATCHECK") == "1":
    save_material_checks()

# ==== PROPS GO ABOVE THIS LINE ====


# ------------------------------------------------------------------ bake and save
tot = sum(p.ntri for p in PARTS)
print(f"SCULPT {tot:,} triangles in {len(PARTS)} parts ({time.time() - t0:.0f} s)")
os.makedirs(os.path.join(WORK, "u1"), exist_ok=True)
json.dump({p.name: [p.V.min(0).round(2).tolist(), p.V.max(0).round(2).tolist(), p.node, MATS[p.mat], int(p.ntri)] for p in PARTS},
          open(os.path.join(WORK, "u1", "parts.json"), "w"), indent=0)
for p in PARTS:
    p.N = L.vertex_normals(p.V, p.F)
SIZES = {OL: TEX_BIG, OH: TEX_BIG, IL: TEX_BIG, IH: TEX_SMALL, PR: TEX_BIG, GR: TEX_SMALL}
mats = []; dens = {}
for mi, mname in enumerate(MATS):
    ps = [p for p in PARTS if p.mat == mi]
    if not ps:
        continue
    tb = time.time()
    g = B.bake_building2(ps, SIZES[mi], log=lambda *a: None)
    dens.update(B.texel_density(g, g["GL"], None, ps))
    print(f"  baked '{mname}' {SIZES[mi]} px: {len(ps)} parts, {sum(p.ntri for p in ps):,} sculpt triangles, "
          f"{len(g['F']):,} game, texture used {g['coverage'] * 100:.0f}% ({time.time() - tb:.0f} s)")
    if g["normal"].shape[0] > 2048:
        g["normal"] = np.asarray(Image.fromarray(g["normal"]).resize((2048, 2048), Image.LANCZOS))
    mats.append(dict(name=mname, g=g, parts=ps, rough=0.9))
NODES = {nm: {p.name for p in PARTS if p.node == nm} for nm in ("house", "roof", "door", "door_2", "props", "ground")}
os.makedirs(kit.OUTROOT, exist_ok=True)
glb = os.path.join(kit.OUTROOT, NAME + ".glb")
extras = dict(proposal=True, origin="middle of the round floor plan at the ground at the foot of the steps; +Y up; "
                                    "the door faces +Z; the breach is toward -X/+Z")
size_b, node_tris = B.write_glb_building(glb, TITLE, mats, NODES, pivots={"door": HINGE, "door_2": HINGE_2}, extras=extras)
allV = np.concatenate([m["g"]["V"] for m in mats])
bb0, bb1 = allV.min(0), allV.max(0)
D_OUT = 2 * float(R_out(1.85))
fr = float(R_in(FLOOR)) / np.sqrt(2)
last_ph = S_["t0"] - (NS - 1) * S_["dt"] - S_["dt"] * 0.5
info = dict(
    id=NAME, name=TITLE, file=NAME + ".glb", sculpt_triangles=int(tot),
    triangles=int(sum(len(m["g"]["F"]) for m in mats)), node_triangles=node_tris, kb=round(size_b / 1024),
    size_m=[round(float(x), 3) for x in bb1 - bb0], bounds_m=[[round(float(x), 3) for x in bb0], [round(float(x), 3) for x in bb1]],
    size_label=f"{D_OUT:.1f} m across · {TOP:.0f} m tall",
    walls_m=dict(shape="round", length=round(D_OUT, 2), depth=round(D_OUT, 2), outside_diameter=round(D_OUT, 2),
                 outside_diameter_at_foot=round(2 * float(R_out(0.0)), 2), outside_diameter_at_top=round(2 * float(R_out(TOP)), 2),
                 inside_diameter=round(2 * float(R_in(FLOOR)), 2), thickness=round(float(R_out(1.85) - R_in(1.85)), 2),
                 thickness_at_top=round(float(R_out(13.5) - R_in(13.5)), 2), height=round(TOP, 2),
                 floor=FLOOR, bands_m=[[round(a, 2), round(b, 2)] for a, b in BANDS],
                 breach=dict(from_degrees=BREACH_FAR, to_degrees=BREACH_NEAR,
                             sill_m=[round(min(y for t, y in BREACH_BOTTOM), 2), round(max(y for t, y in BREACH_BOTTOM), 2)],
                             top_m=[round(min(y for t, y in BREACH_TOP), 2), round(max(y for t, y in BREACH_TOP), 2)],
                             note="a ragged hole in the wall (the wall stands on above it to the crown); angles from the "
                                  "door (+Z) toward +X, so the breach is on the -X side, front-left; each edge steps "
                                  "up to 8 degrees in or out, block by block"),
                 niche=dict(degrees=round(_nc, 1), bottom=NICHE["y0"], crown=NICHE["crown"], depth=NICHE["depth"]),
                 slit_windows=[dict(degrees=t, bottom=a, top=b) for t, a, b in SLITS]),
    door=dict(hinge_point_m=[round(float(x), 3) for x in HINGE], swing_axis=[0, 1, 0], open_degrees=-90,
              opens="inward: turn the door node by 0 to -90 degrees about its own +Y axis (it is the leaf hinged on the +X side)",
              opening_m=dict(x=[-DOOR["x"], DOOR["x"]], bottom=FLOOR, top=round(DOOR["crown"], 3),
                             arch_springs_at=round(DOOR["spring"], 3)),
              leaf_m=dict(width=0.554, thickness=round(ZD_OUT - ZD_IN, 3), height_at_hinge=round(float(arch_y(0.56)) - 0.03 - FLOOR, 2),
                          height_in_middle=round(float(arch_y(0.0)) - 0.03 - FLOOR, 2)),
              second_leaf=dict(node="door_2", hinge_point_m=[round(float(x), 3) for x in HINGE_2], swing_axis=[0, 1, 0],
                               open_degrees=90, opens="inward: 0 to +90 degrees about its own +Y axis (the leaf hinged on the -X side)")),
    inside=dict(floor_rect_m=dict(x=[round(-fr, 3), round(fr, 3)], z=[round(-fr, 3), round(fr, 3)], y=FLOOR),
                floor_circle_m=dict(x=0.0, z=0.0, r=round(float(R_in(FLOOR)), 3), y=FLOOR),
                clear_height_m=round(TOP - FLOOR, 2),
                clear_height_note="open to the sky: the shaft is hollow up to the broken top; two fallen beams lie across "
                                  "it about 11.5 to 13 m up"),
    stair=dict(start_m=[round(float(x), 3) for x in polar(np.array([2.0]), np.array([S_["t0"] - S_["dt"] / 2]), np.array([FLOOR]))[0]],
               start_degrees=S_["t0"], climbs="round the wall with the angle falling (from the left wall to the back, the "
                                               "right, and over the door)", treads=NS,
               tread_width_m=round(float(R_in(FLOOR + NS * S_["rise"])) - S_["r0"], 2),
               tread_width_note=f"from the open edge ({S_['r0']} m from the middle) to the wall: "
                                f"{float(R_in(FLOOR)) - S_['r0']:.2f} m at the foot, "
                                f"{float(R_in(FLOOR + NS * S_['rise'])) - S_['r0']:.2f} m at the broken end (the wall "
                                "leans in as it rises)",
               riser_m=S_["rise"], going_on_walking_line_m=round(S_["dt"] * D2R * 2.0, 3), walking_line_radius_m=2.0,
               top_tread_m=[round(float(x), 3) for x in polar(np.array([2.15]), np.array([last_ph]), np.array([FLOOR + NS * S_["rise"]]))[0]],
               top_tread_height_m=round(FLOOR + NS * S_["rise"], 3), top_degrees=round(last_ph, 1),
               note="the top tread is broken off on a slant (whole at the wall, a third of it at the open edge); "
                    "beyond it is a drop"),
    glow_points_m=dict(niche_flame=[round(float(_nb[0]), 3), round(NICHE["y0"] + 0.65, 3), round(float(_nb[2]), 3)],
                       slit_windows=[[round(float(np.sin(t * D2R) * R_out((a + b) / 2)), 2), round((a + b) / 2, 2),
                                      round(float(np.cos(t * D2R) * R_out((a + b) / 2)), 2)] for t, a, b in SLITS]),
    textures={m["name"]: f"{m['g']['color'].shape[0]} px colour JPEG q85, {m['g']['normal'].shape[0]} px normal map JPEG q80"
              + (", glow map" if m["g"].get("emissive") is not None else "") for m in mats},
    texels_per_metre={k: round(v) for k, v in sorted(dens.items())},
    seconds=round(time.time() - t0))
os.makedirs(kit.STATS, exist_ok=True)
json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
for m in mats:
    Image.fromarray(m["g"]["color"]).save(os.path.join(WORK, "u1", f"tex_{m['name']}.jpg"), quality=88)
    if m["g"].get("emissive") is not None:
        Image.fromarray(m["g"]["emissive"]).save(os.path.join(WORK, "u1", f"tex_{m['name']}_glow.jpg"), quality=88)
print(json.dumps({k: v for k, v in info.items() if k not in ("walls_m", "glow_points_m", "texels_per_metre")}, indent=1))
print("texels per metre:", {k: round(v) for k, v in sorted(dens.items())
                             if not k.startswith(("slit", "tree_", "chunk", "block"))})
