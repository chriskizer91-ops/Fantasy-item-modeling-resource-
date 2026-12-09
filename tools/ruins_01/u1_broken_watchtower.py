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
  at the foot of the steps (three steps of 0.2 m). The stair: treads 1.0 m wide, 0.185 m risers, 0.25 m going on
  the walking line.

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
SK = 2.6 if QUICK else 1.0              # sculpt spacing multiplier (1.0: about 2 million triangles)
TEX_BIG = int(os.environ.get("TEX", "1024" if QUICK else "4096"))
TEX_SMALL = TEX_BIG // 2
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
STAIR = dict(t0=-50.0, dt=7.2, rise=0.185, n=46, r0=1.5, r1=2.5, soffit=0.42)
def stair_h(t):
    """Top of the tread at angle t (degrees, unwrapped downward from -50)."""
    i = np.floor((STAIR["t0"] - np.asarray(t, float)) / STAIR["dt"])
    return FLOOR + (i + 1) * STAIR["rise"]

# the slit windows: (angle in degrees, bottom, top in metres), read off the four views
SLITS = [(27, 8.9, 10.6), (15, 5.65, 7.35), (15, 3.6, 5.6),                       # front
         (165, 12.1, 13.5), (178, 8.8, 10.4), (-171, 5.6, 7.4), (-178, 3.3, 5.0),  # rear
         (99, 11.95, 13.4), (99, 9.0, 10.45), (105, 5.8, 7.4), (84, 3.3, 4.8),     # right
         (-48, 3.15, 3.85)]                                                         # left (below the breach)
SLIT_W, SLIT_WIN = 0.21, 0.50                 # width at the outside face, and at the inside face (splayed)
NICHE = dict(t0=18.5, t1=44.0, y0=11.80, spring=12.85, crown=13.38, depth=0.30)
RECESS = dict(t0=96.0, t1=136.0, y0=FLOOR + 0.02, spring=FLOOR + 3.0, crown=FLOOR + 3.8, depth=0.40)

# ------------------------------------------------------------------ the broken top and the breach
# Crown heights round the top (degrees -> metres), read off the four views and the main painting; the
# breach (where the wall has fallen away) is between -112 and -30 degrees, from about 4.3 m up.
CROWN = [(-30, -19, 13.6), (-19, -4, 13.8), (-4, 15, 14.6), (15, 35, 15.3), (35, 56, 14.3), (56, 75, 16.0),
         (75, 90, 14.8), (90, 107, 14.4), (107, 120, 14.0), (120, 135, 15.5), (135, 138, 14.0), (138, 167, 15.2),
         (167, 186, 14.6), (186, 200, 14.3), (200, 213, 13.8), (213, 226, 13.3), (226, 238, 12.8),
         (238, 248, 12.3), (248, 255, 11.8)]
BREACH_BOTTOM = [(-30, 5.0), (-40, 4.6), (-50, 4.3), (-60, 4.35), (-68, 4.9), (-80, 4.9), (-92, 4.5),
                 (-102, 4.7), (-112, 5.2)]
SEAM = -70.0                       # where the round wall is cut open for its face coordinates (in the breach)
COURSE = 0.42                      # the stone courses, for the broken edges


def outline(bottom):
    """The wall's outline in face coordinates (u = angle x R0, v = height), counter-clockwise, cut open at
    -70 degrees in the middle of the breach. The broken edges step block by block (0.42 m courses, about
    0.5 m blocks), with a little randomness, as his views draw them. Edges are kept under 0.3 so the inside
    and outside faces of the wall share their edge points (their tops and broken edges are joined by caps)."""
    r = np.random.default_rng(5)
    bt = np.array(BREACH_BOTTOM, float)
    def yb(t):
        return np.interp(t, bt[::-1, 0], bt[::-1, 1])
    pts = [(SEAM, bottom), (SEAM + 360, bottom)]
    # breach bottom, from -70 (seen as 290) back to -112 (248), stepping a course up or down per block
    t = SEAM + 360
    while t > 248.5:
        y = yb(t - 360) + r.choice([-0.21, 0.0, 0.21])
        pts += [(t, y), (max(t - 7.0, 248.0), y)]
        t -= 7.0
    # the far edge of the breach: up from its foot (-112) to the top (-105), a block in or out per course
    y = pts[-1][1]
    while y < 11.8 - 1e-6:
        y2 = min(y + COURSE, 11.8); tt = 248.0 + 7.0 * (y2 - pts[-1][1]) / (11.8 - 5.2) + r.uniform(-2.5, 2.5)
        tt = min(max(tt, 247.0), 255.0)
        pts += [(tt, y), (tt, y2)]; y = y2
    # the crown, from -105 (255) down to -30, each block a course higher or lower than its neighbour
    for a, b, h in CROWN[::-1]:
        if b > pts[-1][0]:
            b = pts[-1][0]
        k = max(1, int(round((b - a) * D2R * 2.8 / 0.5)))
        edges = np.linspace(b, a, k + 1)
        for e0, e1 in zip(edges[:-1], edges[1:]):
            hh = h + r.choice([-COURSE, 0, 0, 0.5 * COURSE]) if (e0 - e1) > 3 else h
            pts += [(e0, hh), (e1, hh)]
    # the near edge of the breach: down from the crown at -30 to its foot, a little ragged
    y = pts[-1][1]; yend = yb(-30.0)
    while y > yend + 1e-6:
        y2 = max(y - COURSE, yend); tt = -30.0 + r.uniform(-2.5, 1.5)
        pts += [(tt, y), (tt, y2)]; y = y2
    # breach bottom from -30 to -70
    t = pts[-1][0]
    while t > SEAM + 0.5:
        y = yb(t) + r.choice([-0.21, 0.0, 0.21])
        pts += [(t, y), (max(t - 7.0, SEAM), y)]
        t -= 7.0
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
    "front": [[(490, 495), (680, 495), (680, 625), (615, 625), (615, 905), (535, 905), (535, 625), (490, 625)],
              [(180, 15), (420, 15), (420, 140), (340, 140), (330, 215), (280, 215), (270, 140), (180, 140)]],
    "rear": [[(880, 505), (1080, 505), (1080, 635), (1015, 635), (1015, 905), (925, 905), (925, 635), (880, 635)],
             [(1110, 15), (1330, 15), (1330, 160), (1240, 160), (1230, 215), (1170, 215), (1160, 160), (1110, 160)]],
    "right": [[(905, 505), (1085, 505), (1085, 635), (1015, 635), (1015, 905), (935, 905), (935, 635), (905, 635)],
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
STONE_IN = [(0.015, 0.10, 0.022), (0.005, 0.02, 0.004)]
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
    bot = np.c_[[-w / 2, 0.0], [y0, y0]].T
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
print(f"walls {time.time() - t0:.0f} s")
