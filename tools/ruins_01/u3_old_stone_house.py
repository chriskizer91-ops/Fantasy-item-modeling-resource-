"""U3 The Old Stone House: sculpt, paint, bake. The first building made with the item method.

HOW HIS PICTURES WERE READ (all in collections/altar-pieces-and-places/art/)

  exterior-four-views.png   FRONT (top left) and REAR (top right) are the main guide for the two long
                            walls, the roof and the thatch; they are nearly straight-on elevations.
  side-views-left-and-right.png   the two gable ends (the same pixels as the bottom half of the four-views
                            sheet). The four views are not drawn to one scale: each one gets its own
                            "ruler" from metres to pixels, set by the wall's ends, the ground and the eaves.
  interior-four-walls.png   each inside wall straight-on, in blue moonlight: paints the inside faces.
  empty-interior.png        the empty room: paints the flagstone floor (un-perspectived with a four-corner
                            warp; its room is drawn much deeper than the outside views allow, so it was not
                            used for any size).
  u3-out-the-old-stone-house.png   the main painting. It is drawn from the FRONT-RIGHT (the chimney end),
                            not the front-left: the rafters lean toward the viewer's left, and the chimney
                            and the barrel's gable show. Its walls are drawn almost as an elevation while
                            the roof and ground are seen from about 25 degrees above. It paints the ground
                            patch in front of the house and the flagstones, and is the "same angle" check.

  Size (PROPOSAL): set by the door. The door opening (the planks) is 1.9 m tall, the top of its timber
  frame 2.1 m above the threshold. That makes the walls 5.8 m long, 3.25 m deep and 0.45 m thick,
  the eaves (top of the stone) 2.43 m, the ridge 3.88 m at the ends sagging to 3.76 m in the middle,
  and the chimney top 4.3 m (the views disagree here: 3.9 m in the side views, 4.5 to 4.7 m in the front
  and rear; 4.3 m is between). The floor inside is 0.30 m above the outside ground (the front view
  draws a two-stone step up to the door).

  Walls     four flat rubble walls with real thickness. The stones and mortar joints are raised from each
            picture's own light and dark (stones up to 2.2 cm proud, joints sunk). Corners: where two
            views meet, the colours are evened out over half a metre so the corner is not a hard line.
  Front     the door right of centre (planks 0.44 to 1.41 m from the middle, read off the front view),
            a big rough timber post on its right, a thin one on its left, an arched timber lintel. The
            window left of centre (-1.48 to -0.82 m), 1.28 to 2.16 m high, with a stone sill, a timber
            lintel, and its warm broken pane (the only thing that glows). The broken red shutter hangs
            open on its left, swung 15 degrees off the wall.
  Rear      one small window (-1.53 to -1.01 m, toward the left gable as seen from behind) closed by a
            red shutter, with a sill and lintel.
  Left      plain stone to the eaves; above it the gable is open timber framing: a tie beam, two posts,
            two rails and the end pair of rafters crossing at the peak and sticking up.
  Right     the chimney: a shallow breast (10 cm proud) tapering from 1.38 m wide at the ground to the
            0.85 x 0.8 m stack, which rises through the roof to a wider capstone course. His front, rear
            and main pictures draw the stack tapering: its outer face leans in by 18 cm between 3.2 and
            3.7 m (most of that is hidden in the thatch). The cap's top is stone laid flat from the stack's
            own face in the right view, not its thin front edge stretched across.
  Roof      mostly gone: a ridge beam, eight pairs of rafters (plus a short pair each side of the
            chimney), broken battens, a wall plate on each long wall. Thatch remnants are thick shaggy
            slabs cut to the thatch the FRONT and REAR views show: a full-height strip at the left end,
            a ragged fringe along both eaves, a patch against the chimney; the side views add a band
            along both rakes at both ends. At the eaves and the gable ends the slab thins in a long wedge
            and bends down (the eave fringe a radian per metre, the gable fringe four), and its edge is cut
            back into tufts, so the straw hangs and tapers to wisps instead of ending in a roll. It is
            painted only with straw: copies of his views in which every pixel that is not clearly straw
            (pale tips, lavender-lit straw, timber, moss, stone, background) is replaced by the straw
            next to it. Where the straw faces the end (the hanging fringe over a gable), the end view's
            rake is used, laid from the bend to the tips.
  Roses     the climbing rose mass round the door is a cushion cut to the roses the front view shows:
            flat against the wall, up to about 18 cm proud in the middle, feathering to nothing over its outer
            16 cm, so seen from the side it hugs the wall. Above the eaves it lies at the height of the
            thatch, half as thick. Nothing grows in the doorway. Painted from a copy of the front view
            that holds only blooms and leaves, so its sides and gaps are rose and leaf too.
  Props     the barrel (turned, with proud hoops and a brass tap) on two stone blocks at the front-right
            corner against the chimney gable, as the right view shows; the right view's barrel is wrapped
            all the way round it (the 50 degrees it sees are mirrored back and forth, so the hoops run on
            unbroken). The copper downpipe is a round tube with rounded elbows and collars, from the front
            eaves into the barrel, coloured from the pipe the right view draws. The low broken dry-stone
            garden wall in an L: one leg along the left gable (the left view), one running from there toward
            the path, 1 m in front of the house at its left end and 1.7 m at its broken end (where the main
            painting puts it). Its top is the face's top courses folded over; where the top steps, and at
            its ends, the stones just behind are folded round the corner; the short leg's game faces keep
            the stones' relief (it is seen nearly edge-on from both ends). Loose stones by its end: rounded,
            each painted all round from one stone his left view draws whole, sitting on the ground.
  Ground    the main painting un-perspectived onto a 1 cm plan of the ground. Where it sees the ground,
            its own pixels; behind the house, the garden wall and the barrel, overlapping patches of its
            clean grass (three stretches read off the plan, not the path or fallen stones), each mirrored
            at random and blended. Toward the rim of the patch (where his painting draws the patch's
            cut edge) the copied grass takes over, so the rolled-down edge shows no streaks. Six
            flagstones from the door, cut to the stones on the plan; a step.
  Texture   flat faces (walls, gables, door, window, chimney, fireplace, floor, ground, garden wall) are
            painted texel by texel from his pictures with the same lookups that painted the sculpt, and
            their normal maps come from the same relief heights; the thatch, the roses, the barrel and
            the flagstones get their colour by projecting their view straight on; timbers, reveals and
            the rest are baked from the sculpt's points.
  Inside    flagstone floor; each inside wall from the inside sheet. Where the inside sheet and the
            outside views disagree on where an opening is, the outside views decide the shape and the
            inside painting is stretched to fit: the back window is drawn on the OTHER side in both inside
            pictures, so the back wall's inside is painted from the inside sheet flipped left to right.
            The right wall has the big stone fireplace (arched opening, raised hearth, timber mantel, a
            hood tapering up into the chimney) and a small arched niche toward the front.
  Nodes     house, roof, door (its own origin on the hinge edge), props, ground.
  Origin    centre of the floor plan at ground level; up +Y; the door wall faces +Z; the chimney
            gable is toward +X.
"""
import os, sys, time, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L, bld as B
from cutout import save_cutout

NAME, TITLE = "u3-the-old-stone-house", "The Old Stone House"
QUICK = os.environ.get("QUICK") == "1"
SK = 2.6 if QUICK else 1.4              # sculpt spacing multiplier (1.4: about 2.5 million triangles; QUICK: a fast coarse check)
TEX = int(os.environ.get("TEX", "2048"))
WORK = "/home/claude/work/ruins01"

# ------------------------------------------------------------------ size (PROPOSAL)
LEN, DEP, T = 5.8, 3.25, 0.45
H = 2.43                       # top of the stone walls (eaves)
FLOOR = 0.30                   # inside floor, above the outside ground
X0, X1, Z0, Z1 = -LEN / 2, LEN / 2, -DEP / 2, DEP / 2
XI0, XI1, ZI0, ZI1 = X0 + T, X1 - T, Z0 + T, Z1 - T
RIDGE_END, RIDGE_MID = 3.88, 3.76
DOOR = dict(x0=0.36, x1=1.66, leaf0=0.44, leaf1=1.41, y0=FLOOR, spring=2.24, crown=2.30)
WIN = dict(x0=-1.48, x1=-0.82, y0=1.28, y1=2.16)
RWIN = dict(x0=-1.53, x1=-1.01, y0=1.25, y1=2.18)
STACK = dict(x0=2.15, x1=3.0, z=0.40, top=4.15, cap=4.30)
FP = dict(front=2.05, zs=0.65, zo=0.41, hearth=0.50, spring=1.45, crown=1.70, mantel0=1.85, mantel1=2.05, back=2.75)
NICHE = dict(z0=0.78, z1=1.08, spring=1.55, crown=1.70, depth=0.15)
BARREL = dict(x=3.33, z=1.21, y0=0.20, h=0.95, r_mid=0.39, r_end=0.33)


def ridge(X):
    """Top of the ridge beam: it sags toward the middle, as the rear view shows."""
    return RIDGE_MID + (RIDGE_END - RIDGE_MID) * (np.asarray(X, float) / X1) ** 2


WP_Y, WP_Z = H + 0.09, DEP / 2 - T / 2          # wall-plate centre (height, distance from the middle)
RAF_H = 0.14                                     # rafter depth


def rafter_y(X, z):
    """Centre line of the rafters: from the top of the wall plate to the top of the ridge."""
    y_wp = H + 0.18 + RAF_H / 2
    y_r = ridge(X) - 0.02
    return y_r - (y_r - y_wp) * np.abs(z) / WP_Z


def slope(X):
    return (ridge(X) - 0.02 - (H + 0.18 + RAF_H / 2)) / WP_Z


# ------------------------------------------------------------------ pictures and rulers
t0 = time.time()
FOUR = B.Picture("refs/u3-the-old-stone-house/exterior-four-views.png")
SIDE = B.Picture("refs/u3-the-old-stone-house/side-views-left-and-right.png")
INS = B.Picture("refs/u3-the-old-stone-house/interior-four-walls.png", mask=False)
EMPTY = B.Picture("refs/u3-the-old-stone-house/empty-interior.png", mask=False)
MAIN = B.Picture("u3-out-the-old-stone-house.png")
print(f"pictures loaded {time.time() - t0:.0f} s")

# FRONT view (four-views, top left): wall ends at columns 85 and 800, ground row 695, eaves row 385.
F_PPM_X, F_PPM_Y = 715 / LEN, 127.4
f_col = lambda X: 85 + (np.asarray(X) - X0) * F_PPM_X
f_row = lambda Y: 695 - np.asarray(Y) * F_PPM_Y
# REAR view (four-views, top right): seen from behind, so +X is on the left: columns 952 (+X end) to 1695.
R_PPM_X, R_PPM_Y = 743 / LEN, 295 / H
r_col = lambda X: 952 + (X1 - np.asarray(X)) * R_PPM_X
r_row = lambda Y: 695 - np.asarray(Y) * R_PPM_Y
# LEFT side (side views, left): rear corner column 132, front corner 678; ground 755, eaves 345.
LS_PPM = 546 / DEP
l_col = lambda Z: 132 + (np.asarray(Z) - Z0) * LS_PPM
l_row = lambda Y: 755 - np.asarray(Y) * (410 / H)
# RIGHT side (side views, right): front corner column 1090, rear 1642; ground 752, eaves 337.
RS_PPM = 552 / DEP
s_col = lambda Z: 1090 + (Z1 - np.asarray(Z)) * RS_PPM
s_row = lambda Y: 752 - np.asarray(Y) * (415 / H)
# The chimney stack is drawn a little off from where the walls put it; its own rulers line it up.
stack_f_col = B.pwl([STACK["x0"], STACK["x1"]], [680, 770])
stack_f_row = B.pwl([H, STACK["cap"]], [385, 125])
stack_r_col = B.pwl([STACK["x1"], STACK["x0"]], [1000, 1110])
stack_r_row = B.pwl([H, STACK["cap"]], [400, 125])
stack_s_col = B.pwl([STACK["z"], -STACK["z"]], [1315, 1445])
stack_s_row = B.pwl([H, STACK["cap"]], [337, 80])

# INSIDE sheet: each panel's middle wall. FRONT (seen from inside: +X on the left), door and window
# lined up with the outside ones (the sheet draws the window wider and the door a little further left).
in_f_col = B.pwl([XI1, DOOR["x1"], DOOR["x0"], WIN["x1"], WIN["x0"], XI0], [50, 152, 318, 478, 600, 725])
_in_f_row_door = B.pwl([FLOOR, DOOR["crown"], H], [420, 160, 110])
_in_f_row_win = B.pwl([FLOOR, WIN["y0"], WIN["y1"], H], [420, 300, 165, 110])
def in_f_row(X, Y):
    b = B.smoothstep(0.25, -0.35, X)          # 0 on the door side, 1 on the window side
    return (1 - b) * _in_f_row_door(Y) + b * _in_f_row_win(Y)
# BACK (flipped left to right so its window lands where the rear view puts it)
in_b_col = B.pwl([XI1, RWIN["x1"], RWIN["x0"], XI0], [50, 535, 605, 725])
in_b_row = B.pwl([FLOOR, RWIN["y0"], RWIN["y1"], H], [915, 785, 658, 615])
# LEFT (seen from inside, +Z is on the left)
in_l_col = B.pwl([ZI1, ZI0], [838, 1470])
in_l_row = B.pwl([FLOOR, H], [420, 145])
# RIGHT (seen from inside, +Z on the right): fireplace and niche lined up
in_r_col = B.pwl([ZI0, -FP["zs"], -FP["zo"], FP["zo"], FP["zs"], NICHE["z0"], NICHE["z1"], ZI1],
                 [840, 975, 1050, 1255, 1325, 1385, 1462, 1470])
in_r_row = B.pwl([FLOOR, FP["hearth"], FP["spring"], FP["crown"], FP["mantel0"], FP["mantel1"], H],
                 [905, 870, 720, 690, 668, 640, 615])

STONE = [(0.012, 0.09, 0.022), (0.004, 0.02, 0.004)]       # stone relief: (small, big, amount) in metres
STONE_IN = [(0.012, 0.08, 0.018), (0.004, 0.02, 0.003)]
WOOD = [(0.003, 0.02, 0.004)]

# ------------------------------------------------------------------ cleaned copies of the outside views
# Things standing in front of a wall (the barrel, the garden wall) hide the wall behind them in a straight-on
# view. Those patches of wall are filled with a nearby stretch of the same stone wall (a copy, never his file).
def clone(pic, box, dx, dy, feather=6):
    r0, r1, c0, c1 = box
    m = np.zeros((pic.H, pic.W), np.float32); m[r0:r1, c0:c1] = 1
    a = nd.gaussian_filter(m, feather)[..., None]
    src = np.roll(np.roll(pic.pic, -dy, 0), -dx, 1)
    pic.pic = pic.pic * (1 - a) + src * a
    lum = (src @ np.array([0.3, 0.55, 0.15], np.float32)) / 255
    pic.lum = pic.lum * (1 - a[..., 0]) + lum * a[..., 0]
    pic._rel = {}


FOUR_W = B.Picture("refs/u3-the-old-stone-house/exterior-four-views.png")   # copy for the walls
clone(FOUR_W, (590, 712, 15, 480), 1010, 0)        # front: wall foot behind the garden wall <- rear wall foot
clone(FOUR_W, (505, 665, 772, 812), 228, 0)       # front: right corner behind the barrel <- the rear view's clean corner stones
SIDE_W = B.Picture("refs/u3-the-old-stone-house/side-views-left-and-right.png")
clone(SIDE_W, (590, 760, 95, 705), 0, -150)        # left: gable foot behind the garden wall <- higher up
clone(SIDE_W, (420, 760, 1088, 1240), 400, 0)      # right: behind the barrel and downpipe <- rear part
save_cutout("u3-front", FOUR.img[110:720, 10:890], FOUR.fg[110:720, 10:890])
save_cutout("u3-rear", FOUR.img[110:720, 900:1765], FOUR.fg[110:720, 900:1765])
save_cutout("u3-left", SIDE.img[40:780, 40:860], SIDE.fg[40:780, 40:860])
save_cutout("u3-right", SIDE.img[40:780, 920:1730], SIDE.fg[40:780, 920:1730])
save_cutout("u3-main-three-quarter", MAIN.img, MAIN.fg)

# ------------------------------------------------------------------ parts
PARTS = []


def add(name, V, F, C, node, mat, weight=1.0, game=None, budget=None, emis=None):
    p = L.Part(name, V, F, budget=budget or 400, game=game)
    p.C = np.clip(np.asarray(C, float), 0, 255); p.node = node; p.mat = mat; p.weight = weight
    p.emissive = emis if emis is not None else False
    PARTS.append(p)
    return p


def flat(name, outline, holes, to3d, normal, paint, node, mat, step, weight=1.0, game_step=0.45, game_relief=None):
    """A flat face: built in its own 2D coordinates, painted and given relief by paint(P2) -> C, disp.
    game_relief: a grid spacing in metres: the game model keeps the face's relief too, at that spacing
    (for a face that is often seen nearly edge-on, where a flat painted face looks like stripes)."""
    P2, F = B.face2d(outline, holes, step * SK)
    V0 = to3d(P2)
    F = B.orient(V0, F, normal)
    C, disp = paint(P2)
    V = V0 + np.asarray(normal, float) * disp[:, None]
    def game():
        if game_relief:
            Pg, Fg = B.face2d(outline, holes, game_relief)
            dg = paint(Pg)[1]
            Vg = to3d(Pg) + np.asarray(normal, float) * dg[:, None]
            return Vg, B.orient(Vg, Fg, normal)
        Pg, Fg = B.face2d(outline, holes, game_step)
        Vg = to3d(Pg); return Vg, B.orient(Vg, Fg, normal)
    p = add(name, V, F, C, node, mat, weight, game=game)
    # the face remembers how it was painted, so the bake can paint each texel straight from his picture
    one = np.ones((len(P2), 1))
    p.paint2d = paint
    p.fit2d = np.linalg.lstsq(np.c_[V0, one], P2, rcond=None)[0]
    fw = np.linalg.lstsq(np.c_[P2, one], V0, rcond=None)[0]
    p.axes2d = (fw[0], fw[1], L.normalize(np.asarray(normal, float)[None])[0])
    p.C0 = p.C.copy()
    return p


# ---- the four walls: each has an outer view and an inner view, in "along the wall, height" coordinates
def wall_geo(w):
    """For wall w: along-coordinate name, outer plane, inner plane, outward normal, to3d makers."""
    if w == "front":
        return dict(n=np.array([0, 0, 1.0]), out=Z1, inn=ZI1, a=(X0, X1), ai=(XI0, XI1),
                    to=lambda c: (lambda P: np.c_[P[:, 0], P[:, 1], np.full(len(P), c)]))
    if w == "rear":
        return dict(n=np.array([0, 0, -1.0]), out=Z0, inn=ZI0, a=(X0, X1), ai=(XI0, XI1),
                    to=lambda c: (lambda P: np.c_[P[:, 0], P[:, 1], np.full(len(P), c)]))
    if w == "left":
        return dict(n=np.array([-1.0, 0, 0]), out=X0, inn=XI0, a=(Z0, Z1), ai=(ZI0, ZI1),
                    to=lambda c: (lambda P: np.c_[np.full(len(P), c), P[:, 1], P[:, 0]]))
    return dict(n=np.array([1.0, 0, 0]), out=X1, inn=XI1, a=(Z0, Z1), ai=(ZI0, ZI1),
                to=lambda c: (lambda P: np.c_[np.full(len(P), c), P[:, 1], P[:, 0]]))


def outer_src(w, a, Y):
    """Picture, columns, rows and pixels-per-metre that paint wall w's OUTER face at (a, Y)."""
    if w == "front":
        return FOUR_W, f_col(a), f_row(Y), F_PPM_Y
    if w == "rear":
        return FOUR_W, r_col(a), r_row(Y), R_PPM_Y
    if w == "left":
        return SIDE_W, l_col(a), l_row(Y), LS_PPM
    return SIDE_W, s_col(a), s_row(Y), RS_PPM


def inner_src(w, a, Y):
    if w == "front":
        return INS, in_f_col(a), in_f_row(a, Y), 140.0
    if w == "rear":
        return INS, in_b_col(a), in_b_row(Y), 140.0
    if w == "left":
        return INS, in_l_col(a), in_l_row(Y), 140.0
    return INS, in_r_col(a), in_r_row(Y), 140.0


def paint_src(src, specs):
    pic, c, r, ppm = src
    return pic.colour(c, r), pic.bump(c, r, ppm, specs)


def fold_paint(w, a_out, y_out, a_in, y_in, wdep):
    """Hidden surfaces inside the wall thickness (reveals, wall tops): the outer stretch is folded round
    the edge near the outside, the inner stretch near the inside, blended across the middle."""
    Co, do = paint_src(outer_src(w, a_out, y_out), STONE)
    Ci, di = paint_src(inner_src(w, a_in, y_in), STONE_IN)
    b = B.smoothstep(0.35 * T, 0.65 * T, wdep)[:, None]
    return Co * (1 - b) + Ci * b, do * (1 - b[:, 0]) + di * b[:, 0]


door_hole = B.arch_poly(DOOR["x0"], DOOR["x1"], DOOR["y0"], DOOR["spring"], DOOR["crown"])
win_hole = np.array([[WIN["x0"], WIN["y0"]], [WIN["x1"], WIN["y0"]], [WIN["x1"], WIN["y1"]], [WIN["x0"], WIN["y1"]]])
rwin_hole = np.array([[RWIN["x0"], RWIN["y0"]], [RWIN["x1"], RWIN["y0"]], [RWIN["x1"], RWIN["y1"]], [RWIN["x0"], RWIN["y1"]]])
fp_foot = np.array([[-FP["zs"], FLOOR - 0.02], [FP["zs"], FLOOR - 0.02], [FP["zs"], FP["mantel1"]], [0.54, H + 0.001],
                    [-0.54, H + 0.001], [-FP["zs"], FP["mantel1"]]])
niche_hole = B.arch_poly(NICHE["z0"], NICHE["z1"], FLOOR - 0.02, NICHE["spring"], NICHE["crown"])
HOLES_OUT = {"front": [door_hole, win_hole], "rear": [rwin_hole], "left": [], "right": []}
HOLES_IN = {"front": [door_hole, win_hole], "rear": [rwin_hole], "left": [], "right": [fp_foot, niche_hole]}

for w in ("front", "rear", "left", "right"):
    g = wall_geo(w)
    a0, a1 = g["a"]
    outl = [[a0, -0.10], [a1, -0.10], [a1, H], [a0, H]]
    flat(f"wall_{w}_out", outl, HOLES_OUT[w], g["to"](g["out"]), g["n"],
         lambda P, w=w: paint_src(outer_src(w, P[:, 0], P[:, 1]), STONE), "house", 0, 0.010)
    b0, b1 = g["ai"]
    outl = [[b0, FLOOR - 0.03], [b1, FLOOR - 0.03], [b1, H], [b0, H]]
    flat(f"wall_{w}_in", outl, HOLES_IN[w], g["to"](g["inn"]), -g["n"],
         lambda P, w=w: paint_src(inner_src(w, P[:, 0], P[:, 1]), STONE_IN), "house", 1, 0.012)
print(f"walls built {time.time() - t0:.0f} s")


# ---- wall tops: a ring at the eaves; each point belongs to the nearest outer face
def top_paint(P):
    X, Z = P[:, 0], P[:, 1]
    dist = np.c_[Z1 - Z, Z - Z0, X - X0, X1 - X]
    k = np.argmin(dist, 1); wd = dist[np.arange(len(P)), k]
    C = np.zeros((len(P), 3)); d = np.zeros(len(P))
    for i, w in enumerate(("front", "rear", "left", "right")):
        s = k == i
        if not s.any():
            continue
        a = X[s] if w in ("front", "rear") else Z[s]
        C[s], d[s] = fold_paint(w, a, H - wd[s], a, H - (T - wd[s]), wd[s])
    return C, d * 0.6


ring_out = [[X0, Z0], [X1, Z0], [X1, Z1], [X0, Z1]]
ring_in = [[XI0, ZI0], [XI1, ZI0], [XI1, ZI1], [XI0, ZI1]]
flat("wall_tops", ring_out, [ring_in], lambda P: np.c_[P[:, 0], np.full(len(P), H), P[:, 1]], np.array([0, 1.0, 0]),
     top_paint, "house", 1, 0.015, weight=0.5)


# ---- reveals: the sides of each opening, through the wall
def reveal(name, w, path2, inward2, node="house", mat=1, depth=T, z_start=0.0, weight=0.6):
    """path2: the opening's edge in (a, Y); inward2: unit 2D directions pointing into the stone, away
    from the opening (for folding the paint). The strip runs from the outer face (z_start metres in)
    to the inner face."""
    g = wall_geo(w)
    P2 = np.asarray(path2, float); D2 = np.asarray(inward2, float)
    to_out = g["to"](g["out"])
    path3 = to_out(P2) - g["n"] * z_start
    V, F, s, wd = B.grid_strip(path3, -g["n"], depth - z_start, step=0.012 * SK)
    seg = np.linalg.norm(np.diff(P2, axis=0), axis=1); s0 = np.r_[0, np.cumsum(seg)]
    a_e = np.interp(s, s0, P2[:, 0]); y_e = np.interp(s, s0, P2[:, 1])
    da = np.interp(s, s0, D2[:, 0]); dy = np.interp(s, s0, D2[:, 1])
    wdep = wd + z_start
    C, disp = fold_paint(w, a_e + wdep * da, y_e + wdep * dy, a_e + (T - wdep) * da, y_e + (T - wdep) * dy, wdep)
    # the strip faces into the opening: opposite to the inward direction
    nrm3 = -(to_out(np.c_[P2[:, 0] + D2[:, 0], P2[:, 1] + D2[:, 1]]) - to_out(P2))
    nrm3 = np.c_[[np.interp(s, s0, nrm3[:, k]) for k in range(3)]].T
    F = B.orient(V, F, nrm3[F].mean(1))
    V = V + L.normalize(nrm3) * disp[:, None] * 0.6
    nrm_pts = -(to_out(np.c_[P2[:, 0] + D2[:, 0], P2[:, 1] + D2[:, 1]]) - to_out(P2))
    game = lambda: B.strip2(path3, -g["n"] * (depth - z_start), nrm_pts)
    return add(name, V, F, C, node, mat, weight, game=game)


def arch_sides(hole):
    """The three edges of an arched opening (made by arch_poly): left side, arch, right side, each with
    the direction pointing into the stone."""
    pts = hole[2:][::-1]                     # the arch, from x0 to x1
    cx = (hole[0, 0] + hole[1, 0]) / 2
    left = (np.array([hole[0], pts[0]]), np.array([[-1.0, 0], [-1.0, 0]]))
    right = (np.array([pts[-1], hole[1]]), np.array([[1.0, 0], [1.0, 0]]))
    D = L.normalize(np.c_[(pts[:, 0] - cx) * 0.6, np.ones(len(pts))])
    return [left, (pts, D), right]


def arch_edge(hole):
    """The edge of an arched opening as one path (up the left side, over the arch, down the right
    side) with the direction pointing into the stone at each point."""
    hole = np.asarray(hole, float)
    pts = hole[2:][::-1]
    cx = (hole[0, 0] + hole[1, 0]) / 2
    t = np.linspace(0, 1, 10)[:-1, None]
    left = hole[0] + (pts[0] - hole[0]) * t
    right = pts[-1] + (hole[1] - pts[-1]) * np.r_[t[1:], [[1.0]]]
    path = np.r_[left, pts, right]
    D = np.r_[np.tile([-1.0, 0], (len(left), 1)), L.normalize(np.c_[(pts[:, 0] - cx) * 0.6, np.ones(len(pts))]),
              np.tile([1.0, 0], (len(right), 1))]
    return path, D


def rect_sides(hole):
    x0, y0 = hole[0]; x1, y1 = hole[2]
    return [(np.array([[x0, y0], [x0, y1]]), np.array([[-1.0, 0]] * 2)), (np.array([[x0, y1], [x1, y1]]), np.array([[0, 1.0]] * 2)),
            (np.array([[x1, y1], [x1, y0]]), np.array([[1.0, 0]] * 2)), (np.array([[x1, y0], [x0, y0]]), np.array([[0, -1.0]] * 2))]


for k, (pth, D) in enumerate(arch_sides(door_hole)):
    reveal(f"reveal_door{k}", "front", pth, D)
for nm, w, hole in (("reveal_window", "front", win_hole), ("reveal_rear_window", "rear", rwin_hole)):
    for k, (pth, D) in enumerate(rect_sides(hole)):
        reveal(f"{nm}{k}", w, pth, D)
print(f"tops and reveals {time.time() - t0:.0f} s")


# ---- corners: even out the colours where two views meet
def corners():
    P = {p.name: p for p in PARTS}
    for (wa, wb, xc, zc) in (("front", "left", X0, Z1), ("front", "right", X1, Z1), ("rear", "left", X0, Z0), ("rear", "right", X1, Z0)):
        B.level_seam([P[f"wall_{wa}_out"]], [P[f"wall_{wb}_out"]],
                     lambda V, xc=xc: (np.abs(V[:, 0] - xc), V[:, 1]), lambda V, zc=zc: (np.abs(V[:, 2] - zc), V[:, 1]))
    for (wa, wb, xc, zc) in (("front", "left", XI0, ZI1), ("front", "right", XI1, ZI1), ("rear", "left", XI0, ZI0), ("rear", "right", XI1, ZI0)):
        B.level_seam([P[f"wall_{wa}_in"]], [P[f"wall_{wb}_in"]],
                     lambda V, xc=xc: (np.abs(V[:, 0] - xc), V[:, 1]), lambda V, zc=zc: (np.abs(V[:, 2] - zc), V[:, 1]))


corners()


# ------------------------------------------------------------------ boxes from swatches (timbers, sills)
def timber(name, path, w, h, up, swatch, node, mat, seed=0, weight=0.8, rough=0.08, relief=WOOD):
    """A hewn timber painted from a stretch of timber in one of his pictures (pic, p0, p1, half width, ppm)."""
    pic, p0, p1, hw, ppm = swatch
    V, F, along, around, game, length = B.beam(path, w, h, up=up, step=0.012 * SK, rough=rough, seed=seed)
    off = np.random.default_rng(seed).random() * 3
    c, r = B.swatch_paint(pic, p0, p1, hw, along, around, length, 2 * (w + h), ppm, offset=off)
    C = pic.colour(c, r)
    disp = pic.bump(c, r, ppm, relief)
    Vn = L.vertex_normals(V, F)
    V = V + Vn * disp[:, None]
    return add(name, V, F, C, node, mat, weight, game=game)


SW_BATTEN = (FOUR, (300, 240), (520, 252), 7, F_PPM_Y)
SW_RAFTER = (FOUR, (478, 200), (418, 340), 9, F_PPM_Y)
SW_BEAM = (SIDE, (290, 331), (520, 331), 9, LS_PPM)
SW_POST = (SIDE, (436, 212), (436, 318), 6, LS_PPM)
SW_LINTEL_F = (FOUR, (470, 393), (625, 393), 10, F_PPM_Y)
SW_POST_F = (FOUR, (632, 420), (632, 645), 12, F_PPM_Y)
SW_SILL_F = (FOUR, (244, 542), (362, 542), 8, F_PPM_Y)
SW_WLINTEL_F = (FOUR, (228, 407), (364, 407), 6, F_PPM_Y)
SW_SILL_R = (FOUR, (1448, 548), (1530, 548), 6, R_PPM_Y)
SW_WLINTEL_R = (FOUR, (1438, 422), (1530, 422), 6, R_PPM_Y)
SW_STEP = (FOUR, (492, 668), (640, 668), 9, F_PPM_Y)
SW_MANTEL = (INS, (982, 654), (1326, 654), 12, 140.0)
SW_BLOCK = (SIDE, (1100, 735), (1225, 735), 14, RS_PPM)
SW_PIPE = (SIDE, (1140, 455), (1140, 525), 6, RS_PPM)
SW_TAP = (SIDE, (1166, 668), (1176, 690), 4, RS_PPM)
SW_GWALL = (FOUR, (100, 640), (330, 640), 14, F_PPM_Y)

# ---- door frame, threshold, steps, sills and lintels
zf = Z1 - 0.13
timber("door_post_right", [[1.535, DOOR["y0"] + 0.02, zf], [1.535, DOOR["crown"] + 0.02, zf]], 0.25, 0.26, (0, 0, 1),
       SW_POST_F, "house", 0, seed=1)
timber("door_post_left", [[0.40, DOOR["y0"] + 0.02, zf], [0.40, DOOR["spring"] + 0.02, zf]], 0.08, 0.26, (0, 0, 1),
       SW_POST_F, "house", 0, seed=2)
arc_x = np.linspace(0.02, 1.76, 9)
hole_top = np.interp(arc_x, door_hole[2:][::-1][:, 0], door_hole[2:][::-1][:, 1])
arc_y = np.where((arc_x > DOOR["x0"]) & (arc_x < DOOR["x1"]), hole_top, DOOR["spring"]) + 0.1
timber("door_lintel", np.c_[arc_x, arc_y, np.full(9, Z1 - 0.10)], 0.26, 0.2, (0, 1, 0), SW_LINTEL_F, "house", 0, seed=3)
timber("threshold", [[0.36, 0.17, Z1 - 0.18], [1.66, 0.17, Z1 - 0.18]], 0.52, 0.34, (0, 1, 0), SW_STEP, "house", 0, seed=4,
       rough=0.03, relief=STONE)
timber("step", [[0.30, 0.085, Z1 + 0.27], [1.72, 0.085, Z1 + 0.27]], 0.36, 0.17, (0, 1, 0), SW_STEP, "ground", 0, seed=5,
       rough=0.05, relief=STONE)
timber("window_sill", [[-1.64, 1.20, Z1 - 0.02], [-0.63, 1.20, Z1 - 0.02]], 0.22, 0.16, (0, 1, 0), SW_SILL_F, "house", 0,
       seed=6, rough=0.04, relief=STONE)
timber("window_lintel", [[-1.64, 2.235, Z1 - 0.10], [-0.65, 2.235, Z1 - 0.10]], 0.24, 0.15, (0, 1, 0), SW_WLINTEL_F, "house", 0, seed=7)
timber("rear_sill", [[-1.63, 1.19, Z0 + 0.02], [-0.95, 1.19, Z0 + 0.02]], 0.22, 0.12, (0, 1, 0), SW_SILL_R, "house", 0,
       seed=8, rough=0.04, relief=STONE)
timber("rear_lintel", [[-1.62, 2.245, Z0 + 0.10], [-0.92, 2.245, Z0 + 0.10]], 0.24, 0.13, (0, 1, 0), SW_WLINTEL_R, "house", 0, seed=9)


# ---- window and shutters
def panel(name, x0, x1, y0, y1, z_out, thick, out_paint, in_paint, node, mat_out, emis_fn=None, step=0.006):
    """A flat panel in an opening (the glazed window, a closed shutter): outer face painted from the
    outside view, inner face from the inside sheet."""
    outl = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
    sign = 1 if z_out > 0 else -1
    for side, zz, nrm, pf, mat in (("out", z_out, [0, 0, sign], out_paint, mat_out), ("in", z_out - sign * thick, [0, 0, -sign], in_paint, 1)):
        p = flat(f"{name}_{side}", outl, [], lambda P, zz=zz: np.c_[P[:, 0], P[:, 1], np.full(len(P), zz)],
                 np.array(nrm, float), pf, node, mat, step, weight=1.3, game_step=1.0)
        if side == "out" and emis_fn is not None:
            p.emissive = emis_fn(p)


def glow(p):
    """How much each point of the window glows: warm, bright pixels of his front view (the lit room
    behind the broken pane)."""
    c, r = f_col(p.V[:, 0]), f_row(p.V[:, 1])
    rgb = FOUR.colour(c, r)
    warm = (rgb[:, 0] - rgb[:, 2]) / 255; bright = rgb.max(1) / 255
    return np.clip((warm - 0.25) / 0.25, 0, 1) * np.clip((bright - 0.45) / 0.3, 0, 1)


win_out = lambda P: (FOUR.colour(f_col(P[:, 0]), f_row(P[:, 1])), FOUR.bump(f_col(P[:, 0]), f_row(P[:, 1]), F_PPM_Y, [(0.004, 0.03, 0.012)]))
win_in_col = B.pwl([WIN["x1"], WIN["x0"]], [478, 600]); win_in_row = B.pwl([WIN["y0"], WIN["y1"]], [300, 165])
win_in = lambda P: (INS.colour(win_in_col(P[:, 0]), win_in_row(P[:, 1])), INS.bump(win_in_col(P[:, 0]), win_in_row(P[:, 1]), 140, [(0.004, 0.03, 0.01)]))
panel("window", WIN["x0"], WIN["x1"], WIN["y0"], WIN["y1"], Z1 - 0.08, 0.05, win_out, win_in, "house", 0, emis_fn=glow)

rs_out = lambda P: (FOUR.colour(r_col(P[:, 0]), r_row(P[:, 1])), FOUR.bump(r_col(P[:, 0]), r_row(P[:, 1]), R_PPM_Y, [(0.004, 0.03, 0.008)]))
rs_in_col = B.pwl([RWIN["x1"], RWIN["x0"]], [538, 602]); rs_in_row = B.pwl([RWIN["y0"], RWIN["y1"]], [770, 660])
rs_in = lambda P: (INS.colour(rs_in_col(P[:, 0]), rs_in_row(P[:, 1])), INS.bump(rs_in_col(P[:, 0]), rs_in_row(P[:, 1]), 140, [(0.004, 0.03, 0.008)]))
panel("rear_shutter", RWIN["x0"], RWIN["x1"], RWIN["y0"], RWIN["y1"], Z0 + 0.06, 0.05, rs_out, rs_in, "house", 0)


def board(name, mask_full, pic, cols, rows, ppm, thick, place, node, mat, relief=[(0.004, 0.03, 0.006)], g=0.008, edge=0.006):
    """A board cut to a mask in a picture (cols, rows: the mask's box). place(u, v, z) -> world, where
    (u, v) are metres across the picture's box from its bottom-left. Both faces painted from the
    picture (the back of a board copies its front). edge: how far in from its outline it reaches
    full thickness (a few mm for a plank; much more for a cushion that feathers out)."""
    c0, c1 = cols; r0, r1 = rows
    sub = mask_full[r0:r1, c0:c1]
    k = ppm * g                                   # picture pixels per sheet cell
    hh = int((r1 - r0) / k); ww = int((c1 - c0) / k)
    rr = np.clip((np.arange(hh) + 0.5) * k, 0, r1 - r0 - 1).astype(int); cc = np.clip((np.arange(ww) + 0.5) * k, 0, c1 - c0 - 1).astype(int)
    m = sub[rr][:, cc]
    V, F = B.sheet(m, g, thick / 2, edge, step=SK)
    u, v, z = V[:, 0], V[:, 1] + hh * g, V[:, 2]
    col = c0 + u / g * k; row = r0 + (hh * g - v) / g * k
    C = pic.colour(col, row); disp = pic.bump(col, row, ppm, relief)
    zz = z + np.sign(z) * disp
    Vw = place(u, v, zz)
    def game():
        Vg, Fg = L.simplify(V, F, 180)
        return place(Vg[:, 0], Vg[:, 1] + hh * g, Vg[:, 2]), Fg
    return add(name, Vw, F, C, node, mat, 1.2, game=game)


hsvF = np.asarray(Image.fromarray(FOUR.img).convert("HSV")).astype(float)
hF, sF, vF = hsvF[..., 0] * 360 / 255, hsvF[..., 1] / 255, hsvF[..., 2] / 255
hsvS = np.asarray(Image.fromarray(SIDE.img).convert("HSV")).astype(float)
hS, sS, vS = hsvS[..., 0] * 360 / 255, hsvS[..., 1] / 255, hsvS[..., 2] / 255
# the broken shutter: magenta-red boards and their iron straps, inside its box (cols 150-252, rows 407-572)
sh = np.zeros_like(FOUR.fg)
box = (slice(405, 574), slice(148, 256))
sh[box] = ((hF[box] > 300) | (hF[box] < 12)) & (sF[box] > 0.28) & (vF[box] > 0.18)
sh[box] |= (hF[box] > 15) & (hF[box] < 50) & (sF[box] > 0.45) & (vF[box] > 0.35)       # brass straps
sh = nd.binary_closing(sh, iterations=3) & FOUR.fg
sh = nd.binary_fill_holes(sh); sh = kit.largest(nd.binary_opening(sh, iterations=2))
HINGE_X, SWING = -1.55, np.radians(15)
def place_shutter(u, v, z):
    """u: metres from the board's left edge (picture column 148); the hinge is its right edge
    (column 256, X -1.55); v: metres up from its bottom (row 574)."""
    du = (256 - 148) / F_PPM_Y - u               # distance from the hinge
    X = HINGE_X - du * np.cos(SWING) + z * np.sin(SWING)
    Z = Z1 + 0.03 + du * np.sin(SWING) + z * np.cos(SWING)
    return np.c_[X, (695 - 574) / F_PPM_Y + v, Z]
board("shutter_broken", sh, FOUR, (148, 256), (405, 574), F_PPM_Y, 0.04, place_shutter, "house", 0)

# the two inside shutters, open against the inner face (inside sheet cols 420-475 and 600-655, rows 150-316)
for nm, (c0, c1) in (("shutter_in_a", (420, 476)), ("shutter_in_b", (600, 656))):
    m = np.zeros(INS.img.shape[:2], bool); m[150:316, c0:c1] = True
    xa, xb = float(np.interp(c0, in_f_col.ys, in_f_col.xs)), float(np.interp(c1, in_f_col.ys, in_f_col.xs))
    def place_in(u, v, z, xa=xa, xb=xb, c0=c0, c1=c1):
        X = xa + (xb - xa) * u / ((c1 - c0) / 140.0)
        Y = WIN["y0"] - 0.08 + v * (WIN["y1"] - WIN["y0"] + 0.18) / ((316 - 150) / 140.0)
        return np.c_[X, Y, ZI1 - 0.025 - z]
    board(nm, m, INS, (c0, c1), (150, 316), 140.0, 0.03, place_in, "house", 1)
print(f"door frame, windows, shutters {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ the door (its own node)
leaf = B.arch_poly(DOOR["leaf0"], DOOR["leaf1"], DOOR["y0"] + 0.04, DOOR["spring"] - 0.01, DOOR["crown"] - 0.01)
ZD = Z1 - 0.29                                       # door's outer face (behind the posts)
# strap hinges and the knocker plate: brass/iron pixels of the front view, raised 8 mm
strap = ((hF > 18) & (hF < 55) & (sF > 0.42) & (vF > 0.4)) | ((vF < 0.22) & (sF < 0.5))
strap = nd.gaussian_filter(nd.binary_opening(strap, iterations=1).astype(np.float32), 1.0)
def door_out(P):
    c, r = f_col(P[:, 0]), f_row(P[:, 1])
    d = FOUR.bump(c, r, F_PPM_Y, [(0.004, 0.05, 0.007)]) + 0.008 * L.bilinear(strap, c, r)
    return FOUR.colour(c, r), d
din_col = B.pwl([DOOR["leaf1"], DOOR["leaf0"]], [160, 310]); din_row = B.pwl([DOOR["y0"] + 0.04, DOOR["crown"]], [418, 162])
door_in = lambda P: (INS.colour(din_col(P[:, 0]), din_row(P[:, 1])), INS.bump(din_col(P[:, 0]), din_row(P[:, 1]), 140, [(0.004, 0.05, 0.006)]))
for side, zz, nrm, pf, mat in (("out", ZD, [0, 0, 1.0], door_out, 0), ("in", ZD - 0.06, [0, 0, -1.0], door_in, 1)):
    flat(f"door_{side}", leaf, [], lambda P, zz=zz: np.c_[P[:, 0], P[:, 1], np.full(len(P), zz)], np.array(nrm), pf,
         "door", mat, 0.005, weight=1.6, game_step=0.5)
# the door's edge, all round
ep = np.r_[leaf, leaf[:1]]
V, F, s, wd = B.grid_strip(np.c_[ep, np.full(len(ep), ZD)], [0, 0, -1.0], 0.06, step=0.008 * SK)
seg = np.linalg.norm(np.diff(ep, axis=0), axis=1); s0 = np.r_[0, np.cumsum(seg)]
ex, ey = np.interp(s, s0, ep[:, 0]), np.interp(s, s0, ep[:, 1])
cx = (DOOR["leaf0"] + DOOR["leaf1"]) / 2
F = B.orient(V, F, np.c_[V[:, 0] - cx, V[:, 1] - 1.2, np.zeros(len(V))][F].mean(1))
ep3 = np.c_[ep, np.full(len(ep), ZD)]
add("door_edge", V, F, FOUR.colour(f_col(ex - np.sign(ex - cx) * 0.03), f_row(np.clip(ey, 0.4, 2.2))), "door", 0, 0.6,
    game=lambda: B.strip2(ep3, [0, 0, -0.06], np.c_[ep[:, 0] - cx, ep[:, 1] - 1.2, np.zeros(len(ep))]))
# the brass ring knocker (front view: ring centre col 592, row 530, about 10 px across)
kx, ky = (592 - 85) / F_PPM_X + X0, (695 - 534) / F_PPM_Y
th = np.linspace(0, 2 * np.pi, 400, endpoint=False)
ring = np.c_[kx + 0.065 * np.sin(th), ky + 0.065 * np.cos(th) - 0.02, np.full_like(th, ZD + 0.035)]
Vr, Fr = L.tube(ring, 0.011, n_around=48, closed=True)
add("knocker", Vr, Fr, FOUR.colour(f_col(Vr[:, 0]), f_row(Vr[:, 1])), "door", 0, 1.5,
    game=lambda: L.tube(ring[::40], 0.011, n_around=6, closed=True))
print(f"door {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ chimney: breast, stack, cap
def box_faces(name, x0, x1, y0, y1, z0, z1, painters, node, mat, step=0.012, skip=(), weight=1.0):
    """Faces of a box; painters[face] = paint(P2) with P2 in that face's own (u, v) (u, v as listed)."""
    defs = {
        "+x": ([[z0, y0], [z1, y0], [z1, y1], [z0, y1]], lambda P: np.c_[np.full(len(P), x1), P[:, 1], P[:, 0]], [1, 0, 0]),
        "-x": ([[z0, y0], [z1, y0], [z1, y1], [z0, y1]], lambda P: np.c_[np.full(len(P), x0), P[:, 1], P[:, 0]], [-1, 0, 0]),
        "+z": ([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], lambda P: np.c_[P[:, 0], P[:, 1], np.full(len(P), z1)], [0, 0, 1]),
        "-z": ([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], lambda P: np.c_[P[:, 0], P[:, 1], np.full(len(P), z0)], [0, 0, -1]),
        "+y": ([[x0, z0], [x1, z0], [x1, z1], [x0, z1]], lambda P: np.c_[P[:, 0], np.full(len(P), y1), P[:, 1]], [0, 1, 0]),
    }
    for f, (outl, to3d, n) in defs.items():
        if f in skip or f not in painters:
            continue
        flat(f"{name}_{f}", outl, [], to3d, np.array(n, float), painters[f], node, mat, step, weight=weight, game_step=0.6)


def side_paint(P):          # stack's +X face: right view
    c, r = stack_s_col(P[:, 0]), stack_s_row(P[:, 1])
    return SIDE.colour(c, r), SIDE.bump(c, r, RS_PPM, STONE)
sx0, sx1, sz = STACK["x0"], STACK["x1"], STACK["z"]
# His front, rear and main pictures draw the stack tapering: full width where it leaves the roof, its
# outer (+X) face then leaning in by 18 cm over half a metre, straight again up to a wider cap course.
# The right view sees no change (it looks straight at that face).
SX_TOP = sx1 - 0.18
stack_x1 = B.pwl([H, 3.20, 3.70, STACK["top"]], [sx1, sx1, SX_TOP, SX_TOP])
# the stack's outer edge in the front and rear pictures, row by row (it flares toward the roof line)
_f_edge = B.pwl([140, 152, 230, 260, 300, 340, 385], [787, 778, 780, 790, 800, 812, 812])
_r_edge = B.pwl([140, 165, 220, 260, 300, 340, 400], [998, 1003, 1000, 990, 982, 970, 965])
def front_stack(P):
    r = stack_f_row(P[:, 1])
    c = 680 + (P[:, 0] - sx0) / (stack_x1(P[:, 1]) - sx0) * (_f_edge(r) - 680)
    return FOUR.colour(c, r), FOUR.bump(c, r, F_PPM_Y, STONE)
def rear_stack(P):
    r = stack_r_row(P[:, 1])
    c = 1110 + (P[:, 0] - sx0) / (stack_x1(P[:, 1]) - sx0) * (_r_edge(r) - 1110)
    return FOUR.colour(c, r), FOUR.bump(c, r, R_PPM_Y, STONE)
def inner_stack(P):         # the face toward the roof: nobody's picture sees it; copies the +X face
    return side_paint(np.c_[-P[:, 0], P[:, 1]])
_ys = [H, 3.20, 3.70, STACK["top"]]
for k in range(3):                                   # the +X face in three pieces: straight, leaning, straight
    ya, yb = _ys[k], _ys[k + 1]; xa, xb = float(stack_x1(ya)), float(stack_x1(yb))
    nrm = L.normalize(np.array([yb - ya, -(xb - xa), 0.0]))
    flat(f"stack_+x{k}", [[-sz, ya], [sz, ya], [sz, yb], [-sz, yb]], [],
         lambda P, ya=ya, yb=yb, xa=xa, xb=xb: np.c_[xa + (P[:, 1] - ya) * (xb - xa) / (yb - ya), P[:, 1], P[:, 0]],
         nrm, side_paint, "house", 0, 0.011, game_step=0.6)
_outl = [[sx0, H], [sx1, H], [sx1, 3.20], [SX_TOP, 3.70], [SX_TOP, STACK["top"]], [sx0, STACK["top"]]]
for f, zz, nrm, pf in (("+z", sz, [0, 0, 1.0], front_stack), ("-z", -sz, [0, 0, -1.0], rear_stack)):
    flat(f"stack_{f}", _outl, [], lambda P, zz=zz: np.c_[P[:, 0], P[:, 1], np.full(len(P), zz)], np.array(nrm), pf,
         "house", 0, 0.011, game_step=0.6)
flat("stack_-x", [[-sz, H], [sz, H], [sz, STACK["top"]], [-sz, STACK["top"]]], [],
     lambda P: np.c_[np.full(len(P), sx0), P[:, 1], P[:, 0]], np.array([-1.0, 0, 0]), inner_stack, "house", 0, 0.011, game_step=0.6)
cx0, cx1, cz = sx0 - 0.05, SX_TOP + 0.05, sz + 0.05
def cap_paint(face):
    def f(P):
        if face == "+x":
            return side_paint(np.c_[P[:, 0] * sz / cz, P[:, 1]])
        if face == "-x":
            return side_paint(np.c_[-P[:, 0] * sz / cz, P[:, 1]])
        if face in ("+z", "-z"):        # the cap course of the front (rear) picture, edge to edge
            r = (stack_f_row if face == "+z" else stack_r_row)(P[:, 1])
            t = (P[:, 0] - cx0) / (cx1 - cx0)
            c = 676 + t * (787 - 676) if face == "+z" else 1112 - t * (1112 - 998)
            return FOUR.colour(c, r), FOUR.bump(c, r, F_PPM_Y, STONE)
        # top: stone, laid flat from the stack's own face in the right view (its upper stones, rows
        # 115-240, at the same scale), not the cap's thin front edge stretched across
        c = stack_s_col(P[:, 1] * sz / cz)
        r = 115 + (P[:, 0] - cx0) / (cx1 - cx0) * 125
        return SIDE.colour(c, r), SIDE.bump(c, r, RS_PPM, STONE)
    return f
box_faces("cap", cx0, cx1, STACK["top"], STACK["cap"], -cz, cz, {k: cap_paint(k) for k in ("+x", "-x", "+z", "-z", "+y")},
          "house", 0, step=0.01)
# the breast: 10 cm proud of the right gable, tapering from 1.38 m wide at the ground to the stack
bw = lambda y: 0.69 + (0.42 - 0.69) * np.clip(y / H, 0, 1)
br_out = [[-0.69, -0.10], [0.69, -0.10], [0.42, H], [-0.42, H]]
flat("breast_face", br_out, [], lambda P: np.c_[np.full(len(P), X1 + 0.10), P[:, 1], P[:, 0]], np.array([1.0, 0, 0]),
     lambda P: paint_src(outer_src("right", P[:, 0], P[:, 1]), STONE), "house", 0, 0.010)
for sgn in (1, -1):
    yy = np.linspace(-0.10, H, 40)
    path = np.c_[np.full_like(yy, X1 + 0.10), yy, sgn * bw(yy)]
    V, F, s, wd = B.grid_strip(path, [-1.0, 0, 0], 0.10, step=0.01 * SK)
    zz = V[:, 2]; Yv = V[:, 1]
    C, d = paint_src(outer_src("right", zz - sgn * (0.10 - (V[:, 0] - X1)), Yv), STONE)
    F = B.orient(V, F, [0, 0, sgn])
    add(f"breast_side{sgn:+d}", V + np.array([0, 0, sgn]) * d[:, None] * 0.5, F, C, "house", 0, 0.6,
        game=lambda path=path, sgn=sgn: B.strip2(path[[0, -1]], [-0.10, 0, 0], [0, 0, sgn]))
print(f"chimney {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ fireplace (inside the right gable)
fx, zs, zo = FP["front"], FP["zs"], FP["zo"]
fire_hole = B.arch_poly(-zo, zo, FP["hearth"], FP["spring"], FP["crown"])
def in_r(P):
    c, r = in_r_col(P[:, 0]), in_r_row(P[:, 1])
    return INS.colour(c, r), INS.bump(c, r, 140, STONE_IN)
flat("fp_front", [[-zs, FP["hearth"]], [zs, FP["hearth"]], [zs, FP["mantel0"]], [-zs, FP["mantel0"]]], [fire_hole],
     lambda P: np.c_[np.full(len(P), fx), P[:, 1], P[:, 0]], np.array([-1.0, 0, 0]), in_r, "house", 1, 0.010, weight=1.3)
for sgn in (1, -1):        # the surround's sides: the front face folded round its corner
    flat(f"fp_side{sgn:+d}", [[fx, FP["hearth"]], [XI1, FP["hearth"]], [XI1, FP["mantel0"]], [fx, FP["mantel0"]]], [],
         lambda P, sgn=sgn: np.c_[P[:, 0], P[:, 1], np.full(len(P), sgn * zs)], np.array([0, 0, sgn * 1.0]),
         lambda P, sgn=sgn: in_r(np.c_[sgn * (zs - (P[:, 0] - fx)), P[:, 1]]), "house", 1, 0.012)
# firebox: back wall straight-on in his inside picture; the sides and the arched top copy it
flat("fp_back", fire_hole, [], lambda P: np.c_[np.full(len(P), FP["back"]), P[:, 1], P[:, 0]], np.array([-1.0, 0, 0]),
     in_r, "house", 1, 0.010)
fp_path, fp_dir = arch_edge(fire_hole)
fp_path = fp_path[::-1]; fp_dir = fp_dir[::-1]
V, F, s, wd = B.grid_strip(np.c_[np.full(len(fp_path), fx), fp_path[:, 1], fp_path[:, 0]], [1.0, 0, 0], FP["back"] - fx, step=0.012 * SK)
seg = np.linalg.norm(np.diff(fp_path, axis=0), axis=1); s0 = np.r_[0, np.cumsum(seg)]
ez, ey = np.interp(s, s0, fp_path[:, 0]), np.interp(s, s0, fp_path[:, 1])
dz, dy = np.interp(s, s0, fp_dir[:, 0]), np.interp(s, s0, fp_dir[:, 1])
C, d = in_r(np.c_[ez - dz * (FP["back"] - V[:, 0]) * 0.4, ey - dy * (FP["back"] - V[:, 0]) * 0.4])
nn = -np.c_[np.zeros(len(V)), dy, dz]
F = B.orient(V, F, nn[F].mean(1))
fp3 = np.c_[np.full(len(fp_path), fx), fp_path[:, 1], fp_path[:, 0]]
add("fp_box", V + L.normalize(nn) * d[:, None] * 0.5, F, C, "house", 1, 0.8,
    game=lambda: B.strip2(fp3, [FP["back"] - fx, 0, 0], -np.c_[np.zeros(len(fp_path)), fp_dir[:, 1], fp_dir[:, 0]]))
# hearth: a raised slab in front; its top copies the hearth stones of his picture, back and forth
hx0 = 1.65
def hearth_top(P):
    X, Z = P[:, 0], P[:, 1]
    t = (X - hx0) / 0.12; t = 1 - np.abs((t % 2) - 1)
    return in_r(np.c_[Z, FP["hearth"] - 0.01 - t * 0.17])
flat("hearth_top", [[hx0, -0.75], [FP["back"], -0.75], [FP["back"], 0.75], [hx0, 0.75]], [],
     lambda P: np.c_[P[:, 0], np.full(len(P), FP["hearth"]), P[:, 1]], np.array([0, 1.0, 0]), hearth_top, "house", 1, 0.012)
flat("hearth_front", [[-0.75, FLOOR - 0.02], [0.75, FLOOR - 0.02], [0.75, FP["hearth"]], [-0.75, FP["hearth"]]], [],
     lambda P: np.c_[np.full(len(P), hx0), P[:, 1], P[:, 0]], np.array([-1.0, 0, 0]),
     lambda P: in_r(np.c_[P[:, 0] * zs / 0.75, P[:, 1]]), "house", 1, 0.010)
for sgn in (1, -1):
    flat(f"hearth_side{sgn:+d}", [[hx0, FLOOR - 0.02], [XI1, FLOOR - 0.02], [XI1, FP["hearth"]], [hx0, FP["hearth"]]], [],
         lambda P, sgn=sgn: np.c_[P[:, 0], P[:, 1], np.full(len(P), sgn * 0.75)], np.array([0, 0, sgn * 1.0]),
         lambda P, sgn=sgn: in_r(np.c_[sgn * (zs - (P[:, 0] - hx0) * 0.3), P[:, 1]]), "house", 1, 0.012)
timber("mantel", [[1.985 + 0.235, 1.95, -0.78], [1.985 + 0.235, 1.95, 0.78]], 0.47, 0.20, (0, 1, 0), SW_MANTEL, "house", 1, seed=11)
# hood: tapering from the mantel to the chimney stack
hood_y0, hood_y1 = FP["mantel1"], 3.05
def hood_w(y):
    return zs + (sz - zs) * np.clip((y - hood_y0) / (hood_y1 - hood_y0), 0, 1)
def hood_x(y):
    return fx + (sx0 - fx) * np.clip((y - hood_y0) / (hood_y1 - hood_y0), 0, 1)
hood_col = lambda Z, Y: 1150 + Z / hood_w(Y) * (150 + (55 - 150) * np.clip((Y - hood_y0) / (hood_y1 - hood_y0), 0, 1))
hood_row = B.pwl([hood_y0, hood_y1], [640, 515])
def hood_front(P):
    c, r = hood_col(P[:, 0], P[:, 1]), hood_row(P[:, 1])
    return INS.colour(c, r), INS.bump(c, r, 140, STONE_IN)
hood_outl = [[-zs, hood_y0], [zs, hood_y0], [sz, hood_y1], [-sz, hood_y1]]
flat("hood_front", hood_outl, [], lambda P: np.c_[hood_x(P[:, 1]), P[:, 1], P[:, 0]], np.array([-1.0, 0, 0]), hood_front,
     "house", 1, 0.011)
for sgn in (1, -1):
    yy = np.linspace(hood_y0, hood_y1, 30)
    path = np.c_[hood_x(yy), yy, sgn * hood_w(yy)]
    V, F, s, wd = B.grid_strip(path, [1.0, 0, 0], XI1 + 0.2 - fx, step=0.012 * SK)
    C, d = hood_front(np.c_[sgn * (hood_w(V[:, 1]) - (V[:, 0] - hood_x(V[:, 1])) * 0.5), V[:, 1]])
    F = B.orient(V, F, [0, 0, sgn])
    add(f"hood_side{sgn:+d}", V + np.array([0, 0, sgn]) * d[:, None] * 0.5, F, C, "house", 1, 0.7,
        game=lambda path=path, sgn=sgn: B.strip2(path[[0, -1]], [XI1 + 0.2 - fx, 0, 0], [0, 0, sgn]))
# niche: a shallow arched recess toward the front
nd_ = NICHE["depth"]
flat("niche_back", niche_hole, [], lambda P: np.c_[np.full(len(P), XI1 + nd_), P[:, 1], P[:, 0]], np.array([-1.0, 0, 0]),
     in_r, "house", 1, 0.010)
npth, ndir = arch_edge(niche_hole)
V, F, s, wd = B.grid_strip(np.c_[np.full(len(npth), XI1), npth[:, 1], npth[:, 0]], [1.0, 0, 0], nd_, step=0.012 * SK)
seg = np.linalg.norm(np.diff(npth, axis=0), axis=1); s0 = np.r_[0, np.cumsum(seg)]
ez, ey = np.interp(s, s0, npth[:, 0]), np.interp(s, s0, npth[:, 1])
dz, dy = np.interp(s, s0, ndir[:, 0]), np.interp(s, s0, ndir[:, 1])
C, d = in_r(np.c_[ez + dz * (V[:, 0] - XI1), ey + dy * (V[:, 0] - XI1)])
nn = -np.c_[np.zeros(len(V)), dy, dz]
F = B.orient(V, F, nn[F].mean(1))
add("niche_box", V, F, C, "house", 1, 0.6, budget=120)
print(f"fireplace {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ floor (from the empty-interior picture)
# Four-corner warp of his picture's floor: back-left corner (300, 625), back-right before the hearth
# (1100, 623), and the picture's bottom edge (-87, 941) .. (1500, 941). The back wall is at v = 0; v = 1
# is 0.75 m from the front wall's inside; the strip nearer the door copies the seen floor mirrored.
def homog(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y, -u]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y, -v])
    h = np.linalg.svd(np.array(A))[2][-1].reshape(3, 3)
    return h / h[2, 2]
HF = homog([(0, 0), (1, 0), (0, 1), (1, 1)], [(300, 625), (1100, 623), (-87, 941), (1500, 941)])
FZ1 = 0.75
def floor_paint(P):
    X, Z = P[:, 0], P[:, 1]
    u = (X - XI0) / (XI1 - XI0); v = (Z - ZI0) / (FZ1 - ZI0)
    v = np.where(v > 1, 2 - v, v)
    q = np.c_[u, v, np.ones(len(u))] @ HF.T
    c, r = q[:, 0] / q[:, 2], q[:, 1] / q[:, 2]
    c = np.clip(c, 2, EMPTY.W - 3); r = np.clip(r, 2, EMPTY.H - 3)
    return EMPTY.colour(c, r), EMPTY.bump(c, r, 120, [(0.008, 0.08, 0.012)])
floor_outl = [[XI0, ZI0], [XI1, ZI0], [XI1, ZI1], [DOOR["x1"], ZI1], [DOOR["x1"], ZI1 + 0.001], [DOOR["x0"], ZI1 + 0.001],
              [DOOR["x0"], ZI1], [XI0, ZI1]]
flat("floor", [[XI0, ZI0], [XI1, ZI0], [XI1, ZI1], [XI0, ZI1]], [], lambda P: np.c_[P[:, 0], np.full(len(P), FLOOR), P[:, 1]],
     np.array([0, 1.0, 0]), floor_paint, "house", 1, 0.014, weight=0.9)
print(f"floor {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ roof timbers
RAF_X = np.r_[-2.675 + np.arange(8) * 0.62]
for k, xr in enumerate(RAF_X):
    for side in (1, -1):
        stick = 0.25 if k == 0 else 0.06               # the left gable pair crosses and sticks up
        zz = np.array([side * 1.95, -side * stick])
        yy = rafter_y(xr, zz) + np.where(zz * side < 0, 2 * np.abs(zz) * slope(xr), 0)
        up = L.normalize(np.array([0, 1.0, side * slope(xr)]))
        timber(f"rafter{k}{'f' if side > 0 else 'r'}", np.c_[[xr, xr], yy, zz], 0.11, RAF_H, up, SW_RAFTER, "roof", 1,
               seed=20 + 2 * k + (side > 0))
# short rafters each side of the chimney stack, at the right gable
for side in (1, -1):
    zz = np.array([side * 1.95, side * (sz + 0.03)])
    yy = rafter_y(2.675, zz)
    up = L.normalize(np.array([0, 1.0, side * slope(2.675)]))
    timber(f"rafter_end{'f' if side > 0 else 'r'}", np.c_[[2.675, 2.675], yy, zz], 0.11, RAF_H, up, SW_RAFTER, "roof", 1, seed=40 + side)
# ridge (sagging) and wall plates
xs = np.linspace(-3.0, sx0 - 0.02, 9)
timber("ridge", np.c_[xs, ridge(xs) - 0.085, np.zeros_like(xs)], 0.17, 0.17, (0, 1, 0), SW_BEAM, "roof", 1, seed=50)
for side in (1, -1):
    timber(f"wall_plate{'f' if side > 0 else 'r'}", [[-3.05, WP_Y, side * WP_Z], [sx0 - 0.05, WP_Y, side * WP_Z]], 0.22, 0.18,
           (0, 1, 0), SW_BEAM, "roof", 1, seed=51 + side)
# the dropped beam at the front-right (front view and main painting), the downpipe hangs below its end
timber("fallen_beam", [[1.85, WP_Y + 0.02, 1.45], [2.98, 2.30, 1.78]], 0.15, 0.15, (0, 1, 0), SW_BEAM, "roof", 1, seed=53)
# battens: across the rafters, some broken (gaps read loosely from the front and rear views)
BATT = {1: [(0.45, [(-3.0, -0.4), (0.25, 1.9)]), (0.95, [(-3.0, 1.9)]), (1.45, [(-2.2, 0.9), (1.3, 1.9)]), (1.95, [(-3.0, -1.2), (-0.5, 1.9)])],
        -1: [(0.45, [(-3.0, 1.9)]), (0.95, [(-3.0, -0.9), (-0.3, 1.9)]), (1.45, [(-3.0, 1.9)]), (1.95, [(-2.6, 0.6), (1.1, 1.9)])]}
bi = 0
for side, rows in BATT.items():
    for sdist, spans in rows:
        for xa, xb in spans:
            xs = np.linspace(xa, xb, 6)
            sl = slope(xs); cosb = 1 / np.sqrt(1 + sl ** 2)
            zz = side * sdist * cosb
            yy = rafter_y(xs, zz) + (RAF_H / 2 + 0.025) * cosb
            zz = zz + side * (RAF_H / 2 + 0.025) * sl * cosb
            timber(f"batten{bi}", np.c_[xs, yy, zz], 0.07, 0.045, (0, 1, side * 0.8), SW_BATTEN, "roof", 1, seed=60 + bi, weight=0.6)
            bi += 1
# left gable frame: tie beam, two posts, two rails
xg = -2.675
timber("tie_beam_left", [[xg, H + 0.09, -1.75], [xg, H + 0.09, 1.75]], 0.2, 0.18, (0, 1, 0), SW_BEAM, "roof", 1, seed=70)
for zp in (-0.2, 0.2):
    timber(f"gable_post{zp:+.1f}", [[xg, H + 0.18, zp], [xg, float(rafter_y(xg, zp)) - 0.04, zp]], 0.12, 0.12, (0, 0, 1), SW_POST, "roof", 1, seed=71 + int(zp * 10))
for yr in (2.93, 3.32):
    half = (ridge(xg) - 0.02 - yr) / slope(xg) - 0.03
    timber(f"gable_rail{yr:.2f}", [[xg, yr, -half], [xg, yr, half]], 0.1, 0.1, (0, 1, 0), SW_BEAM, "roof", 1, seed=int(yr * 10))
# right gable: tie beam either side of the stack
for sgn in (1, -1):
    timber(f"tie_beam_right{sgn:+d}", [[2.675, H + 0.09, sgn * (sz + 0.02)], [2.675, H + 0.09, sgn * 1.75]], 0.2, 0.18, (0, 1, 0),
           SW_BEAM, "roof", 1, seed=80 + sgn)
print(f"roof timbers {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ thatch
# Where there is thatch: straw of the front and rear views (warm tan, clearly redder than blue; the sunlit
# timbers are greyer pink, so they are left out). At the two gable ends the thatch turns away from the
# light and goes lavender: there, for the shape only, lavender counts too.
_rb = FOUR.img[..., 0].astype(int) - FOUR.img[..., 2].astype(int)
straw = FOUR.fg & (hF > 4) & (hF < 42) & (sF > 0.42) & (vF > 0.36) & (_rb > 50)
_ends = np.zeros_like(straw); _ends[:, :165] = True; _ends[:, 1630:] = True
straw |= FOUR.fg & _ends & (hF > 270) & (sF < 0.4) & (vF > 0.28)
# What the thatch is painted with: only clearly straw-coloured pixels of the roof (no pale tips, no
# lavender rim, no lichen on the chimney, no copper pipe, no stones), one pixel in from their edge. Every
# thatch point is painted from copies of his views in which every other pixel is replaced by straw
# (B.OnlyFrom): whatever spot a point lands on, it can only pick up straw.
def straw_paint_mask(pic, h, s, v, rows, cuts):
    """Clearly straw-coloured pixels of the roof, then the dark gaps between their strands (so the straw
    keeps its depth); not the pale tips, the lavender-lit straw, timbers, moss or stone."""
    rb = pic.img[..., 0].astype(int) - pic.img[..., 2].astype(int)
    m = pic.fg & (h > 5) & (h < 30) & (s > 0.42) & (s < 0.8) & (v > 0.36) & (rb > 50)
    keep = np.zeros_like(m); keep[rows[0]:rows[1]] = True
    for r0, r1, c0, c1 in cuts:
        keep[r0:r1, c0:c1] = False
    m &= keep
    lab, n = nd.label(nd.binary_closing(m, iterations=2))
    big = nd.sum(m, lab, range(1, n + 1))
    m &= np.isin(lab, 1 + np.nonzero(big > 1500)[0])            # the thatch itself, not lichen spots
    gaps = nd.binary_closing(m, iterations=3) & keep & pic.fg & (v < 0.36) & (v > 0.10) & ((h < 40) | (h > 345)) & (s > 0.35)
    return nd.binary_erosion(m | gaps, iterations=1)
# front/rear views: not the two chimney stacks and their flared feet, not the downpipe
STRAW4 = B.OnlyFrom(FOUR, straw_paint_mask(FOUR, hF, sF, vF, (60, 440), [(60, 250, 668, 798), (250, 335, 745, 835),
                                                                        (60, 262, 988, 1122), (370, 445, 788, 832)]))
# side views: not the right view's chimney stack, not its downpipe
STRAWS = B.OnlyFrom(SIDE, straw_paint_mask(SIDE, hS, sS, vS, (50, 520), [(50, 345, 1303, 1457), (415, 565, 1055, 1180)]))
# The rakes in his side views: for each picture column, the row where the straw starts and how far down
# it runs (its band, as the thatch is seen end-on).
def rake_band(mask, c0, c1):
    top = np.full(mask.shape[1], np.nan); deep = np.full(mask.shape[1], np.nan)
    for c in range(c0, c1):
        r = np.nonzero(mask[:, c])[0]
        if len(r) > 4:
            top[c] = r[0]; deep[c] = (r < r[0] + 90).sum()
    ok = ~np.isnan(top); cc = np.arange(mask.shape[1])
    top = np.interp(cc, cc[ok], nd.median_filter(top[ok], 9)); deep = np.interp(cc, cc[ok], nd.median_filter(deep[ok], 9))
    return top, np.clip(deep, 18, 80), (cc[ok].min(), cc[ok].max())
BAND_L = rake_band(STRAWS.mask, 40, 780)              # left view: rear rake on the left, front rake on the right
BAND_R = rake_band(STRAWS.mask, 1000, 1745)           # right view: front rake on the left, rear rake on the right
THATCH_T = 0.26
LIFT = RAF_H / 2 + 0.045 + THATCH_T * 0.5             # mid-thatch above the rafter centre line
S_EAVE, KB = 0.62, 1.0                                # how far the fringe reaches past the wall plate; how fast it bends down


XG, KG = 2.85, 4.0                                    # where the straw starts to hang over a gable end; how fast


def thatch_mid(X, s, side):
    """The middle of the thatch layer at X, s metres down the slope from the ridge: on the rafters down to
    the wall plate; past it the fringe bends down, a radian per metre (its tips hang at about 80 degrees).
    At the gable walls the straw bends down over the gable end the same way, faster (4 radians per
    metre: hanging straight down at the very end, 26 cm below the band), so the rakes are edged by a
    hanging fringe whose tufts end at different heights."""
    X = np.asarray(X, float); s = np.asarray(s, float)
    beta = np.arctan(slope(X)); cosb, sinb = np.cos(beta), np.sin(beta)
    sw = WP_Z / cosb
    o = np.clip(s - sw, 0, None)
    zc = np.minimum(s, sw) * cosb
    Y = rafter_y(X, zc) + LIFT * cosb - (cosb - np.cos(beta + KB * o)) / KB
    Z = zc + LIFT * sinb + (np.sin(beta + KB * o) - sinb) / KB
    og = np.clip(np.abs(X) - XG, 0, None)
    Xb = np.sign(X) * (np.minimum(np.abs(X), XG) + np.sin(KG * og) / KG)
    Y = Y - (1 - np.cos(KG * og)) / KG
    return np.stack([Xb, Y, side * Z], -1)


def thatch_frame(X, s, side):
    """Middle point and outward normal of the thatch layer."""
    P = thatch_mid(X, s, side); e = 1e-3
    dX = thatch_mid(X + e, s, side) - thatch_mid(X - e, s, side)
    ds = thatch_mid(X, s + e, side) - thatch_mid(X, s - e, side)
    n = L.normalize(np.cross(ds, dX).reshape(-1, 3)).reshape(P.shape)
    beta = np.arctan(slope(np.asarray(X, float)))
    up = np.stack([np.zeros_like(beta), np.cos(beta), side * np.sin(beta)], -1)
    n = n * np.sign((n * up).sum(-1, keepdims=True) + 1e-9)
    return P, n


def tufts(t, seed, period=0.11, depth=0.15):
    """Irregular tufts along an edge: how much to cut back at each point (0 .. depth metres)."""
    r = np.random.default_rng(seed).random(3) * 6
    a = 0.5 + 0.5 * np.sin(2 * np.pi * t / period + 2.5 * np.sin(2 * np.pi * t / 0.37 + r[0]) + r[1])
    return depth * a ** 1.5 * (0.65 + 0.35 * np.sin(2 * np.pi * t / 0.23 + r[2]))


def thatch_slope(side, view_col, view_row, row_max, name, box):
    """One roof slope's thatch: every point of the slope whose spot in the straight-on view is straw
    becomes thatch. The outline is read on a 1.2 cm grid over (X, distance down the slope)."""
    g = 0.012 * SK
    xs = np.arange(-3.3, 3.25, g); ss = np.arange(-0.05, 2.75, g)      # s: along the slope from the ridge
    Xg, Sg = np.meshgrid(xs, ss)
    Pm, nm_ = thatch_frame(Xg, Sg, side)
    Ptop = Pm + nm_ * THATCH_T / 2
    c, r = view_col(Xg), view_row(Ptop[..., 1])
    ci = np.clip(np.round(c).astype(int), 0, FOUR.W - 1); ri = np.clip(np.round(r).astype(int), 0, FOUR.H - 1)
    inbox = (ci >= box[0]) & (ci < box[1]) & (ri >= box[2]) & (ri < row_max)
    m = straw[ri, ci] & inbox
    sw = WP_Z * np.sqrt(1 + slope(Xg) ** 2)
    # the rakes: his side views draw straw all along both rakes at both ends, from the ridge (or the
    # chimney) down to the eaves, overhanging the gable by about 30 cm; the front and rear views draw the
    # roof's ends shorter at the top. The side views decide here: a band 70 cm wide at each end.
    m |= (np.abs(Xg) > 2.55) & (np.abs(Xg) < 3.25) & (Sg > -0.03)
    m &= ~((np.abs(Ptop[..., 2]) < sz + 0.08) & (Xg > sx0 - 0.08))                   # not inside the chimney
    m &= Sg < sw + S_EAVE + 0.10
    m = nd.binary_closing(m, iterations=2)
    m = nd.binary_opening(m, iterations=1)
    lab, n = nd.label(m); sizes = nd.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, 1 + np.nonzero(sizes > 900 / SK ** 2)[0])
    holes = nd.binary_fill_holes(m) & ~m; hl, hn = nd.label(holes)
    if hn:
        hs = nd.sum(holes, hl, range(1, hn + 1)); m |= np.isin(hl, 1 + np.nonzero(hs < 2500 / SK ** 2)[0])
    if QUICK:
        _cx = np.nonzero(m.any(0))[0]; _l = m[:, :int((-2.6 - xs[0]) / g)].sum(); _r = m[:, int((2.6 - xs[0]) / g):].sum()
        print(f"  {name}: X {xs[_cx[0]]:.2f}..{xs[_cx[-1]]:.2f}; cells past 2.6 m: left {_l}, right {_r}")
    # ragged fringes: the last straw along the eaves and at each gable end is cut back into tufts (about
    # 11 cm apart, large enough for the game model to keep them), so
    # the edge thins to wisps (as his side views draw it) instead of ending in a clean roll
    seed = 20 if side > 0 else 30
    for j in range(m.shape[1]):                                        # eaves: the bottom of each column
        k = np.nonzero(m[:, j])[0]
        if len(k) and ss[k[-1]] > sw[0, j] + 0.15:
            m[:, j] &= ~(ss > ss[k[-1]] - tufts(xs[j], seed))
    for i in range(m.shape[0]):                                        # gable ends: each row's two ends
        k = np.nonzero(m[i])[0]
        if len(k) and xs[k[0]] < -2.75:
            m[i] &= ~(xs < xs[k[0]] + tufts(ss[i], seed + 1, depth=0.22))
        if len(k) and xs[k[-1]] > 2.75:
            m[i] &= ~(xs > xs[k[-1]] - tufts(ss[i], seed + 2, depth=0.22))
    # the slab: full thickness in the body; at the eaves and gable ends it thins in a long wedge to a
    # feather (30-35 cm), so the straw tapers and hangs instead of ending in a thick rolled edge
    def taper(x, y):
        X_ = xs[0] + x * g; s_ = ss[0] - y * g
        sw_ = WP_Z * np.sqrt(1 + slope(X_) ** 2)
        fr = np.maximum(B.smoothstep(2.65, 2.95, np.abs(X_)), B.smoothstep(sw_ - 0.05, sw_ + 0.25, s_))
        return 0.10 + 0.25 * fr, fr
    rng = np.random.default_rng(3 if side > 0 else 4)
    ph = rng.random(4) * 6
    rough = lambda x, y: 0.25 * np.sin(x * 0.21 + ph[0]) * np.sin(y * 0.17 + ph[1]) + 0.15 * np.sin(x * 0.53 + y * 0.31 + ph[2])
    V, F = B.sheet(m, g, THATCH_T / 2, 0.10, step=1.0, rough=rough, taper=taper)
    u = V[:, 0] + xs[0]; sv = ss[0] - V[:, 1]
    z = V[:, 2]
    Pm, nn = thatch_frame(u, sv, side)
    Ptp = Pm + nn * THATCH_T / 2
    col, row = view_col(u), view_row(Ptp[:, 1])
    disp = STRAW4.bump(col, row, F_PPM_Y, [(0.006, 0.05, 0.05), (0.003, 0.012, 0.012)])
    # straw: fine ridges running down the slope (each a few cm apart, wandering a little)
    wander = u + 0.03 * np.sin(sv * 7 + ph[3]) + 0.015 * np.sin(sv * 19)
    disp = disp + 0.012 * (np.sin(wander * 2 * np.pi / 0.035) + 0.6 * np.sin(wander * 2 * np.pi / 0.021 + 1.3)) * (z > 0)
    Vw = Pm + nn * (z + np.sign(z) * np.maximum(disp, -0.3 * np.abs(z)))[:, None]
    F = B.orient(Vw, F, (nn * np.sign(z)[:, None])[F].mean(1))
    tree = cKDTree(Vw)
    zo = z.copy()

    def paint3d(P, N, k=None):
        """The long view projected straight on, 4 cm inside the thatch (so a cut edge copies the straw
        beside it, never the hole it faces). Where the straw of the rake bands (the outer 70 cm at each
        end) faces the end: that end's view, read along its rake. Across the band, the straw from the
        top of his band down to its foot is laid from the bend over the gable to the tips of the
        hanging fringe, so seen from the end the fringe shows his rake."""
        if k is None:
            k = tree.query(P)[1]
        U = u[k]; Nf = nn[k] * np.sign(zo[k] + 1e-9)[:, None]       # the layer's own smooth facing, not the strands'
        Pi = P - N * 0.04
        C_ = STRAW4.colour(view_col(Pi[:, 0]), view_row(Pi[:, 1]))
        for sgn, colf, ppm, (top, deep, (ca, cb)) in ((-1, l_col, 410 / H, BAND_L), (1, s_col, 415 / H, BAND_R)):
            # only where the straw faces the end (the hanging fringe, its cut edges); its top, lying
            # on the slope, keeps the long view's straw like the rest of the slope (from above, the
            # end view's rake laid flat read as a ladder of stripes)
            w = B.smoothstep(2.45, 2.65, sgn * U) * B.smoothstep(0.2, 0.55, np.abs(Nf[:, 0]))
            if not w.any():
                continue
            cc = colf(P[:, 2]); span = cb - ca - 6
            cc = ca + 3 + span * np.abs(np.mod((cc - ca - 3) / span + 1, 2) - 1)            # mirrored past the ends
            t_, d_ = np.interp(cc, np.arange(len(top)), top), np.interp(cc, np.arange(len(deep)), deep)
            dd = np.abs(sgn * U - (XG - 0.02)) * ppm                        # 0 at the bend, the band's foot at the tips
            dd = 2 + (d_ - 5) * np.abs(np.mod(dd / (d_ - 5) + 1, 2) - 1)
            C_ = C_ * (1 - w)[:, None] + STRAWS.colour(cc, t_ + dd) * w[:, None]
        return C_
    C = paint3d(Vw, L.vertex_normals(Vw, F), np.arange(len(Vw)))
    p = add(name, Vw, F, C, "roof", 1, 0.8, budget=2400)          # enough for the tufts to survive
    p.paint3d = lambda P, N: paint3d(P, N)
    return m, xs, ss


_mf = thatch_slope(1, f_col, f_row, 418, "thatch_front", (20, 880, 120))
_mr = thatch_slope(-1, r_col, r_row, 425, "thatch_rear", (915, 1760, 120))
if QUICK:     # check pictures: which pixels of the front and rear views became thatch; what it is painted with
    _o = FOUR.img[100:450, :].copy()
    for (_m, _xs, _ss), _vc, _vr, _sd in ((_mf, f_col, f_row, 1), (_mr, r_col, r_row, -1)):
        _X, _S = np.meshgrid(_xs, _ss)
        _P, _n = thatch_frame(_X[_m], _S[_m], _sd)
        _c = np.round(_vc(_X[_m])).astype(int); _r = np.round(_vr(_P[:, 1] + _n[:, 1] * THATCH_T / 2)).astype(int) - 100
        _k = (_c >= 0) & (_c < _o.shape[1]) & (_r >= 0) & (_r < _o.shape[0])
        _o[_r[_k], _c[_k]] = (_o[_r[_k], _c[_k]] * 0.4 + np.array([0, 255, 0]) * 0.6).astype(np.uint8)
    Image.fromarray(_o).save(os.path.join(WORK, "check_thatch.jpg"), quality=85)
    _s4 = np.clip(STRAW4.pic[60:450], 0, 255).astype(np.uint8); _ss_ = np.clip(STRAWS.pic[40:540], 0, 255).astype(np.uint8)
    for _top, _dp, (_a, _b) in (BAND_L, BAND_R):
        for _c in range(_a, _b, 3):
            for _rw, _col in ((_top[_c], (0, 255, 0)), (_top[_c] + _dp[_c], (255, 255, 0))):
                if 40 <= _rw < 540:
                    _ss_[int(_rw) - 40, _c] = _col
    Image.fromarray(_s4).save(os.path.join(WORK, "check_straw4.jpg"), quality=85)
    Image.fromarray(_ss_).save(os.path.join(WORK, "check_straws.jpg"), quality=85)
print(f"thatch {time.time() - t0:.0f} s, sculpt so far {sum(p.ntri for p in PARTS):,} triangles")

# ------------------------------------------------------------------ the rose mass round the door
# Rose pixels of the front view (red-pink blooms, green leaves) between the window and the barrel,
# not the door, its posts, the barrel or the downpipe; gaps between blooms closed up.
rose_px = FOUR.fg & ((((hF > 300) | (hF < 6)) & (sF > 0.40) & (vF > 0.22)) | ((hF > 55) & (hF < 170) & (sF > 0.25) & (vF > 0.15)))
keep = np.zeros_like(rose_px); keep[268:700, 335:792] = True     # up to the highest bloom (no further up the roof)
keep[396:664, 486:652] = False                      # the door and its posts: nothing grows in the doorway
keep[380:700, 772:880] = False                      # the barrel and downpipe
rose_px &= keep
rose = nd.binary_closing(rose_px, iterations=4) & keep
lab, n = nd.label(rose); sz_ = nd.sum(rose, lab, range(1, n + 1))
rose = np.isin(lab, 1 + np.nonzero(sz_ > 250)[0])
holes = nd.binary_fill_holes(rose) & ~rose; hl, hn = nd.label(holes)
if hn:
    hs = nd.sum(holes, hl, range(1, hn + 1)); rose |= np.isin(hl, 1 + np.nonzero(hs < 400)[0])
# painted from a copy of the front view that holds only blooms and leaves (the stone showing between
# them is replaced by the blooms and leaves next to it), so its sides and gaps are rose and leaf too
ROSES = B.OnlyFrom(FOUR, rose_px & nd.binary_erosion(rose, iterations=1))
# where the mass lies: flat on the wall, up past the eaves to where it meets the roof (the top of the
# thatch, carried straight on past the wall plate), then up the front slope at that height, over the
# thatch and over the bare rafters alike; the corner rounded over 8 cm. It does not follow the thatch
# fringe's hanging curve (from the ends that read as a red hook). (Laid down onto the battens where the
# roof is open, the blooms were cut up by the rafters and stretched where they dropped into the holes.)
_cb = 1 / np.sqrt(1 + slope(0.8) ** 2)
_A = rafter_y(0.8, 0.0) + (LIFT + THATCH_T / 2) * _cb           # the top of the thatch: Y = _A - _k z (a straight slope)
_k = (rafter_y(0.8, 0.0) - rafter_y(0.8, 1.0))
_dz = (LIFT + THATCH_T / 2) * slope(0.8) * _cb
def rose_mid(Y):
    a_, b_ = Z1 + 0.04, (_A - np.asarray(Y, float)) / _k + _dz + 0.03
    return (a_ + b_ - np.sqrt((a_ - b_) ** 2 + 0.08 ** 2)) / 2          # the nearer of the wall and the slope
def place_rose(u, v, z):
    X = X0 + (335 + u * F_PPM_Y - 85) / F_PPM_X
    Y = (695 - 700) / F_PPM_Y + v
    zm = rose_mid(Y)
    dz = (rose_mid(Y + 0.01) - rose_mid(Y - 0.01)) / 0.02
    nrm = L.normalize(np.c_[np.zeros_like(Y), -dz, np.ones_like(Y)])
    zz = np.where(z > 0, z, 0.15 * z)                # a cushion: flat against the wall, rounded in front
    zz = zz * (1 - 0.5 * B.smoothstep(H, H + 0.4, Y))  # half as thick where it lies over the roof
    return np.c_[X, Y, zm] + nrm * zz[:, None]
# a cushion hugging the wall: up to 28 cm thick in the middle, feathering to nothing over its outer 16 cm
board_rose = board("roses", rose, ROSES, (335, 792), (240, 700), F_PPM_Y, 0.28, place_rose, "house", 0,
                   relief=[(0.008, 0.06, 0.035), (0.003, 0.015, 0.008)], g=0.008, edge=0.16)
board_rose.game = (lambda V=board_rose.V, F=board_rose.F: L.simplify(V, F, 2600))
board_rose.paint3d = lambda P, N: ROSES.colour(f_col(P[:, 0]), f_row(P[:, 1]))
print(f"roses {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ props: barrel, tap, blocks, downpipe
bx, bz, by0, bh = BARREL["x"], BARREL["z"], BARREL["y0"], BARREL["h"]
b_row = lambda y: 715 - (np.asarray(y) - by0) * (160 / bh)
brass_rows = ((hS[550:720, 1125:1195] > 18) & (hS[550:720, 1125:1195] < 52) & (sS[550:720, 1125:1195] > 0.42)
              & (vS[550:720, 1125:1195] > 0.42)).mean(1) > 0.45
hoop_y = by0 + (715 - (550 + np.nonzero(brass_rows)[0])) * bh / 160
def barrel_r(y):
    t = (y - by0 - bh / 2) / (bh / 2)
    r = BARREL["r_end"] + (BARREL["r_mid"] - BARREL["r_end"]) * (1 - t ** 2)
    if len(hoop_y):
        d = np.min(np.abs(np.asarray(y)[..., None] - hoop_y[None]), -1)
        r = r + 0.010 * (d < 0.012 * SK + 0.006)
    return r
ys = np.linspace(by0, by0 + bh, int(280 / SK))
rt = np.r_[0.0, barrel_r(ys), BARREL["r_end"] - 0.035, BARREL["r_end"] - 0.035, 0.0]
yt = np.r_[by0, ys, by0 + bh, by0 + bh - 0.04, by0 + bh - 0.04]
def barrel_mesh(rt, yt, nt):
    return L.lathe(rt, yt, None, np.array([bx, 0, bz]), axis=(0, 1, 0), ref=(1, 0, 0), n_theta=nt)
# The barrel is painted from his right view, which sees it best, wrapped all the way round: the staves
# between 50 degrees either side of the middle of that view (where they face it squarely, away from its
# shaded edges) are laid round the barrel again and again, each copy turned the other way, so the
# staves and hoops run on unbroken. In a copy of the view, the tap and the end of the downpipe are first
# covered with the staves and rim beside them (they are made separately).
BARREL_PIC = B.Picture("refs/u3-the-old-stone-house/side-views-left-and-right.png")
clone(BARREL_PIC, (640, 705, 1146, 1194), -44, 0, feather=4)        # the tap <- the staves to its left
clone(BARREL_PIC, (528, 566, 1126, 1176), 46, 0, feather=4)         # the downpipe's end <- the rim to its right
B_CX, WRAP = s_col(bz), np.radians(50)
def barrel_paint(P, N=None):
    top_ = (P[:, 1] > by0 + bh - 0.045) & (np.hypot(P[:, 0] - bx, P[:, 2] - bz) < BARREL["r_end"] - 0.03)
    phi = np.arctan2(P[:, 2] - bz, P[:, 0] - bx)                     # 0 facing +X (the right view)
    phi_w = WRAP * (1 - np.abs(np.mod(phi / WRAP + 1, 4) - 2))      # back and forth over -50..50 degrees
    yy = np.clip(P[:, 1], by0 + 0.01, by0 + bh - 0.01)
    c = B_CX - barrel_r(yy) * RS_PPM * np.sin(phi_w)
    rr = b_row(np.where(top_, by0 + bh - 0.03, yy))
    C_ = BARREL_PIC.colour(np.where(top_, B_CX + (P[:, 2] - bz) * RS_PPM * 0.8, c), rr)
    C_[top_] *= 0.55                                                  # the water inside, darker than the rim
    return C_, BARREL_PIC.bump(c, rr, RS_PPM, [(0.004, 0.03, 0.006)])
V, F = barrel_mesh(rt, yt, int(256 / SK))
C, d = barrel_paint(V)
V = V + L.vertex_normals(V, F) * d[:, None]
ysg = np.r_[by0, np.linspace(by0, by0 + bh, 9)[1:-1], by0 + bh]
bar = add("barrel", V, F, C, "props", 0, 1.3,
    game=lambda: barrel_mesh(np.r_[0.0, [float(BARREL["r_end"] + (BARREL["r_mid"] - BARREL["r_end"]) * (1 - ((y - by0 - bh / 2) / (bh / 2)) ** 2)) for y in ysg],
                                   BARREL["r_end"] - 0.035, BARREL["r_end"] - 0.035, 0.0],
                             np.r_[by0, ysg, by0 + bh, by0 + bh - 0.04, by0 + bh - 0.04], 24))
bar.paint3d = lambda P, N: barrel_paint(P)[0]
# brass tap, toward +X (right view: column 1172, rows 660-695)
tz, ty = 1.14, 0.45
tx = bx + float(barrel_r(np.array([ty]))[0]) - 0.01
tap_path = np.array([[tx, ty, tz], [tx + 0.07, ty, tz], [tx + 0.095, ty - 0.02, tz], [tx + 0.095, ty - 0.07, tz]])
handle = np.array([[tx + 0.045, ty, tz], [tx + 0.045, ty + 0.055, tz]])
for nm, pth, rad in (("tap", tap_path, 0.013), ("tap_handle", handle, 0.008)):
    pth = np.r_[[pth[0] + (pth[1] - pth[0]) * t for t in np.linspace(0, 1, 12)[:-1]]] if len(pth) == 2 else pth
    timber(nm, pth, 2 * rad, 2 * rad, (0, 0, 1), SW_TAP, "props", 0, seed=90, rough=0.0, relief=[], weight=1.5)
for k, zb in enumerate((bz - 0.19, bz + 0.19)):
    timber(f"barrel_block{k}", [[bx - 0.36, by0 / 2, zb], [bx + 0.36, by0 / 2, zb]], 0.36, by0, (0, 1, 0), SW_BLOCK, "props", 0,
           seed=95 + k, rough=0.05, relief=STONE)
# Copper downpipe, a round tube 7 cm across, as his right view draws it: down from under the front eaves
# at the corner, an elbow, a short run along the gable toward the back (to 1.33 m from the middle), an
# elbow, straight down the gable, and a last elbow out into the barrel (the front view puts that elbow
# 17 cm out from the wall). Joint collars where his picture draws them, at the ends of each elbow.
def rounded_path(pts, r, step=0.004):
    pts = np.asarray(pts, float); out = [pts[0]]
    for i in range(1, len(pts) - 1):
        a_, b_, c_ = pts[i - 1], pts[i], pts[i + 1]
        u1 = L.normalize((b_ - a_)[None])[0]; u2 = L.normalize((c_ - b_)[None])[0]
        rr_ = min(r, 0.45 * np.linalg.norm(b_ - a_), 0.45 * np.linalg.norm(c_ - b_))
        p0, p2 = b_ - u1 * rr_, b_ + u2 * rr_
        for t in np.linspace(0, 1, 12):
            out.append((1 - t) ** 2 * p0 + 2 * (1 - t) * t * b_ + t ** 2 * p2)
    out.append(pts[-1]); out = np.array(out)
    seg = np.linalg.norm(np.diff(out, axis=0), axis=1); s0 = np.r_[0, np.cumsum(seg)]
    ss_ = np.arange(0, s0[-1], step)
    return np.c_[[np.interp(ss_, s0, out[:, k]) for k in range(3)]].T, ss_
PX = X1 + 0.05
pipe_pts = [[PX, 2.44, 1.70], [PX, 1.86, 1.70], [PX, 1.84, 1.33], [PX, 1.30, 1.33], [3.06, 1.20, 1.25], [3.12, 1.08, 1.22]]
pipe, pipe_s = rounded_path(pipe_pts, 0.08)
corner_s = []
_acc = 0.0
for i in range(1, len(pipe_pts) - 1):
    _acc += np.linalg.norm(np.subtract(pipe_pts[i], pipe_pts[i - 1]))
    corner_s += [_acc - 0.09, _acc + 0.09]
collar = np.zeros(len(pipe))
for cs in corner_s:
    collar = np.maximum(collar, B.smoothstep(0.022, 0.012, np.abs(pipe_s - cs)))
pipe_r = 0.035 + 0.007 * collar
Vp, Fp = L.tube(pipe, pipe_r, n_around=32)
# painted from his right view's straight run of pipe (column 1141, rows 450-530, 9 px either side of
# its middle): across the tube as that view sees it, along the tube back and forth over that run
kp = cKDTree(pipe).query(Vp)[1]
tang = L.normalize(np.gradient(pipe, axis=0))[kp]
rad = L.normalize(Vp - pipe[kp])
side_dir = L.normalize(np.cross(tang, [1.0, 0, 0]) + 1e-6)
across = np.clip((rad * side_dir).sum(1), -1, 1)
tt = pipe_s[kp] / 0.45
row_p = 450 + 80 * (1 - np.abs((tt % 2) - 1))
Cp = SIDE.colour(1141 - 9 * across, row_p)
Cp[collar[kp] > 0.5] = SIDE.colour(np.full((collar[kp] > 0.5).sum(), 1141.0), np.full((collar[kp] > 0.5).sum(), 466.0))   # a collar's brass
add("downpipe", Vp, Fp, Cp, "props", 0, 1.2, game=lambda: L.tube(pipe[::14], pipe_r[::14], n_around=8))
print(f"barrel and downpipe {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ garden wall (an L round the front-left corner)
# Where it stands comes from the main painting (the front leg runs from the left end of the house toward
# the viewer, about 1 m in front of the house at its left end and 1.7 m at its broken end, by the path);
# the left side view adds the leg along the left gable. Each leg's stones and its stepped top are read
# off the straight-on view that faces it: the front view (columns 40-482) for the front leg, the left view
# (columns 132-700) for the left leg; each is stretched to the leg's length (by 2% and 23%).
GW_T = 0.40
GW_STONE = [(0.012, 0.08, 0.035), (0.004, 0.02, 0.005)]
GW_LEGS = {
    "front": dict(S=(-3.6, 2.5), E=(-0.2, 3.3), pic=FOUR, c=(40, 482), row=f_row, ppm=F_PPM_Y, ends=("b",),
                  prof=([40, 100, 200, 300, 330, 370, 380, 405, 412, 468, 475, 482],
                        [597, 600, 605, 608, 618, 625, 642, 642, 612, 612, 640, 640])),
    "left": dict(S=(-3.6, Z0 - 0.02), E=(-3.6, 2.5), pic=SIDE, c=(132, 700), row=l_row, ppm=LS_PPM, ends=("a",),
                 prof=([132, 220, 225, 460, 520, 525, 575, 580, 628, 632, 700],
                       [622, 622, 640, 642, 648, 662, 662, 680, 680, 636, 636])),
}
for nm, lg in GW_LEGS.items():
    S, E = np.array(lg["S"], float), np.array(lg["E"], float)
    Lg = float(np.linalg.norm(E - S)); u = (E - S) / Lg
    # outward: for the front leg toward +Z (the viewer), for the left leg toward -X
    n = np.array([-u[1], u[0]]) if nm == "left" else np.array([-u[1], u[0]]) * np.sign(u[0])
    if nm == "left":
        n = np.array([-1.0, 0.0])
    c0, c1 = lg["c"]
    col_of = lambda a, c0=c0, c1=c1, Lg=Lg: c0 + np.asarray(a) / Lg * (c1 - c0)
    pa = (np.array(lg["prof"][0], float) - c0) / (c1 - c0) * Lg
    py = (lg["row"](0) - np.array(lg["prof"][1], float)) / (lg["row"](0) - lg["row"](1))
    ytop = lambda a, pa=pa, py=py: np.interp(a, pa, py)
    paint = lambda a, Y, lg=lg, col_of=col_of: paint_src((lg["pic"], col_of(a), lg["row"](Y), lg["ppm"]), GW_STONE)
    outl = np.r_[[[0.0, -0.05], [Lg, -0.05]], np.c_[pa, py][::-1]]
    for side, off, nrm in (("out", 0.0, n), ("in", -GW_T, -n)):
        to3d = lambda P, off=off, S=S, u=u, n=n: np.c_[S[0] + P[:, 0] * u[0] + off * n[0], P[:, 1], S[1] + P[:, 0] * u[1] + off * n[1]]
        # the front leg is seen nearly edge-on from both ends of the house: its game faces keep the stones' relief
        flat(f"gwall_{nm}_{side}", outl, [], to3d, np.array([nrm[0], 0, nrm[1]]),
             lambda P, paint=paint: paint(P[:, 0], P[:, 1]), "props", 0, 0.011, weight=0.9, game_step=0.5,
             game_relief=0.1 if nm == "front" else None)
    # the top: the profile swept across the wall's thickness; its paint is the outer face folded over
    prof = np.c_[pa, py]
    path3 = np.c_[S[0] + prof[:, 0] * u[0], prof[:, 1], S[1] + prof[:, 0] * u[1]]
    inward = -np.array([n[0], 0, n[1]])
    V, F, s, wd = B.grid_strip(path3, inward, GW_T, step=0.011 * SK)
    seg = np.linalg.norm(np.diff(prof, axis=0), axis=1); s0 = np.r_[0, np.cumsum(seg)]
    ea, ey = np.interp(s, s0, prof[:, 0]), np.interp(s, s0, prof[:, 1])
    # the top: the face's top courses folded over at full size, never down into the grass and flowers at
    # its foot (it turns back up 15 cm above the ground) nor past the leg's ends. Where the top steps up
    # or down (a riser), it is painted like an end: the face's stones just behind the step, at their own
    # height, folded round the corner (otherwise the fold runs diagonally across the step: zigzags).
    room = np.maximum(ey - 0.18, 0.05)
    C, d = paint(np.clip(ea, 0.06, Lg - 0.06), ey - 0.03 - room * np.abs(np.mod(wd / room + 1, 2) - 1))
    sd = np.diff(prof, axis=0); sn = L.normalize(np.c_[-sd[:, 1], sd[:, 0]]); sn[sn[:, 1] < 0] *= -1
    k_seg = np.clip(np.searchsorted(s0, s, side="right") - 1, 0, len(sd) - 1)
    up_s, al_s = sn[k_seg, 1], sn[k_seg, 0]          # each point's own segment: how level it is; which way it faces
    Cr, dr = paint(np.clip(ea - np.sign(al_s) * (0.03 + wd), 0.06, Lg - 0.06), np.maximum(ey, 0.12))
    wv = B.smoothstep(0.55, 0.85, up_s)
    C = C * wv[:, None] + Cr * (1 - wv)[:, None]; d = d * wv + dr * (1 - wv)
    tang = np.gradient(prof, axis=0); tn = L.normalize(np.c_[-tang[:, 1], tang[:, 0]])
    tn[tn[:, 1] < 0] *= -1                                       # the top's normal in (along, up), pointing up
    nrm = np.c_[tn[:, 0] * u[0], tn[:, 1], tn[:, 0] * u[1]]
    nrm_v = np.c_[[np.interp(s, s0, nrm[:, k]) for k in range(3)]].T
    F = B.orient(V, F, nrm_v[F].mean(1))
    add(f"gwall_{nm}_top", V + L.normalize(nrm_v) * d[:, None] * 0.7, F, C, "props", 0, 0.7,
        game=lambda path3=path3, inward=inward, nrm=nrm: B.strip2(path3, inward * GW_T, nrm))
    # the visible end (the broken end of the front leg; the back end of the left leg): the face's own
    # stones nearest the end, folded round the corner at full size
    for e in lg["ends"]:
        ae = Lg if e == "b" else 0.0
        back = -1.0 if e == "b" else 1.0                          # toward the wall's own stones
        ye = float(ytop(ae))
        outl_e = [[0.0, -0.05], [GW_T, -0.05], [GW_T, ye], [0.0, ye]]
        P0 = S + ae * u
        to3d = lambda P, P0=P0, n=n: np.c_[P0[0] - P[:, 0] * n[0], P[:, 1], P0[1] - P[:, 0] * n[1]]
        nrm_e = -back * np.array([u[0], 0, u[1]])
        flat(f"gwall_{nm}_end", outl_e, [], to3d, nrm_e,
             lambda P, ae=ae, back=back, paint=paint: paint(ae + back * (0.08 + P[:, 0]), 0.12 + np.abs(P[:, 1] - 0.12)), "props", 0, 0.011, weight=0.6)
GW_FRONT = GW_LEGS["front"]
print(f"garden wall {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ the main painting as a camera
# The main painting seen as an orthographic camera turned 25 degrees toward the chimney end and looking
# 25 degrees down, 177 px per metre, placed so the ground at the door lands on the painted door's foot
# (the painting draws no step: its paving meets the door). Its walls are drawn more like an elevation
# than this camera allows, so it is used only for the ground in front of the house.
def rot34(az, el, roll):
    a, e, r_ = np.radians([-az, el, roll])
    Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(e), -np.sin(e)], [0, np.sin(e), np.cos(e)]])
    Rz = np.array([[np.cos(r_), -np.sin(r_), 0], [np.sin(r_), np.cos(r_), 0], [0, 0, 1]])
    return Rz @ Rx @ Ry
CAM34 = dict(az=25.0, el=25.0, roll=1.5, s=177.0)
R34 = rot34(CAM34["az"], CAM34["el"], CAM34["roll"])
_anchor = np.array([0.925, 0.0, Z1 + 0.05]) @ R34.T
CAM34["ox"] = float(858 - CAM34["s"] * _anchor[0]); CAM34["oy"] = float(775 + CAM34["s"] * _anchor[1])
def proj34(Vw):
    Cc = np.asarray(Vw, float) @ R34.T
    return CAM34["s"] * Cc[:, 0] + CAM34["ox"], -CAM34["s"] * Cc[:, 1] + CAM34["oy"]
VIEW34 = R34.T @ np.array([0, 0, 1.0])                    # from the scene toward the painting's viewer
def obox(S, E, out_n, thick, h):
    """An oriented box along a wall leg (for hiding the ground behind it)."""
    S, E = np.array(S, float), np.array(E, float); u = (E - S) / np.linalg.norm(E - S)
    n = np.array(out_n, float)
    c2 = (S + E) / 2 - n * thick / 2
    ax = np.array([[u[0], 0, u[1]], [0, 1.0, 0], [n[0], 0, n[1]]])
    return np.array([c2[0], h / 2, c2[1]]), ax, np.array([np.linalg.norm(E - S) / 2, h / 2 + 0.1, thick / 2])
_uF = np.subtract(GW_FRONT["E"], GW_FRONT["S"]); _uF = _uF / np.linalg.norm(_uF)
OBOXES = [obox((X0 - 0.12, Z1 + 0.15), (X1 + 0.12, Z1 + 0.15), (0, 1), DEP + 0.3, H),
          obox(GW_FRONT["S"], GW_FRONT["E"], (-_uF[1], _uF[0]), GW_T, 0.8),
          obox((-3.6, Z0 - 0.02), (-3.6, 2.5), (-1, 0), GW_T, 0.8),
          (np.array([BARREL["x"], 0.6, BARREL["z"]]), np.eye(3), np.array([0.42, 0.7, 0.42]))]
def seen34(P3):
    """True where the main painting sees this ground point (nothing of the house stands in front of it)."""
    ok = np.ones(len(P3), bool)
    for c, ax, hx in OBOXES:
        p = (P3 - c) @ ax.T; dv = ax @ VIEW34
        t0_ = np.zeros(len(P3)); t1_ = np.full(len(P3), 1e9)
        for k in range(3):
            if abs(dv[k]) < 1e-9:
                t1_ = np.where(np.abs(p[:, k]) <= hx[k], t1_, -1)
            else:
                ta, tb = (-hx[k] - p[:, k]) / dv[k], (hx[k] - p[:, k]) / dv[k]
                t0_ = np.maximum(t0_, np.minimum(ta, tb)); t1_ = np.minimum(t1_, np.maximum(ta, tb))
        ok &= ~(t1_ >= t0_)
    c, r = proj34(P3)
    ci = np.clip(np.round(c).astype(int), 0, MAIN.W - 1); ri = np.clip(np.round(r).astype(int), 0, MAIN.H - 1)
    ok &= (c > 2) & (c < MAIN.W - 3) & (r > 2) & (r < MAIN.H - 3) & nd.binary_erosion(MAIN.fg, iterations=6)[ri, ci]
    return ok

# ------------------------------------------------------------------ ground patch, flagstones, loose stones
# The ground is painted on a 1 cm plan: where the main painting sees the ground, its own pixels; behind
# the house, the garden wall and the barrel, patches copied from the seen grass (not the path), each a
# different stretch, blended into each other and into the seen part over 30 cm.
GX = (-4.75, 4.75); GZ = (-2.95, 4.45)          # a little past the patch's outline all round
gr = 0.01 * (1.8 if QUICK else 1.0)
gxs = np.arange(GX[0], GX[1], gr); gzs = np.arange(GZ[0], GZ[1], gr)
GXg, GZg = np.meshgrid(gxs, gzs)
P3g = np.c_[GXg.ravel(), np.zeros(GXg.size), GZg.ravel()]
seen_g = nd.binary_opening(seen34(P3g).reshape(GXg.shape), iterations=2)
c_g, r_g = proj34(P3g)
col_g = MAIN.colour(c_g, r_g).reshape(GXg.shape + (3,)).astype(np.float32)
bmp_g = MAIN.bump(c_g, r_g, 177.0, [(0.006, 0.05, 0.02), (0.003, 0.015, 0.004)]).reshape(GXg.shape).astype(np.float32)
# the flagstones of the path, read off the plan of the painting (centre x, z; width, depth in metres; turn)
FLAGS = [(0.74, 2.22, 0.42, 0.37, 4), (1.16, 2.21, 0.46, 0.38, -3), (0.94, 2.65, 0.6, 0.44, 2), (1.88, 2.58, 0.75, 0.5, -6),
         (1.63, 3.13, 0.64, 0.4, 3), (1.74, 3.66, 0.76, 0.52, -2)]
def one_flag(X, Z, f, grow=0.0):
    """Inside one flagstone: a rectangle with 8 cm rounded corners, turned by its angle."""
    fx_, fz_, fw, fd, fa = f
    a = np.radians(fa); dx, dz = X - fx_, Z - fz_
    lx, lz = dx * np.cos(a) + dz * np.sin(a), -dx * np.sin(a) + dz * np.cos(a)
    rr = 0.08
    qx, qz = np.maximum(np.abs(lx) - (fw / 2 - rr), 0), np.maximum(np.abs(lz) - (fd / 2 - rr), 0)
    return np.hypot(qx, qz) < rr + grow
def flag_mask(X, Z, grow=0.0):
    m = np.zeros(X.shape, bool)
    for f in FLAGS:
        m |= one_flag(X, Z, f, grow)
    return m
not_path = ~flag_mask(GXg, GZg, 0.12) & ~((GXg > 0.2) & (GXg < 1.85) & (GZg < Z1 + 0.6))
depth_in = nd.distance_transform_edt(seen_g) * gr
# Grass is copied only from three clean stretches of the painting's ground (read off its plan): right of
# the path (x 2.3..3.4 m, z 1.8..2.85 m), in front of that (x 2.0..2.55, z 2.9..3.4) and in front of the
# garden wall (x -3.3..-1.9, z 3.25..3.75). No path, no fallen stones, no smeared wall.
SRC_RECTS = [(2.3, 3.4, 1.8, 2.85), (2.0, 2.55, 2.9, 3.4), (-3.3, -1.9, 3.25, 3.75)]
src_ok = np.zeros(GXg.shape, bool)
for (xa, xb, za, zb) in SRC_RECTS:
    src_ok |= (GXg > xa) & (GXg < xb) & (GZg > za) & (GZg < zb)
src_ok &= seen_g
depth_src = nd.distance_transform_edt(src_ok) * gr
PR = 0.30                                                    # patch radius
cand = np.argwhere(depth_src > 0.12)
print(f"  ground: {seen_g.mean() * 100:.0f}% of the plan seen in the painting, {len(cand)} places to copy grass from")
rng = np.random.default_rng(11)
acc = np.zeros(GXg.shape + (3,), np.float32); accb = np.zeros(GXg.shape, np.float32); wsum = np.zeros(GXg.shape, np.float32)
k_ = int(PR / gr); dd = np.arange(-k_, k_ + 1)
DI, DJ = np.meshgrid(dd, dd, indexing="ij")
Wp = np.clip(1 - (DI ** 2 + DJ ** 2) / k_ ** 2, 0, 1) ** 2
for zc_ in np.arange(GZ[0], GZ[1] + 0.3, 0.27):
    for xc_ in np.arange(GX[0], GX[1] + 0.3, 0.27):
        ti = int((zc_ + rng.uniform(-0.06, 0.06) - GZ[0]) / gr); tj = int((xc_ + rng.uniform(-0.06, 0.06) - GX[0]) / gr)
        si, sj = cand[rng.integers(len(cand))]
        fi, fj = rng.choice([-1, 1]), rng.choice([-1, 1])            # each copy mirrored at random
        I = ti + DI; J = tj + DJ
        ok = (I >= 0) & (I < GXg.shape[0]) & (J >= 0) & (J < GXg.shape[1])
        SI = np.clip(si + fi * DI, 0, GXg.shape[0] - 1); SJ = np.clip(sj + fj * DJ, 0, GXg.shape[1] - 1)
        w = Wp * src_ok[SI, SJ]
        acc[I[ok], J[ok]] += (w[..., None] * col_g[SI, SJ])[ok]; accb[I[ok], J[ok]] += (w * bmp_g[SI, SJ])[ok]
        wsum[I[ok], J[ok]] += w[ok]
fill_c = acc / np.maximum(wsum, 1e-6)[..., None]; fill_b = accb / np.maximum(wsum, 1e-6)
_gi = nd.distance_transform_edt(wsum < 0.05, return_distances=False, return_indices=True)   # rare gaps: nearest copy
fill_c = fill_c[_gi[0], _gi[1]]; fill_b = fill_b[_gi[0], _gi[1]]
# the painting's own pixels, except toward the rim of the patch: there his painting draws the patch's cut
# edge, which the model's rolled-down edge would show as streaks, so the copied grass takes over
_e = ((np.abs(GXg / 4.35)) ** 4 + (np.abs((GZg - 0.75) / 3.35)) ** 4) ** 0.25
ws = B.smoothstep(0.0, 0.3, depth_in) * (1 - B.smoothstep(0.80, 0.88, _e))
GCOL = col_g * ws[..., None] + fill_c * (1 - ws[..., None])
GBMP = bmp_g * ws + fill_b * (1 - ws)
_dbg = np.clip(GCOL, 0, 255).astype(np.uint8).copy()
_dbg[seen_g ^ nd.binary_erosion(seen_g, iterations=2)] = (0, 255, 255)
_dbg[src_ok ^ nd.binary_erosion(src_ok, iterations=2)] = (255, 255, 0)
Image.fromarray(_dbg).save(os.path.join(WORK, "ground_plan_painted.jpg"), quality=85)
def g_at(X, Z):
    return (X - GX[0]) / gr, (Z - GZ[0]) / gr          # (col, row) in the plan
def ground_h(X, Z):
    """Gentle bumps, and the patch's edge rolling down 16 cm, as the painting's round ground patch does."""
    e = ((np.abs(X / 4.35)) ** 4 + (np.abs((Z - 0.75) / 3.35)) ** 4) ** 0.25
    return 0.015 * np.sin(X * 1.7) * np.sin(Z * 1.3) - 0.16 * B.smoothstep(0.9, 1.0, e)
th_ = np.linspace(0, 2 * np.pi, 160, endpoint=False)
wob = 1 + 0.035 * np.sin(5 * th_ + 1) + 0.025 * np.sin(11 * th_)
g_outl = np.c_[4.35 * np.sign(np.cos(th_)) * np.abs(np.cos(th_)) ** 0.5 * wob,
               0.75 + 3.35 * np.sign(np.sin(th_)) * np.abs(np.sin(th_)) ** 0.5 * wob]
g_hole = [[X0 + 0.02, Z0 + 0.02], [X1 - 0.02, Z0 + 0.02], [X1 - 0.02, Z1 - 0.02], [X0 + 0.02, Z1 - 0.02]]
def ground_paint(P):
    X, Z = P[:, 0], P[:, 1]
    c, r = g_at(X, Z)
    return L.bilinear(GCOL, c, r), L.bilinear(GBMP, c, r) + ground_h(X, Z)
gp = flat("ground", g_outl, [g_hole], lambda P: np.c_[P[:, 0], np.zeros(len(P)), P[:, 1]], np.array([0, 1.0, 0]),
          ground_paint, "ground", 0, 0.018, weight=0.5, game_step=0.3)
def ground_game():
    Pg, Fg = B.face2d(g_outl, [g_hole], 0.3)
    Vg = np.c_[Pg[:, 0], ground_h(Pg[:, 0], Pg[:, 1]), Pg[:, 1]]
    return Vg, B.orient(Vg, Fg, [0, 1, 0])
gp.game = ground_game
# flagstones: thin slabs (5 cm) cut to the stones on the plan, their tops painted from the plan
fg_ = 0.01 * SK
for k, (fx_, fz_, fw, fd, fa) in enumerate(FLAGS):
    R_ = max(fw, fd) / 2 + 0.05
    xs_ = np.arange(fx_ - R_, fx_ + R_, fg_); zs_ = np.arange(fz_ - R_, fz_ + R_, fg_)
    MX, MZ = np.meshgrid(xs_, zs_[::-1])
    m = one_flag(MX + 0.02 * np.sin(MZ * 23 + k), MZ + 0.02 * np.sin(MX * 19 + 2 * k), FLAGS[k])   # edges a little wavy
    Vf, Ff = B.sheet(m, fg_, 0.025, 0.02, step=1.0)
    Xf = xs_[0] + Vf[:, 0]; Zf = zs_[-1] + Vf[:, 1]
    top = Vf[:, 2] > 0
    c, r = g_at(Xf, Zf)
    Cf = L.bilinear(GCOL, c, r)
    Yf = 0.022 + Vf[:, 2] + top * 0.6 * L.bilinear(GBMP, c, r)
    Vw = np.c_[Xf, Yf, Zf]
    Ff = B.orient(Vw, Ff, np.c_[np.zeros(len(Ff)), np.sign(Vf[Ff, 2].mean(1)), np.zeros(len(Ff))])
    fp_ = add(f"flagstone{k}", Vw, Ff, Cf, "ground", 0, 0.9, budget=70)
    fp_.paint3d = lambda P, N: L.bilinear(GCOL, *g_at(P[:, 0], P[:, 2]))
# loose stones from the broken end of the garden wall (the painting shows them by the path): rounded
# blocks, each painted all round from one stone his left view draws whole (its middle 85%; mostly the
# fallen stone at the foot of that wall, the one with the fewest pale highlights), laid on from three
# sides and blended where the sides meet, so no side is a stretched smear
SEEN_STONES = [(551, 742, 22, 14), (490, 658, 26, 13), (551, 742, 22, 14), (196, 637, 22, 15), (551, 742, 22, 14)]
def stone_paint(V0, rad, st):
    """V0: points on a unit rounded block; rad: its half sizes; st: (col, row, half width, half height)
    of a stone in the left view."""
    cS, rS, hw, hh = st
    n = np.abs(L.normalize(V0)) ** 4; n = n / n.sum(1, keepdims=True)
    q = np.clip(V0, -1, 1) * 0.85
    C = 0; D = 0
    for ax, (ua, va, fl) in enumerate(((2, 1, 1), (0, 2, -1), (0, 1, 1))):       # seen from +-X, from above, from +-Z
        c = cS + q[:, ua] * hw * fl; r = rS - q[:, va] * hh
        C = C + SIDE.colour(c, r) * n[:, ax:ax + 1]
        D = D + SIDE.bump(c, r, LS_PPM, GW_STONE) * n[:, ax]
    return C, D
for k, (sx, sz2, rx, ry, rz) in enumerate([(0.55, 3.62, 0.26, 0.18, 0.2), (1.05, 3.70, 0.18, 0.13, 0.15),
                                           (2.78, 3.3, 0.19, 0.13, 0.17), (-0.35, 3.62, 0.2, 0.14, 0.17),
                                           (0.05, 3.95, 0.16, 0.1, 0.13)]):
    Vs, Fs = L.ellipsoid([0, 0, 0], [1, 1, 1], n=int(96 / SK))
    V0 = np.sign(Vs) * np.abs(Vs) ** 0.6                          # rounded, not a cube
    rel = V0 * [rx, ry, rz]
    gy = float(ground_h(np.array([sx]), np.array([sz2]))[0])     # sitting on the ground, also where it rolls down at the rim
    Vs = np.array([sx, ry * 0.8 + gy, sz2]) + rel
    C, d = stone_paint(V0, (rx, ry, rz), SEEN_STONES[k])
    Vs = Vs + L.normalize(rel) * (0.5 * d + 0.010 * np.sin(rel[:, 0] * 25 + k) * np.sin(rel[:, 2] * 21 + 2 * k))[:, None]
    add(f"loose_stone{k}", Vs, Fs, C, "props", 0, 0.8,
        game=lambda c_=[sx, ry * 0.8 + gy, sz2], r_=[rx, ry, rz]: (lambda V, F: (np.array(c_) + np.sign(V) * np.abs(V) ** 0.6 * r_, F))(*L.ellipsoid([0, 0, 0], [1, 1, 1], n=10)))
print(f"ground {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ bake and save
tot = sum(p.ntri for p in PARTS)
print(f"SCULPT {tot:,} triangles in {len(PARTS)} parts ({time.time() - t0:.0f} s)")
os.makedirs(WORK, exist_ok=True)
json.dump({p.name: [p.V.min(0).round(2).tolist(), p.V.max(0).round(2).tolist(), p.node, p.mat, int(p.ntri)] for p in PARTS},
          open(os.path.join(WORK, "parts.json"), "w"), indent=0)
for p in PARTS:
    p.N = L.vertex_normals(p.V, p.F)
mats = []
for mi, mname in enumerate(("outside", "inside")):
    ps = [p for p in PARTS if p.mat == mi]
    print(f"  baking '{mname}': {len(ps)} parts, {sum(p.ntri for p in ps):,} sculpt triangles")
    g = B.bake_building(ps, TEX)
    mats.append(dict(name=mname, g=g, parts=ps, rough=0.9))
NODES = {nm: {p.name for p in PARTS if p.node == nm} for nm in ("house", "roof", "door", "props", "ground")}
HINGE = (DOOR["leaf0"], FLOOR, ZD - 0.03)
os.makedirs(kit.OUTROOT, exist_ok=True)
glb = os.path.join(kit.OUTROOT, NAME + ".glb")
extras = dict(proposal=True, origin="centre of the floor plan at ground level; +Y up; door wall faces +Z; chimney gable toward +X")
size_b, node_tris = B.write_glb_building(glb, TITLE, mats, NODES, pivots={"door": HINGE}, extras=extras)
allV = np.concatenate([m["g"]["V"] for m in mats])
bb0, bb1 = allV.min(0), allV.max(0)
info = dict(id=NAME, name=TITLE, file=NAME + ".glb", sculpt_triangles=int(tot),
            triangles=int(sum(len(m["g"]["F"]) for m in mats)), node_triangles=node_tris, kb=round(size_b / 1024),
            size_m=[round(float(x), 3) for x in bb1 - bb0], bounds_m=[[round(float(x), 3) for x in bb0], [round(float(x), 3) for x in bb1]],
            walls_m=dict(length=LEN, depth=DEP, thickness=T, eaves=H, ridge_ends=RIDGE_END, ridge_middle=RIDGE_MID,
                         chimney_top=STACK["cap"], floor=FLOOR),
            door=dict(hinge_point_m=[round(float(x), 3) for x in HINGE], swing_axis=[0, 1, 0], open_degrees=95,
                      opens="inward: turn the door node by +0 to +95 degrees about its own +Y axis",
                      opening_m=dict(x=[DOOR["x0"], DOOR["x1"]], leaf_x=[DOOR["leaf0"], DOOR["leaf1"]], bottom=FLOOR,
                                     top=DOOR["crown"])),
            inside=dict(floor_rect_m=dict(x=[round(XI0, 3), round(XI1, 3)], z=[round(ZI0, 3), round(ZI1, 3)], y=FLOOR),
                        clear_height_m=round(H - FLOOR, 2),
                        clear_height_note="to the wall plates at the walls; about 3.3 m under the ridge beam; the roof is open"),
            window_glow_point_m=[round((WIN["x0"] + WIN["x1"]) / 2, 3), round((WIN["y0"] + WIN["y1"]) / 2, 3), round(Z1 - 0.08, 3)],
            textures=dict(outside=f"{TEX} px colour JPEG q85, {TEX} px normal map JPEG q80, {TEX} px glow map (window only)",
                          inside=f"{TEX} px colour JPEG q85, {TEX} px normal map JPEG q80"),
            cam34=CAM34, seconds=round(time.time() - t0))
os.makedirs(kit.STATS, exist_ok=True)
json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
for m in mats:
    Image.fromarray(m["g"]["color"]).save(os.path.join(WORK, f"tex_{m['name']}.jpg"), quality=88)
    if m["g"].get("emissive") is not None:
        Image.fromarray(m["g"]["emissive"]).save(os.path.join(WORK, f"tex_{m['name']}_glow.jpg"), quality=88)
print(json.dumps({k: v for k, v in info.items() if k != "cam34"}, indent=1))
