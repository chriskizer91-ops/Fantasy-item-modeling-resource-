"""U4 The Castle Gatehouse: sculpt, paint, bake. The third building: two round towers, a gate block with a
vaulted passage you walk through, a portcullis, a banner, and two stubs of ruined curtain wall.

HOW HIS PICTURES WERE READ (all in collections/altar-pieces-and-places/art/; the background is dark plum)

  exterior-four-views.png   FRONT (top left), REAR (top right), LEFT SIDE and RIGHT SIDE (bottom row; the same
                            pixels as side-views-left-and-right.png, which is the one read for the sides).
                            Each view has its own ruler (his views are not drawn to one scale):
                              FRONT  column = 475 + 50 x, row = 665 - 50 y   (the arch's clear opening, columns
                                     375 to 575, is the passage's 4.0 m width: 50 pixels a metre)
                              REAR   column = 1293 - 50 x, row = 665 - 50 y  (the towers' middles line up with
                                     the FRONT view's, mirrored)
                              LEFT   column = 503.5 + 72.3 z, row = 770 - 72.3 y   (side file; the banner
                                     tower's middle is column 503.5, its merlon tops row 35 = 10.16 m)
                              RIGHT  column = 1264.5 - 72.3 z, row = 770 - 72.3 y  (the broken tower's middle)
                            On each tower the four views' courses are pinned to the same heights (the ground, the
                            moss-topped base ledge, the string course, the corbels under the top ring, the ring's
                            top, the merlon tops), so the stone courses run level all the way round: the side views
                            draw the base ledge higher (1.8 m) than the FRONT view (1.1 m); the FRONT view decides.
                            Each view paints the part of a tower that faces it (50 degrees each side of the FRONT
                            and REAR views' middles, 40 each side of a side view's), blended over 10 degrees, its
                            colours evened out toward the others' at each height. The part of each tower that turns
                            toward the gate block (no view shows it straight on) copies the side view's stone at the
                            same height, mirrored. A point at angle p (from +Z toward +X) on a tower of radius R is
                            at column  middle + k R sin p  (FRONT),  middle - k R sin p  (REAR),  middle + k R cos p
                            (LEFT),  middle - k R cos p  (RIGHT), k being that view's pixels a metre for that tower.
  u4-out-the-castle-gatehouse.png   the main painting, from the front-left a little above: the "same angle" check,
                            and the grass, moss, loose blocks, foxgloves and the road's paving at the foot.
  gate-passage-interior-four-walls.png   FRONT·ENTRY, LEFT, BACK, RIGHT: the passage's walls from inside. LEFT and
                            RIGHT are near-flat elevations of the side walls: they paint the side walls (98 pixels
                            a metre, floor row 430 / 943, the stone keeping its own shape), the corbels and the
                            ribs; their windows are where the model's slit windows are. FRONT·ENTRY and BACK show
                            the end arches on their clustered columns.
  gate-passage-empty-interior.png   the passage in perspective: paints the paving (un-perspectived with a warp fitted
                            to the foot of the walls) and shows the vault: transverse ribs on corbels, a ridge rib
                            with carved bosses where the ribs cross it.
  Not modelled: the great hall pictures and u4-in-the-castle-gatehouse.png (a separate building), objects/, and the
  night sky, moon, courtyard and far castle seen out of the BACK views (a model has no sky).

  Where pictures disagree, the OUTSIDE four views decide the shape and the passage is painted to fit (see the
  notes at each part). The main ones:
    - the passage pictures are drawn at their own scale: they are fitted to the passage the outside views make (4.0 m
      wide, 3.8 m long face to face, its pointed vault 5.9 m up, one slit window in each side wall); his passage walls
      are drawn longer (six corbels each) than the gate block his outside views draw, so only their middle stretch
      is used and the vault has three ribs between its end arches;
    - his side views draw the base ledge higher (1.8 m) than the FRONT and REAR views (1.1 m): the FRONT view decides;
    - the wall stubs reach further back in the side views than in the FRONT view: each is one straight wall turned so
      it reaches about as far as both draw it (and clear of the towers' slit windows);
    - the REAR view's opening is narrower (3.0 m) than the passage: the rear wall closes the passage's corners.
  The parts drawn on the walls that the model makes for itself (the banner and its pole, the crest, the rear
  brackets, the slit windows) are taken out of the wall copies and replaced by the stone next to them; every
  material is painted from a copy of his picture that holds that material alone (stone, ivy and wisteria as relief
  on the walls, gold, cloth, iron and bronze, grass, foxgloves, fallen blocks).

  SIZE (PROPOSAL; Christopher, Dec 9 2026: rooms should be roomier than drawn, doors person-sized): the passage is
  4.0 m wide between its walls (a castle gate a cart could use) and that sets the scale of the FRONT and REAR views
  (50 pixels a metre). The towers keep his drawn size at that scale: the banner tower is 4.1 m across (4.7 m over
  its top ring), the broken one 3.7 m (4.3 m); the banner tower's merlons are about 10.2 m up, the broken tower's
  highest stub 10.3 m. The built front (towers and wall stubs) is about 18 m wide. The gate block sits between the
  towers, no deeper than they are (his pictures): the passage is 3.8 m long from the front face to the rear face, the
  banner tower's round front 0.15 m forward of the arch's face and the broken tower's level with it (their flared
  bases further). Its front wall is 0.75 m thick (three moulded orders and the portcullis slot), its rear wall 0.6 m;
  the vaulted stretch between them is 2.45 m. The walls of the wall stubs are 0.8 m thick, every parapet and merlon
  0.45 m.

  The front arch is 4.0 m wide above its capitals (2.85 m up; 3.2 m between the clustered columns at the foot) and
  5.62 m to its crown; the rear arch 3.0 m wide, 4.75 m to its crown; the portcullis's spike tips 2.86 m up.

  Run       python3 u4_castle_gatehouse.py  (about 5 minutes; SK=2.0, about 2.6 million sculpt triangles). QUICK=1
            for a fast low-detail try, U4_PREVIEW=1 to write it to /home/claude/work/ruins01/u4/preview/ instead.
  Nodes     house (towers, gate block, arches, passage, vault, wall stubs, crest, rear brackets), portcullis (its own
            node, origin at the top middle of the lattice, so a game can slide it up and down on Y), banner (the
            cloth, origin on its pole, so it can sway), props (the pole and its brackets, loose blocks), ground
            (the grassy base, the paved road, rubble, foxgloves outside).
  Origin    the middle of the gate passage's floor plan at ground level; +Y up; the front (crest and banner) faces
            +Z; the banner tower is toward -X (on your left as you face the front from outside).
  Textures  six sets: passage (its walls, floor, vault, ribs, corbels, columns; 4096 px), gate (the gate block's
            faces, the arches and their columns, the crest, the parapets; 4096), towers_low (towers and wall stubs up
            to 4.5 m; 4096), towers_high (above that, seen from 5 m and more below; 2048), props (portcullis, banner,
            pole, blocks; 2048), ground (grass, road, foxgloves, rubble; 4096). Colour JPEG q85, normal maps at most
            2048 px q80; glow maps where his pictures glow (the warm slit windows, the passage walls' warm light).
"""
import os, sys, time, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, lib17 as L, bld as B
from cutout import save_cutout

NAME, TITLE = "u4-the-castle-gatehouse", "The Castle Gatehouse"
QUICK = os.environ.get("QUICK") == "1"
SK = 2.6 if QUICK else float(os.environ.get("SK", "2.0"))   # sculpt spacing multiplier (2.0: about 2.6 million triangles)
TEX_BIG = int(os.environ.get("TEX", "1024" if QUICK else "4096"))
TEX_SMALL = TEX_BIG // 2
# U4_PREVIEW=1: write the GLB and the numbers to /home/claude/work/ruins01/u4/preview/ (not the models folder)
PREVIEW = os.environ.get("U4_PREVIEW") == "1"
if PREVIEW:
    kit.OUTROOT = kit.STATS = "/home/claude/work/ruins01/u4/preview"
WORK = "/home/claude/work/ruins01"
U4 = os.path.join(WORK, "u4")
os.makedirs(U4, exist_ok=True)
t0 = time.time()
D2R = np.pi / 180
hsv, poly_mask, h01, tri, densify = B.hsv, B.poly_mask, B.h01, B.tri, B.densify


def wrap180(d):
    return (np.asarray(d, float) + 180) % 360 - 180


def round_corners(P, r=0.05, n=4, min_turn=25.0):
    """A polyline with each sharp corner (turning more than min_turn degrees) replaced by a short curve of about
    radius r: the merlons' and broken tops' edges are worn round like his, not knife-sharp."""
    P = np.asarray(P, float); out = [P[0]]
    for i in range(1, len(P) - 1):
        a, v, b = P[i - 1], P[i], P[i + 1]
        la, lb = np.linalg.norm(a - v), np.linalg.norm(b - v)
        if la < 1e-9 or lb < 1e-9:
            continue
        u1, u2 = (a - v) / la, (b - v) / lb
        turn = 180.0 - np.degrees(np.arccos(np.clip(u1 @ u2, -1, 1)))
        if turn < min_turn:
            out.append(v); continue
        rr = min(r, 0.45 * la, 0.45 * lb)
        p1, p2 = v + u1 * rr, v + u2 * rr
        for t in np.linspace(0, 1, n):
            out.append((1 - t) ** 2 * p1 + 2 * (1 - t) * t * v + t ** 2 * p2)
    out.append(P[-1])
    return np.array(out)


# ------------------------------------------------------------------ size and layout (PROPOSAL)
PW = 2.0                       # half the passage's width (the front arch's clear opening, 4.0 m)
ZF, ZR = 1.9, -1.9             # the gate block's front and rear faces: it sits between the towers, no deeper than they are
ZFI, ZRI = 1.15, -1.3          # where the front (0.75 m thick) and rear (0.6 m) walls end inside: the vault runs between
ZPORT = 1.25                   # the portcullis's plane (in a slot in the front arch's soffit, 0.65 m behind its face)
BX0, BX1 = -2.8, 2.75          # the gate block's sides
WALK_Y = 6.8                   # the walkway on top of the gate block, behind the parapets
PAR_T = 0.45                   # parapet thickness (the merlons are solid blocks this thick)
FRONT_ARCH = dict(half=PW, spring=2.85, crown=5.62)       # clear opening above the capitals (FRONT view)
REAR_ARCH = dict(half=1.5, spring=2.9, crown=4.75)        # clear opening (REAR view: columns 1222 to 1370, crown row 427)
VAULT = dict(half=PW, spring=3.0, crown=5.9)              # the passage's pointed barrel vault
SLIT_PASS = dict(z=-0.05, y0=1.5, y1=2.85, w=0.26)        # one slit window in each side wall (a recess), mid-passage

TOWERS = {
    # middle x, body radius, base ledge, string course, corbels' foot, ring foot, ring top, top, roof / rubble floor
    "banner": dict(cx=-4.65, R=2.05, ledge=1.1, string=5.05, corbel=7.85, ring0=8.15, ring1=9.2, top=10.2, floor=8.2,
                   side="left"),
    "broken": dict(cx=4.25, R=1.85, ledge=1.1, string=5.05, corbel=7.6, ring0=7.8, ring1=8.6, top=10.45, floor=7.5,
                   side="right"),
}
OVER = 0.30                    # the top ring stands this far out over the corbels
PARA = 0.45                    # the top ring's parapet is this thick
for _k, _t in TOWERS.items():
    _t["name"] = _k
    # where the gate block (its side at BX0 / BX1) hides the tower below the walkway: angles (deg) from +Z to +X
    _s = (BX0 - _t["cx"]) / _t["R"] if _k == "banner" else (BX1 - _t["cx"]) / _t["R"]
    _a = np.degrees(np.arcsin(np.clip(_s, -1, 1)))
    _t["hide"] = (_a, 180 - _a) if _k == "banner" else (-180 - _a, _a)     # banner: 64.5..115.5; broken: -125.8..-54.2
    _t["seam"] = _t["hide"][1] if _k == "banner" else _t["hide"][1]        # where its round wall is cut open (hidden)
    _t["R0"] = _t["R"]


def R_body(T, y):
    """The tower's round wall: battered out at the foot below the moss-topped ledge (his flared bases)."""
    y = np.asarray(y, float)
    led = 0.07 * B.smoothstep(T["ledge"] + 0.03, T["ledge"] - 0.03, y)
    bat = 0.28 * B.smoothstep(T["ledge"] - 0.12, -0.3, y) ** 1.1
    return T["R"] + led + bat


def R_ring(T, y):
    return T["R"] + OVER + 0.0 * np.asarray(y, float)


def R_inner(T, y):
    return T["R"] + OVER - PARA + 0.0 * np.asarray(y, float)


# ------------------------------------------------------------------ pictures and rulers
REF = "refs/u4-the-castle-gatehouse/"
FOUR = B.Picture(REF + "exterior-four-views.png")
SIDE = B.Picture(REF + "side-views-left-and-right.png")
PASS = B.Picture(REF + "gate-passage-interior-four-walls.png", mask=False)
PASSE = B.Picture(REF + "gate-passage-empty-interior.png", mask=False)
MAIN = B.Picture("u4-out-the-castle-gatehouse.png")
print(f"pictures loaded {time.time() - t0:.0f} s")
if not PREVIEW and not QUICK:
    save_cutout("u4-front", FOUR.img[100:700, 60:900], FOUR.fg[100:700, 60:900])
    save_cutout("u4-rear", FOUR.img[100:700, 880:1774], FOUR.fg[100:700, 880:1774])
    save_cutout("u4-left", SIDE.img[0:860, 0:880], SIDE.fg[0:860, 0:880])
    save_cutout("u4-right", SIDE.img[0:860, 880:1774], SIDE.fg[0:860, 880:1774])
    save_cutout("u4-main-three-quarter", MAIN.img, MAIN.fg)


def front_cr(x, y):
    return 475.0 + 50.0 * np.asarray(x, float), 665.0 - 50.0 * np.asarray(y, float)


def rear_cr(x, y):
    return 1293.0 - 50.0 * np.asarray(x, float), 665.0 - 50.0 * np.asarray(y, float)


def left_cr(z, y):
    return 503.5 + 72.3 * np.asarray(z, float), 770.0 - 72.3 * np.asarray(y, float)


def right_cr(z, y):
    return 1264.5 - 72.3 * np.asarray(z, float), 770.0 - 72.3 * np.asarray(y, float)


_fh, _fs, _fv = hsv(FOUR.img)
_sh, _ss, _sv = hsv(SIDE.img)


def leafy(h, s, v):
    """Leaves and flowers rather than stone: olive ivy and moss, lilac wisteria and foxgloves (his stone is a pink-lilac,
    hue 320 to 355, so a hue below 302 is never stone)."""
    olive = (h >= 38) & (h < 150) & (s > 0.35) & (v > 0.15)
    lilac = (h > 250) & (h <= 302) & (s > 0.22) & (v > 0.42)
    return olive | lilac


# ---- the banner and its pole (FRONT view): drawn in front of the banner tower. The outline is traced from the
# FRONT view at three times size: a plum cloth with a gold border and fleur-de-lis, ending in a V, with pale worn
# cloth below the V torn into tails, with gaps between them where the tower shows through.
BANNER_POLY = [(180, 311), (266, 311), (267, 360), (267, 478), (265, 490), (262, 503), (259, 515), (256, 526),
               (253, 516), (251, 503), (249, 490), (246, 500), (244, 512), (242, 525), (240, 537), (237, 527),
               (235, 515), (232, 505), (230, 520), (228, 537), (226, 553), (224, 572), (221, 560), (219, 543),
               (217, 527), (215, 512), (213, 498), (212, 482), (210, 492), (208, 506), (205, 521), (202, 512),
               (200, 503), (197, 494), (194, 503), (191, 511), (188, 503), (186, 494), (183, 489), (181, 478),
               (180, 440)]
BANNER_HOLES = [[(190, 412), (197, 412), (198, 427), (196, 440), (190, 438)]]
POLE_PIC = dict(c0=157.0, c1=296.0, row=302.5, half=7.0)       # the bronze pole (FRONT view), finials included
BANNER_M = poly_mask(FOUR.fg.shape, [BANNER_POLY]) & ~poly_mask(FOUR.fg.shape, BANNER_HOLES)
_cloth = (((_fh > 295) | (_fh < 12)) & (_fs > 0.42) & (_fv > 0.18)) | ((_fh > 12) & (_fh < 58) & (_fs > 0.42) & (_fv > 0.40)) \
    | ((_fv > 0.62) & (_fs < 0.38) & ((_fh > 290) | (_fh < 25)))
CLOTH = B.OnlyFrom(FOUR, BANNER_M & _cloth & FOUR.fg, period=(9, 7), reach=120)     # cloth only: no stone at its edges

# ---- the crest (FRONT view): gold scrollwork, a crescent moon over a plum heart, above the arch
_cb = poly_mask(FOUR.fg.shape, [[(448, 272), (515, 272), (515, 338), (448, 338)]])
_hp = poly_mask(FOUR.fg.shape, [[(455, 328), (505, 328), (505, 385), (455, 385)]])
_crest = ((_fh > 12) & (_fh < 47) & (_fs > 0.38) & (_fv > 0.36)) | (((_fh > 320) | (_fh < 12)) & (_fs > 0.40) & (_fv > 0.20) & _hp) \
    | (_cb & (_fh > 15) & (_fh < 62) & (_fv > 0.48) & (_fs > 0.12))
_crest &= poly_mask(FOUR.fg.shape, [[(360, 270), (605, 270), (605, 395), (360, 395)]])
_crest = nd.binary_opening(nd.binary_closing(_crest, iterations=2), iterations=1)
_lab, _n = nd.label(_crest)
CREST_M = nd.binary_fill_holes(_lab == (np.argmax(nd.sum(_crest, _lab, range(1, _n + 1))) + 1))
print(f"crest: {CREST_M.sum()} pixels, banner: {BANNER_M.sum()} pixels")


# ------------------------------------------------------------------ the towers' views
# Slit windows (angle from +Z toward +X, bottom, top), read in each view at three times size. They are recesses
# 0.25 m deep (the towers have no doors and cannot be entered: closed shells), their backs dark with a warm glow
# at the foot (the colours of his slits' insides).
SLITS = {"banner": [(-53, 5.0, 7.0), (-92, 5.0, 7.0), (-140, 5.0, 7.0), (31, 2.0, 3.9), (-92, 2.0, 3.9), (-159, 2.0, 3.9)],
         "broken": [(13, 5.75, 7.35), (51, 5.4, 7.2), (90, 5.4, 7.2), (131, 5.4, 7.2), (172, 5.4, 7.2),
                    (13, 1.8, 3.8), (90, 1.8, 3.8), (172, 1.8, 3.8)]}
SLIT_W, SLIT_D = 0.30, 0.25
# each view of each tower: picture, middle column, pixels a metre (his drawn radius / the model's), how a column
# follows the angle, the angle it looks from, how far round it paints, and its rows pinned to the model's heights
_BAN_Y = [0.0, 1.1, 5.05, 7.85, 9.2, 10.2]
_BRK_Y = [0.0, 1.1, 5.05, 7.6, 8.6, 10.45]
TVIEWS = {
    "banner": [dict(n="front", pic=FOUR, cx=240.0, k=98 / 2.05, mode="front", a=0.0, half=50.0,
                    rows=B.pwl(_BAN_Y, [665, 610, 412.5, 272.5, 205, 155])),
               dict(n="left", pic=SIDE, cx=503.5, k=150.5 / 2.05, mode="left", a=-90.0, half=40.0,
                    rows=B.pwl(_BAN_Y, [770, 630, 392, 190, 100, 35])),
               dict(n="rear", pic=FOUR, cx=1525.5, k=100 / 2.05, mode="rear", a=180.0, half=50.0,
                    rows=B.pwl(_BAN_Y, [665, 610, 412.5, 272.5, 205, 155])),
               dict(n="left_m", pic=SIDE, cx=503.5, k=150.5 / 2.05, mode="left", a=90.0, half=40.0, mirror=True,
                    rows=B.pwl(_BAN_Y, [770, 630, 392, 190, 100, 35]))],
    "broken": [dict(n="front", pic=FOUR, cx=687.0, k=85 / 1.85, mode="front", a=0.0, half=50.0,
                    rows=B.pwl(_BRK_Y, [665, 610, 412.5, 285, 235, 142])),
               dict(n="right", pic=SIDE, cx=1264.5, k=143.5 / 1.85, mode="right", a=90.0, half=40.0,
                    rows=B.pwl(_BRK_Y, [770, 640, 397, 215, 140, 25])),
               dict(n="rear", pic=FOUR, cx=1080.5, k=90.5 / 1.85, mode="rear", a=180.0, half=50.0,
                    rows=B.pwl(_BRK_Y, [665, 610, 412.5, 285, 235, 142])),
               dict(n="right_m", pic=SIDE, cx=1264.5, k=143.5 / 1.85, mode="right", a=-90.0, half=40.0, mirror=True,
                    rows=B.pwl(_BRK_Y, [770, 640, 397, 215, 140, 25]))]}


def view_col(v, phi, R):
    s = np.sin(phi * D2R); c = np.cos(phi * D2R)
    return v["cx"] + v["k"] * R * {"front": s, "rear": -s, "left": c, "right": -c}[v["mode"]]


def view_weight(v, phi):
    return 1 - B.smoothstep(v["half"] - 5, v["half"] + 5, np.abs(wrap180(phi - v["a"])))


def slit_boxes(tname, vn):
    """Each slit's box in a view (to fill it with the wall next to it in the wall copy)."""
    T = TOWERS[tname]; out = []
    v = [w for w in TVIEWS[tname] if w["n"] == vn][0]
    for phi, y0, y1 in SLITS[tname]:
        d = wrap180(phi - v["a"])
        if abs(d) > 80:
            continue
        c = view_col(v, phi, T["R"]); hw = (0.13 * abs(np.cos(d * D2R)) + 0.02) * v["k"] + 2
        r0, r1 = v["rows"](y1 + 0.06), v["rows"](y0 - 0.04)
        out.append([(c - hw, r0), (c + hw, r0), (c + hw, r1), (c - hw, r1)])
    return out


# Wall copies (never his files): in each picture the things drawn on the towers that the model makes for itself are
# replaced by the wall next to them: the banner and its pole, the slit windows (recesses with their own glass).
_tow_four = poly_mask(FOUR.fg.shape, [[(130, 120), (365, 120), (365, 680), (130, 680)], [(585, 120), (800, 120), (800, 680), (585, 680)],
                                      [(960, 120), (1190, 120), (1190, 680), (960, 680)], [(1400, 120), (1650, 120), (1650, 680), (1400, 680)]])
_rep_four = BANNER_M | poly_mask(FOUR.fg.shape, [[(POLE_PIC["c0"] - 4, POLE_PIC["row"] - 12), (POLE_PIC["c1"] + 4, POLE_PIC["row"] - 12),
                                                  (POLE_PIC["c1"] + 4, POLE_PIC["row"] + 12), (POLE_PIC["c0"] - 4, POLE_PIC["row"] + 12)]])
_rep_four |= poly_mask(FOUR.fg.shape, sum([slit_boxes(t, vn) for t, vn in (("banner", "front"), ("banner", "rear"),
                                                                             ("broken", "front"), ("broken", "rear"))], []))
# the REAR view draws the banner tower's lower back slit 6 degrees further round (columns 1554-1588, rows 466-566)
# than the model has it (moved clear of the wall stub's end): its drawn frame and pane are replaced too
_rep_four |= poly_mask(FOUR.fg.shape, [[(1554, 466), (1588, 466), (1588, 566), (1554, 566)]])
_rep_side = poly_mask(SIDE.fg.shape, sum([slit_boxes(t, vn) for t, vn in (("banner", "left"), ("broken", "right"))], []))
def fill_copy(pic, keep, repl, src_ok, period=(37, 29)):
    """A copy of a picture (never his file) where the pixels `repl` are replaced, by plain shifts along the row or
    column, with pixels from `src_ok` only (plain stone: no ivy streaks copied into the gap); elsewhere it is his
    picture as it is (inside `keep`)."""
    a = B.OnlyFrom(pic, keep & ~repl, period=period)
    s_ = B.OnlyFrom(pic, keep & ~repl & src_ok, period=period)
    a.pic = np.where(repl[..., None], s_.pic, a.pic).astype(np.float32)
    a.lum = (a.pic @ np.array([0.3, 0.55, 0.15], np.float32)) / 255
    a._rel = {}
    return a


_stone_four = ~nd.binary_dilation(leafy(_fh, _fs, _fv), iterations=3) & (_fv > 0.12)
_stone_side = ~nd.binary_dilation(leafy(_sh, _ss, _sv), iterations=3) & (_sv > 0.12)
TW_FOUR = fill_copy(FOUR, FOUR.fg & _tow_four, nd.binary_dilation(_rep_four, iterations=3), _stone_four)
TW_SIDE = fill_copy(SIDE, SIDE.fg, nd.binary_dilation(_rep_side, iterations=3), _stone_side)
LEAF_FOUR = np.clip(nd.gaussian_filter(leafy(_fh, _fs, _fv).astype(np.float32), 3.0) * 1.6, 0, 1) * FOUR.fg
LEAF_FOUR *= ~nd.binary_dilation(BANNER_M | CREST_M, iterations=4)        # gold and plum cloth are not leaves
LEAF_SIDE = np.clip(nd.gaussian_filter(leafy(_sh, _ss, _sv).astype(np.float32), 3.0) * 1.6, 0, 1) * SIDE.fg
for _t in TVIEWS.values():
    for v in _t:
        v["W"] = TW_FOUR if v["pic"] is FOUR else TW_SIDE
        v["leaf"] = LEAF_FOUR if v["pic"] is FOUR else LEAF_SIDE
STONE = [(0.015, 0.12, 0.028), (0.005, 0.025, 0.005)]       # stone relief from his light and dark: (small, big, amount) m
# his slit windows' insides (FRONT and REAR views): the dark of the opening and the warm light low in the warm ones
_slit_in = poly_mask(FOUR.fg.shape, sum([slit_boxes(t, vn) for t, vn in (("banner", "front"), ("banner", "rear"),
                                                                           ("broken", "front"), ("broken", "rear"))], []))
_slit_in = nd.binary_erosion(_slit_in, iterations=3) & FOUR.fg
SLIT_DARK = np.median(FOUR.pic[_slit_in & (_fv < 0.22)], 0)
SLIT_WARM = np.median(FOUR.pic[_slit_in & (_fh > 12) & (_fh < 55) & (_fv > 0.45) & (_fs > 0.35)], 0)
print("  slit insides: dark", SLIT_DARK.round(), "warm", SLIT_WARM.round())


def _level(tname):
    """Each view's average colour at each height is moved most of the way toward the average of the views."""
    T = TOWERS[tname]; ys = np.arange(-0.3, T["top"] + 0.4, 0.1); means = {}
    for v in TVIEWS[tname]:
        if v.get("mirror"):
            continue
        ph = np.arange(v["a"] - v["half"] + 5, v["a"] + v["half"] - 4, 1.5)
        P_, Y_ = np.meshgrid(ph, ys, indexing="ij")
        R_ = np.where(Y_ > T["ring0"], T["R"] + OVER, R_body(T, Y_))
        c = view_col(v, P_, R_); r = v["rows"](Y_)
        C = v["W"].colour(c.ravel(), r.ravel()).reshape(len(ph), len(ys), 3)
        ok = L.bilinear(v["leaf"], c.ravel(), r.ravel()).reshape(P_.shape) < 0.25
        m = np.full((len(ys), 3), np.nan)
        for j in range(len(ys)):
            if ok[:, j].sum() > 5:
                m[j] = np.median(C[ok[:, j], j], 0)
        good = ~np.isnan(m[:, 0])
        for ch in range(3):
            m[:, ch] = np.interp(np.arange(len(ys)), np.nonzero(good)[0], m[good, ch])
        means[v["n"]] = nd.gaussian_filter1d(m, 5, axis=0)
    target = np.mean(list(means.values()), 0)
    for v in TVIEWS[tname]:
        base = v["n"].replace("_m", "")
        v["lev"] = (ys, 0.8 * (target - means[base]))
for _k in TOWERS:
    _level(_k)


def string_bump(T, y):
    """The string course round each tower: a rounded band 7 cm proud, 0.2 m tall."""
    y = np.asarray(y, float); s = T["string"]
    return 0.07 * B.smoothstep(s - 0.11, s - 0.06, y) * B.smoothstep(s + 0.11, s + 0.06, y)


def tower_paint_fn(tname, Rfn, bump_fn=None):
    """The outside of a tower's round wall at face coordinates Q (u = angle x R0, v = height) -> colour, height."""
    T = TOWERS[tname]
    def paint(Q, colour=True):
        phi = Q[:, 0] / T["R0"] / D2R; y = Q[:, 1]; R = Rfn(T, y)
        n = len(Q); C = np.zeros((n, 3)); h = np.zeros(n); leaf = np.zeros(n); ws = np.zeros(n)
        for v in TVIEWS[tname]:
            w = view_weight(v, phi); s = w > 1e-4
            if not s.any():
                continue
            ph = -phi[s] if v.get("mirror") else phi[s]
            c = view_col(v, ph, R[s]); r = v["rows"](np.where(y[s] < 0.5, 1.0 - y[s], y[s]))
            if colour:
                lev = np.c_[[np.interp(y[s], v["lev"][0], v["lev"][1][:, k]) for k in range(3)]].T
                C[s] += w[s, None] * (v["W"].colour(c, r) + lev)
            h[s] += w[s] * v["W"].bump(c, r, v["k"], STONE)
            leaf[s] += w[s] * L.bilinear(v["leaf"], c, r)
            ws[s] += w[s]
        ws = np.maximum(ws, 1e-6)
        C /= ws[:, None]; h /= ws; leaf /= ws
        for a0, a1, y0, y1, vn, dphi in PATCHES.get(tname, []):
            wp = (B.smoothstep(a0 - 4, a0 + 4, phi) * B.smoothstep(a1 + 4, a1 - 4, phi)
                  * B.smoothstep(y0 - 0.25, y0 + 0.25, y) * B.smoothstep(y1 + 0.25, y1 - 0.25, y))
            sp = wp > 1e-4
            if sp.any():
                v = [w for w in TVIEWS[tname] if w["n"] == vn][0]
                c = view_col(v, phi[sp] + dphi, R[sp]); r = v["rows"](y[sp])
                lev = np.c_[[np.interp(y[sp], v["lev"][0], v["lev"][1][:, k]) for k in range(3)]].T
                C[sp] = C[sp] * (1 - wp[sp, None]) + wp[sp, None] * (v["W"].colour(c, r) + lev)
                h[sp] = h[sp] * (1 - wp[sp]) + wp[sp] * v["W"].bump(c, r, v["k"], STONE)
                leaf[sp] = leaf[sp] * (1 - wp[sp]) + wp[sp] * L.bilinear(v["leaf"], c, r)
        h = h + 0.08 * leaf ** 0.7 + (bump_fn(T, y) if bump_fn else 0)
        return C, h
    return paint


# Behind the banner (FRONT view, 37 degrees left to 14 right of the front, 2.2 to 7.4 m up) his FRONT view shows only
# the banner; the wall there copies the REAR view's plain stone at the same height (turned half way round), so the
# gaps between the banner's tails show real wall (no slit windows are there in the REAR view).
# The REAR view draws the banner tower's lower back slit (columns 1554-1588, rows 466-566) 6 degrees away from where
# the model has it; filled with shifted stone it showed as a mismatched patch, so that stretch (2 to 4 m up, 146 to
# 172 degrees round toward the back) copies the REAR view's plain stone 30 degrees further round at the same height.
PATCHES = {"banner": [(-40.0, 17.0, 2.0, 7.6, "rear", 180.0), (-172.0, -146.0, 1.75, 4.25, "rear", -30.0)]}


def tower_macro_fn(tname, Rfn, bump_fn=None):
    """The big shapes kept in the game model: the string course and the ivy cushions."""
    T = TOWERS[tname]
    def macro(Q):
        phi = Q[:, 0] / T["R0"] / D2R; y = Q[:, 1]; R = Rfn(T, y)
        leaf = np.zeros(len(Q)); ws = np.zeros(len(Q))
        for v in TVIEWS[tname]:
            w = view_weight(v, phi); s = w > 1e-4
            if s.any():
                ph = -phi[s] if v.get("mirror") else phi[s]
                leaf[s] += w[s] * L.bilinear(v["leaf"], view_col(v, ph, R[s]), v["rows"](y[s])); ws[s] += w[s]
        return 0.08 * (leaf / np.maximum(ws, 1e-6)) ** 0.7 + (bump_fn(T, y) if bump_fn else 0)
    return macro


# ---- plain stone, block by block, for the faces no picture shows straight on (the tops and broken edges of walls,
# the sides of openings, the soffits, the inside of the broken top): from the FRONT and REAR views' tower walls,
# without ivy, moss, flowers or windows
_bod = poly_mask(FOUR.fg.shape, [[(150, 430), (330, 430), (330, 640), (150, 640)], [(600, 430), (770, 430), (770, 640), (600, 640)],
                                 [(1000, 430), (1170, 430), (1170, 640), (1000, 640)], [(1440, 430), (1610, 430), (1610, 640), (1440, 640)]])
GREY_B = B.BlockStone(FOUR, TW_FOUR.mask & _bod & ~nd.binary_dilation(LEAF_FOUR > 0.10, iterations=4) & (_fv > 0.14),
                      50.0, 0.50, 0.32, cover=0.85)
print(f"tower views {time.time() - t0:.0f} s")


# ------------------------------------------------------------------ parts
PARTS = []
MATS = ("passage", "gate", "towers_low", "towers_high", "props", "ground")
PS, GA, TL, TH, PR, GR = range(6)
SPLIT_Y = 4.5                                   # the towers' and stubs' lower and upper texture sets meet here


def add(name, V, F, C, node, mat, weight=1.0, game=None, budget=None, emis=None):
    p = L.Part(name, V, F, budget=budget or 400, game=game)
    p.C = np.clip(np.asarray(C, float), 0, 255); p.node = node; p.mat = mat; p.weight = weight
    p.emissive = emis if emis is not None else False
    PARTS.append(p)
    return p


def flat(name, outline_, holes, to3d, normal, paint, node, mat, step, weight=1.0, game_step=0.45, rows=None, emis=None):
    """A flat face: built in its own 2D coordinates, painted texel by texel from his picture (paint(P2) -> colour,
    height out of the face)."""
    P2, F = B.face2d(outline_, holes, step)
    V0 = to3d(P2)
    F = B.orient(V0, F, normal)
    C, disp = paint(P2)
    V = V0 + np.asarray(normal, float) * disp[:, None]
    def game():
        if rows:
            Pg, Fg = B.face2d_rows(outline_, holes, game_step, rows=rows, along=game_step * 0.8)
        else:
            Pg, Fg = B.face2d(outline_, holes, game_step)
        Vg = to3d(Pg); return Vg, B.orient(Vg, Fg, normal)
    p = add(name, V, F, C, node, mat, weight, game=game, emis=emis)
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


def proj_part(name, V, F, paint3d, node, mat, weight=1.0, game=None, emis=None, budget=None):
    """A part painted by a straight projection of one of his views (paint3d(P, N) -> colour)."""
    p = add(name, V, F, np.zeros((len(V), 3)), node, mat, weight, game=game, emis=emis, budget=budget)
    p.paint3d = paint3d
    p.C = paint3d(V, L.vertex_normals(V, F))
    return p


class TRing(B.Ring):
    """A Ring (bld.py) round a tower standing at x = cx."""
    def __init__(self, cx, *a, **k):
        super().__init__(*a, **k); self.cx = cx

    def to3d(self, Q, h=None):
        V = super().to3d(Q, h); V[:, 0] += self.cx; return V

    def to2d(self, P):
        P = np.array(P, float); P[:, 0] -= self.cx; return super().to2d(P)


def ring_wall(name, ring, outline_, holes, paint, macro, step, gstep, rows, mats, weights, node="house", split=SPLIT_Y):
    """A round face: the sculpt (fine, with the stones' relief) and the game model (coarse, keeping the bands and
    the ivy cushions), split into a lower and an upper texture set at `split`."""
    t = time.time()
    P2, F = B.face2d(outline_, holes, step)
    Cs, hs = paint(P2)
    V = ring.to3d(P2, hs)
    F = B.orient(V, F, ring.frame(P2[F].mean(1))[2])
    Pg, Fg = B.face2d_rows(outline_, holes, gstep, rows=list(rows) + [split], along=gstep * 0.8)
    Vg = ring.to3d(Pg, macro(Pg))
    Fg = B.orient(Vg, Fg, ring.frame(Pg[Fg].mean(1))[2])
    out = []
    for k, (sel_s, sel_g) in enumerate(((P2[F].mean(1)[:, 1] < split, Pg[Fg].mean(1)[:, 1] < split),
                                        (P2[F].mean(1)[:, 1] >= split, Pg[Fg].mean(1)[:, 1] >= split))):
        if not sel_s.any() or not sel_g.any():
            continue
        f = F[sel_s]; used = np.unique(f); rm = -np.ones(len(V), np.int64); rm[used] = np.arange(len(used))
        fg = Fg[sel_g]; ug = np.unique(fg); rg = -np.ones(len(Vg), np.int64); rg[ug] = np.arange(len(ug))
        game = (lambda a=Vg[ug], b=rg[fg]: (a, b))
        p = add(f"{name}_{'low' if k == 0 else 'high'}", V[used], rm[f], Cs[used], node, mats[k], weights[k], game=game)
        p.to2d = ring.to2d; p.paint2d = paint; p.height2d = (lambda Q, f_=paint: f_(Q, colour=False)[1]); p.C0 = p.C
        out.append(p)
    print(f"  {name}: sculpt {len(F):,} triangles, game {len(Fg):,} ({time.time() - t:.0f} s)")
    return out


def ring_uv(name, ring, outline_, holes, uvpaint, step, gstep, node, mat, weight, emis=None, hfn=None):
    """A round face painted at its own face coordinates (block by block): the inner faces of the tower tops."""
    P2, F = B.face2d(outline_, holes, step)
    h = hfn(P2) if hfn else np.zeros(len(P2))
    V = ring.to3d(P2, h)
    F = B.orient(V, F, ring.frame(P2[F].mean(1))[2])
    Pg, Fg = B.face2d(outline_, holes, gstep)
    Vg = ring.to3d(Pg); Fg = B.orient(Vg, Fg, ring.frame(Pg[Fg].mean(1))[2])
    return uv_part(name, V, F, P2, uvpaint, node, mat, weight, game=lambda: (Vg, Fg), emis=emis)


def to3d_dir(Q, n2, R0):
    """A direction in a round face's coordinates (along the wall, up) -> a world direction."""
    t = Q[:, 0] / R0
    return L.normalize(np.c_[np.cos(t), np.zeros(len(t)), -np.sin(t)] * n2[:, :1] + np.c_[0 * t, np.ones(len(t)), 0 * t] * n2[:, 1:2])


def grey(st, seed=1.0, shade=1.0):
    st = np.asarray(st, float)
    return B.grid_paint(GREY_B, st[:, 0], st[:, 1], seed=seed) * shade


def slit_sy(w, y0, y1, peak, n_side=6):
    """A slit window's outline (across in metres, height): bottom, right side, pointed top, left side."""
    bot = np.c_[[-w / 2, 0.0], [y0, y0]]
    ys = np.linspace(y0, y1 - peak, n_side + 1)
    right = np.c_[np.full(n_side, w / 2), ys[:-1]]
    top = np.c_[[w / 2, w / 4, 0.0, -w / 4], [y1 - peak, y1 - peak * 0.35, y1, y1 - peak * 0.35]]
    left = np.c_[np.full(n_side, -w / 2), ys[::-1][:-1]]
    return np.r_[bot, right, top, left]


# ------------------------------------------------------------------ the towers
CROWN_BROKEN = [  # the broken tower's jagged top (angle from, angle to, height): FRONT, RIGHT and REAR views, block by block
    (-54.2, -39.0, 10.2), (-39.0, -31.0, 9.45), (-31.0, -21.0, 9.05), (-21.0, -6.0, 9.95), (-6.0, 3.0, 9.6),
    (3.0, 15.0, 9.1), (15.0, 26.0, 8.75), (26.0, 33.0, 9.3), (33.0, 57.0, 10.3), (57.0, 66.0, 9.65), (66.0, 78.0, 9.2),
    (78.0, 98.0, 9.85), (98.0, 112.0, 9.3), (112.0, 126.0, 8.9), (126.0, 141.0, 9.55), (141.0, 158.0, 9.1),
    (158.0, 176.0, 8.8), (176.0, 196.0, 9.4), (196.0, 214.0, 9.0), (214.0, 236.0, 8.85), (236.0, 252.0, 9.35),
    (252.0, 270.0, 9.7), (270.0, 288.0, 9.2), (288.0, 305.8, 9.9)]


def top_profile(tname):
    """The tower top's outline as (angle, height) points going backward (from seam + 360 down to the seam)."""
    T = TOWERS[tname]; s0 = T["seam"]; pts = []
    if tname == "banner":
        # ten merlons round the top (FRONT view: five across the front, their middles at about -61, -30, 10, 37, 74
        # degrees), 19 degrees wide, embrasure sills at the ring's top
        ph = np.arange(s0, s0 + 360.0001, 0.25)
        def hgt(p):
            # each merlon a little different, as his are: up to 8 cm lower or higher, a degree or so wider or narrower
            q = wrap180(p - 10.0); k = np.round(q / 36.0)
            m = np.abs(wrap180(q - 36.0 * k)) < 9.5 + 1.4 * (h01(k, 61.0) - 0.5)
            return np.where(m, T["top"] + 0.16 * (h01(k, 63.0) - 0.5), T["ring1"])
        hh = hgt(ph)
        prof = [(ph[0], hh[0])]
        for i in range(1, len(ph)):
            if hh[i] != hh[i - 1]:
                pm = ph[i - 1]
                prof += [(pm, hh[i - 1]), (pm, hh[i])]
        prof.append((ph[-1], hh[-1]))
    else:
        prof = []
        for a0, a1, y in CROWN_BROKEN:
            prof += [(a0, y), (a1, y)]
    prof = np.array(prof, float)
    return prof[::-1]


def top_q_of(tname):
    """The tower top's outline in its face coordinates (metres round the wall, height), corners worn round."""
    prof = top_profile(tname)
    return round_corners(np.c_[prof[:, 0] * D2R * TOWERS[tname]["R0"], prof[:, 1]], r=0.06)


def build_tower(tname):
    T = TOWERS[tname]; R0 = T["R0"]; s0 = T["seam"]; cx = T["cx"]
    rb = lambda y, T=T: R_body(T, y)
    RB = TRing(cx, rb, R0, s0 * D2R)
    RRo = TRing(cx, lambda y, T=T: R_ring(T, y), R0, s0 * D2R)
    RRi = TRing(cx, lambda y, T=T: R_inner(T, y), R0, s0 * D2R, inward=True)
    u = lambda deg: deg * D2R * R0
    hide0 = T["hide"][0] + 360.0
    body = np.array([(u(s0), -0.3), (u(hide0), -0.3), (u(hide0), WALK_Y), (u(s0 + 360), WALK_Y), (u(s0 + 360), T["ring0"]),
                     (u(s0), T["ring0"])])
    holes = []
    for phi, y0, y1 in SLITS[tname]:
        ph = s0 + np.mod(phi - s0, 360.0)
        sy = slit_sy(SLIT_W, y0, y1, 0.24)
        holes.append(np.c_[u(ph) + sy[:, 0] / R_body(T, sy[:, 1]) * R0, sy[:, 1]])
    rows = [T["ledge"] - 0.12, T["ledge"] - 0.03, T["ledge"] + 0.03, T["string"] - 0.11, T["string"] - 0.06,
            T["string"] + 0.06, T["string"] + 0.11, WALK_Y]
    paint_b = tower_paint_fn(tname, R_body, string_bump); macro_b = tower_macro_fn(tname, R_body, string_bump)
    ring_wall(f"{tname}_body", RB, body, holes, paint_b, macro_b, 0.02 * SK, 0.33, rows, (TL, TH), (1.0, 0.6))
    # the top ring: its outside (painted from the views, the merlons or the broken top) and its inside
    top_q = top_q_of(tname)
    out_ol = np.r_[[[u(s0), T["ring0"]], [u(s0 + 360), T["ring0"]]], top_q]
    in_ol = np.r_[[[u(s0), T["floor"]], [u(s0 + 360), T["floor"]]], top_q]
    paint_r = tower_paint_fn(tname, R_ring); macro_r = tower_macro_fn(tname, R_ring)
    ring_wall(f"{tname}_ring", RRo, out_ol, [], paint_r, macro_r, 0.02 * SK, 0.3, [T["ring1"]], (TH, TH), (0.6, 0.6))
    shade_in = 0.78 if tname == "broken" else 0.9
    ring_uv(f"{tname}_ring_in", RRi, in_ol, [], lambda st, s=shade_in: grey(st, 3.0, s), 0.025 * SK, 0.35, "house", TH, 0.45)
    # caps: the tops of the merlons and the broken edges, from the outside face of the ring to its inside
    Qs = densify(top_q, 0.02 * SK, closed=False)
    keep = np.r_[True, np.linalg.norm(np.diff(Qs, axis=0), axis=1) > 1e-7]; Qs = Qs[keep]
    n2 = B.outward2d(Qs)                           # the run goes right to left: its right-hand normal is outward (up)
    _, ho = paint_r(Qs, colour=False)
    Po = RRo.to3d(Qs, ho); Pi = RRi.to3d(Qs)
    na = max(4, int(np.ceil(PARA / (0.02 * SK))))
    V, F, s, tt = B.loft(Po, Pi, na)
    n3 = np.repeat(to3d_dir(Qs, n2, R0), na, 0)
    st = np.repeat(Qs, na, 0) + np.repeat(-n2, na, 0) * (tt * PARA)[:, None]
    # domed a little across the thickness (3 to 4.5 cm), block by block: worn, not sawn
    V = V + n3 * ((0.03 + 0.015 * B.h01(np.round(np.repeat(Qs[:, 0], na) / 0.45), 3.0)) * np.sin(np.pi * tt))[:, None]
    F = B.orient(V, F, n3[F].mean(1))
    Qg = densify(top_q, 0.4, closed=False); keep = np.r_[True, np.linalg.norm(np.diff(Qg, axis=0), axis=1) > 1e-7]; Qg = Qg[keep]
    ng = B.outward2d(Qg)
    Vg, Fg, _, _ = B.loft(RRo.to3d(Qg, macro_r(Qg)), RRi.to3d(Qg), 2)
    Fg = B.orient(Vg, Fg, np.repeat(to3d_dir(Qg, ng, R0), 2, 0)[Fg].mean(1))
    uv_part(f"{tname}_caps", V, F, st, lambda st_: grey(st_, 5.0), "house", TH, 0.45, game=lambda a=Vg, b=Fg: (a, b))
    # under the ring between the corbels (a flat ring facing down) and the corbels
    th = np.linspace(0, 2 * np.pi, int(2 * np.pi * (T["R"] + OVER) / (0.02 * SK)) + 1)
    ra = np.c_[cx + R_body(T, T["ring0"]) * np.sin(th), np.full(len(th), T["ring0"]), R_body(T, T["ring0"]) * np.cos(th)]
    rb_ = np.c_[cx + (T["R"] + OVER) * np.sin(th), np.full(len(th), T["ring0"]), (T["R"] + OVER) * np.cos(th)]
    V, F, s, tt = B.loft(ra, rb_, 6)
    F = B.orient(V, F, [0, -1.0, 0])
    st = np.c_[s, tt * OVER]
    thg = np.linspace(0, 2 * np.pi, 41)
    Vg, Fg, _, _ = B.loft(np.c_[cx + R_body(T, T["ring0"]) * np.sin(thg), np.full(41, T["ring0"]), R_body(T, T["ring0"]) * np.cos(thg)],
                          np.c_[cx + (T["R"] + OVER) * np.sin(thg), np.full(41, T["ring0"]), (T["R"] + OVER) * np.cos(thg)], 2)
    Fg = B.orient(Vg, Fg, [0, -1.0, 0])
    uv_part(f"{tname}_soffit", V, F, st, lambda st_: grey(st_, 7.0, 0.62), "house", TH, 0.3, game=lambda a=Vg, b=Fg: (a, b))
    ncorb = int(round(2 * np.pi * (T["R"] + 0.15) / 0.52))
    CV, CF, CS, GV, GF = [], [], [], [], []
    U, Fu = B.cube_mesh(max(3, int(0.3 / (0.02 * SK)) + 1)); Ug, Fug = B.cube_mesh(2)
    for k in range(ncorb):
        a = 2 * np.pi * (k + 0.5) / ncorb
        rh = np.array([np.sin(a), 0, np.cos(a)]); tg = np.array([np.cos(a), 0, -np.sin(a)])
        def place(Uu):
            r = T["R"] - 0.06 + (Uu[:, 0] + 1) / 2 * (OVER + 0.06)
            yb = T["corbel"] + 0.20 * np.clip((r - T["R"]) / OVER, 0, 1)
            y = yb + (Uu[:, 1] + 1) / 2 * (T["ring0"] + 0.01 - yb)
            tt_ = Uu[:, 2] * 0.115 * (1 - 0.12 * (Uu[:, 1] < 0))
            return np.array([cx, 0, 0]) + r[:, None] * rh + y[:, None] * np.array([0, 1.0, 0]) + tt_[:, None] * tg, r, y, tt_
        P, r, y, tt_ = place(U)
        P = P + rh * (0.006 * B.noise3(P, 50 + k, f=4.0))[:, None]
        CF.append(Fu + sum(len(v) for v in CV)); CV.append(P); CS.append(np.c_[a * (T["R"] + OVER) + tt_ + (r - T["R"]) * 0.7, y])
        Pg, _, _, _ = place(Ug)
        GF.append(Fug + sum(len(v) for v in GV)); GV.append(Pg)
    V, F = np.concatenate(CV), np.concatenate(CF); Vg, Fg = np.concatenate(GV), np.concatenate(GF)
    uv_part(f"{tname}_corbels", V, F, np.concatenate(CS), lambda st_: grey(st_, 9.0, 0.85), "house", TH, 0.35,
            game=lambda a=Vg, b=Fg: (a, b))
    # the slit windows' recesses: sides painted with plain stone, the glass from his slit (warm ones glow)
    for i, (phi, y0, y1) in enumerate(SLITS[tname]):
        ph = s0 + np.mod(phi - s0, 360.0)
        sy = slit_sy(SLIT_W, y0, y1, 0.24, n_side=8)
        Qo = np.c_[u(ph) + sy[:, 0] / R_body(T, sy[:, 1]) * R0, sy[:, 1]]
        RBn = TRing(cx, lambda y, T=T: R_body(T, y) - SLIT_D, R0, s0 * D2R)
        Po = RB.to3d(Qo, macro_b(Qo)); Pn = RBn.to3d(Qo)
        Qf = densify(Qo, 0.015 * SK)
        V, F, s, tt = B.loft(RB.to3d(Qf, macro_b(Qf)), RBn.to3d(Qf), max(4, int(SLIT_D / (0.015 * SK))), closed=True)
        axis_c = (Po.mean(0) + Pn.mean(0)) / 2
        F = B.orient(V, F, axis_c - V[F].mean(1))
        Vg, Fg, _, _ = B.loft(Po, Pn, 2, closed=True); Fg = B.orient(Vg, Fg, axis_c - Vg[Fg].mean(1))
        # the sides darken toward the back (little light gets in)
        uv_part(f"{tname}_slit{i}_side", V, F, np.c_[s, tt * SLIT_D],
                lambda st_, i=i: grey(st_, 11.0 + i, 0.8) * (1.0 - 0.55 * np.clip(np.asarray(st_)[:, 1:2] / SLIT_D, 0, 1)), "house",
                TL if y1 < SPLIT_Y else TH, 0.5, game=lambda a=Vg, b=Fg: (a, b))
        # the back: a dark opening (his slits' dark insides), warm at the bottom where his warm slits glow; the same
        # from every side (it used to copy a view's pixels there, which from the sides caught his pale frames)
        P2, F2 = B.face2d(Qo, [], 0.02 * SK)
        Vb = RBn.to3d(P2); F2 = B.orient(Vb, F2, RBn.frame(P2[F2].mean(1))[2])
        vbest = max([v for v in TVIEWS[tname] if not v.get("mirror")], key=lambda v: float(view_weight(v, np.array([phi]))[0]))
        cs = view_col(vbest, phi, T["R"]) + np.linspace(-0.06, 0.06, 5)[:, None] * vbest["k"]
        rs = vbest["rows"](np.linspace(y0 + 0.1, y1 - 0.3, 9))[None, :]
        cs, rs = [np.ravel(q) for q in np.broadcast_arrays(cs, rs)]
        hh, ss, vv = hsv(vbest["pic"].colour(cs, rs)[None])
        warm_k = float(np.mean((hh[0] > 12) & (hh[0] < 55) & (vv[0] > 0.45)))
        def glass(st_, y0=y0, y1=y1, wk=warm_k):
            st_ = np.asarray(st_, float); y = st_[:, 1]
            w = (0.55 + 0.35 * min(1.0, wk * 4)) * B.smoothstep(y0 + 0.7, y0 + 0.02, y)
            nz = 1.0 + 0.10 * (B.h01(np.round(st_[:, 0] / 0.03) + 31 * np.round(y / 0.05), 7.0) - 0.5)
            return (SLIT_DARK[None] * (1 - w[:, None]) + SLIT_WARM[None] * w[:, None]) * nz[:, None]
        def glow(P, y0=y0, wk=warm_k):
            return (0.35 + 0.35 * min(1.0, wk * 4)) * B.smoothstep(y0 + 0.75, y0 + 0.02, P[:, 1])
        stg = np.c_[(P2[:, 0] - u(ph)) * R_body(T, P2[:, 1]) / R0, P2[:, 1]]
        Pgg, Fgg = B.face2d(Qo, [], 0.5); Vgg = RBn.to3d(Pgg); Fgg = B.orient(Vgg, Fgg, RBn.frame(Pgg[Fgg].mean(1))[2])
        uv_part(f"{tname}_slit{i}_glass", Vb, F2, stg, glass, "house", TL if y1 < SPLIT_Y else TH, 0.5,
                game=lambda a=Vgg, b=Fgg: (a, b), emis=glow)
    return RB, RRo, RRi


TOWER_RINGS = {k: build_tower(k) for k in TOWERS}
print(f"towers {time.time() - t0:.0f} s")


# ---- the passage walls' stone (gate-passage-interior-four-walls.png, LEFT and RIGHT: 98 pixels a metre): copied here,
# before the gate block, because the arches' jambs are laid in it too
_ph, _ps, _pv = hsv(PASS.img)
_pwall = poly_mask(PASS.fg.shape, [[(850, 140), (1470, 140), (1470, 432), (850, 432)], [(850, 653), (1462, 653), (1462, 945), (850, 945)]])
_pfox = nd.binary_dilation(leafy(_ph, _ps, _pv) & ~((_ps < 0.5) & (_ph > 35) & (_ph < 75)), iterations=3) & poly_mask(
    PASS.fg.shape, [[(850, 340), (1470, 340), (1470, 432), (850, 432)], [(850, 853), (1462, 853), (1462, 945), (850, 945)]])
_pslit = poly_mask(PASS.fg.shape, [[(964, 168), (987, 168), (987, 268), (964, 268)], [(1316, 678), (1339, 678), (1339, 778), (1316, 778)]])
_pstone = ~nd.binary_dilation(leafy(_ph, _ps, _pv), iterations=2) & (_pv > 0.12)
PASS_W = fill_copy(PASS, _pwall, _pfox | _pslit, _pstone, period=(52, 36))
PASS_B = B.BlockStone(PASS, _pwall & ~_pfox & ~nd.binary_dilation(_pslit, iterations=25) & _pstone, 98.0, 0.52, 0.36, cover=0.9)
P_STONE = [(0.010, 0.08, 0.016), (0.003, 0.015, 0.003)]
# the jambs' and columns' stone evened toward his towers' lilac stone (GREY_B: his FRONT and REAR views' tower walls,
# unlit; the jambs and columns his FRONT view draws are lit orange by the passage, which smeared when copied)
JAMB_GAIN = np.clip(GREY_B.target / np.maximum(PASS_B.target, 1.0), 0.75, 1.3)
print('  jamb gain', np.round(JAMB_GAIN, 2))


# ------------------------------------------------------------------ the gate block: front, arches, crest, rear, parapets
# Gate copies (never his files): the FRONT view with the crest replaced by the wall stone beside it (the crest is
# its own raised piece), the REAR view with the bronze brackets replaced (they are modelled). The arch openings
# themselves are holes, so what his views draw inside them (the portcullis, the glowing passage) is never painted
# on the walls.
_gate_four = poly_mask(FOUR.fg.shape, [[(320, 230), (630, 230), (630, 680), (320, 680)], [(1150, 230), (1440, 230), (1440, 680), (1150, 680)]])
_brk = poly_mask(FOUR.fg.shape, [[(1160, 398), (1210, 398), (1210, 474), (1160, 474)], [(1390, 398), (1428, 398), (1428, 474), (1390, 474)]])
GATE_F = fill_copy(FOUR, FOUR.fg & _gate_four, nd.binary_dilation(CREST_M | _brk, iterations=3), _stone_four)
STONE_G = [(0.012, 0.10, 0.022), (0.004, 0.02, 0.004)]


def outer_arch(half, spring, crown, n=60):
    P, _ = B.pointed_arch(half, spring, crown, n=n)
    return P


def ray_hit(P, N, poly):
    """For each ray P + t N (2D), the smallest t > 0 where it crosses the polyline `poly`."""
    A = poly[:-1]; Bq = poly[1:]; E = Bq - A
    out = np.full(len(P), np.nan)
    for i, (p, n) in enumerate(zip(P, N)):
        den = n[0] * E[:, 1] - n[1] * E[:, 0]
        ok = np.abs(den) > 1e-12
        w = A - p
        t = (w[:, 0] * E[:, 1] - w[:, 1] * E[:, 0]) / np.where(ok, den, 1)
        u_ = (w[:, 0] * n[1] - w[:, 1] * n[0]) / np.where(ok, den, 1)
        good = ok & (t > 0) & (u_ >= -1e-9) & (u_ <= 1 + 1e-9)
        if good.any():
            out[i] = t[good].min()
    return out


def order_profile(W, n_orders, step_d, d_end, r=0.055, cavetto=0.012):
    """A moulded arch's section: n_orders stepped orders, each with a rounded roll on its edge and a shallow hollow
    along its face, ending in the plain soffit of the clear opening. Returns (n, d, fold) per point: n out from the
    clear edge in the wall's plane, d back into the wall, and how far out along n the point is painted from (a
    soffit is painted with the face stone just beside its edge, folded round)."""
    e = [W * (n_orders - i) / n_orders for i in range(n_orders + 1)]
    pts = []
    for i in range(n_orders):
        d0 = i * step_d; a, b = e[i], e[i + 1]
        wfac = a - b
        rr = min(r, 0.3 * wfac)
        pts += [(a, d0, 0.0), ((a + b + rr) / 2, d0 + cavetto, 0.0), (b + rr, d0, 0.0)]
        for ang in np.linspace(-90, -180, 5)[1:]:
            pts.append((b + rr + rr * np.cos(ang * D2R), d0 + rr + rr * np.sin(ang * D2R), 0.0))
        dn = (i + 1) * step_d if i < n_orders - 1 else d_end
        pts.append((b, dn, 0.0))
    out = []
    dface = 0.0
    for n_, d_, _ in pts:
        out.append((n_, d_))
    out = np.array(out)
    # fold: for each point, its depth below the face it hangs from
    fold = np.zeros(len(out)); last_face_d = 0.0
    for k in range(len(out)):
        if k > 0 and abs(out[k, 1] - out[k - 1, 1]) < 1e-9 and out[k, 0] < out[k - 1, 0]:
            last_face_d = out[k, 1]
        fold[k] = max(0.0, out[k, 1] - last_face_d)
    return out, fold


def arch_surround(name, clear, outer_drawn, z_face, depth_dir, n_orders, step_d, d_end, picfn, mat, weight, n_arch=70,
                  n_side=14, seed=0.0):
    """The moulded orders of an arch, run along the clear opening from the ground on one side over the crown to the
    other. The outer edge follows the outer moulding his view draws. picfn(x, y) -> colour from his view. Below the
    capitals the jambs are laid in courses of his passage stone, block by block (his views show the jambs half hidden
    behind the columns and lit orange by the passage: copied from there they smeared)."""
    P2, N2 = B.pointed_arch(clear["half"], clear["spring"], clear["crown"], n=n_arch, y0=-0.3, n_side=n_side)
    Wd = ray_hit(P2, N2, outer_drawn)
    Wd = np.where(np.isnan(Wd), np.nanmin(Wd), Wd)
    Wd[np.abs(N2[:, 1]) < 1e-9] = np.nanmin(Wd)                    # the jambs: the orders' own width
    Wd = nd.gaussian_filter1d(Wd, 1.0)
    prof, fold = order_profile(1.0, n_orders, step_d, d_end)
    K = len(prof)
    # scale the orders' widths with the drawn outer edge; depths stay
    path3 = np.c_[P2, np.full(len(P2), z_face)]
    N3 = np.c_[N2, np.zeros(len(P2))]
    D = np.asarray(depth_dir, float)
    Vs = []
    for i in range(len(P2)):
        pr = prof.copy(); pr[:, 0] *= Wd[i]
        Vs.append(path3[i][None] + pr[:, 0:1] * N3[i][None] + pr[:, 1:2] * D[None])
    V = np.concatenate(Vs)
    ids = np.arange(len(P2) * K).reshape(len(P2), K)
    a = ids[:-1, :-1]; b_ = ids[1:, :-1]; c = ids[:-1, 1:]; d = ids[1:, 1:]
    F = np.r_[np.c_[a.ravel(), b_.ravel(), c.ravel()], np.c_[b_.ravel(), d.ravel(), c.ravel()]]
    # paint: each point from his view at its own place, soffits from the face beside them (folded)
    nn = (prof[None, :, 0] * Wd[:, None] + fold[None, :] * 1.0).ravel()
    PP = np.repeat(P2, K, 0) + np.repeat(N2, K, 0) * nn[:, None]
    st = PP
    want = np.repeat(-N3, K, 0) - D[None]
    # densify for the sculpt: subdivide along the path and across the profile
    from scipy.interpolate import interp1d
    sarc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P2, axis=0), axis=1))]
    ns = max(len(P2), int(sarc[-1] / (0.012 * SK)))
    sf = np.linspace(0, sarc[-1], ns)
    warc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]
    nw = max(K, int(warc[-1] * 1.6 / (0.012 * SK)))
    wf = np.unique(np.r_[np.linspace(0, warc[-1], nw), warc])
    Pf = interp1d(sarc, P2, axis=0)(sf); Nf = L.normalize(interp1d(sarc, N2, axis=0)(sf))
    Wf = np.interp(sf, sarc, Wd)
    prf = interp1d(warc, prof, axis=0)(wf); fdf = np.interp(wf, warc, fold)
    Kf = len(wf)
    nnf = prf[None, :, 0] * Wf[:, None]
    Vf = (np.c_[Pf, np.full(ns, z_face)][:, None, :] + nnf[..., None] * np.c_[Nf, np.zeros(ns)][:, None, :]
          + prf[None, :, 1:2] * D[None, None, :]).reshape(-1, 3)
    idf = np.arange(ns * Kf).reshape(ns, Kf)
    a = idf[:-1, :-1]; b_ = idf[1:, :-1]; c = idf[:-1, 1:]; d = idf[1:, 1:]
    Ff = np.r_[np.c_[a.ravel(), b_.ravel(), c.ravel()], np.c_[b_.ravel(), d.ravel(), c.ravel()]]
    stf = np.repeat(Pf, Kf, 0) + np.repeat(Nf, Kf, 0) * (nnf + fdf[None, :]).ravel()[:, None]
    wantf = np.repeat(-np.c_[Nf, np.zeros(ns)], Kf, 0) - D[None]
    Ff = B.orient(Vf, Ff, wantf[Ff].mean(1))
    # (along the arch, across the profile) in metres, and the height: for the jambs' courses
    yf = np.repeat(Pf[:, 1], Kf)
    stf = np.c_[stf, np.repeat(sf, Kf), np.tile(wf * Wf.mean(), ns) + 0.0 * yf, yf]
    sp = clear["spring"]
    def jamb_w(y):
        return B.smoothstep(sp + 0.12, sp - 0.12, np.asarray(y, float))
    # relief: his view's light and dark above the capitals, the courses' joints below
    Nv = L.vertex_normals(Vf, Ff)
    c_, r_ = stf[:, 0], stf[:, 1]
    _, hj = B.grid_paint(PASS_B, stf[:, 3], stf[:, 2], seed=seed, relief=True)
    wj = jamb_w(yf)
    Vf = Vf + Nv * (picfn(c_, r_, bump=True) * (1 - wj) + hj * 0.8 * wj)[:, None]
    F = B.orient(V, F, want[F].mean(1))
    def paint(st_):
        st_ = np.asarray(st_, float); w = jamb_w(st_[:, 4])[:, None]
        Cj = B.grid_paint(PASS_B, st_[:, 3], st_[:, 2], seed=seed) * JAMB_GAIN
        return picfn(st_[:, 0], st_[:, 1]) * (1 - w) + Cj * w
    return uv_part(name, Vf, Ff, stf, paint, "house", mat, weight,
                   game=lambda a=V, b=F: (a, b)), (P2, N2, Wd)


def front_pic(x, y, bump=False):
    c, r = front_cr(x, y)
    if bump:
        return GATE_F.bump(c, r, 50.0, STONE_G)
    return GATE_F.colour(c, r)


def rear_pic(x, y, bump=False):
    c, r = rear_cr(x, y)
    if bump:
        return GATE_F.bump(c, r, 50.0, STONE_G)
    return GATE_F.colour(c, r)


# FRONT: the clear opening 4.0 m wide above the capitals (his columns 378 to 572 at the spring), springing at 2.85 m,
# its pointed crown 5.62 m up (row 385); three moulded orders 0.2 m deep each; the outer moulding is where his FRONT
# view draws it (2.6 m each side of the middle, crown 6.3 m). Below the capitals the clustered columns stand 0.4 m
# further in, so the way in is 3.2 m wide between them (his view: columns 398 to 557 at the foot)
FRONT_OUTER = outer_arch(2.62, 2.85, 6.3)
_fa, (FA_P, FA_N, FA_W) = arch_surround("front_arch", FRONT_ARCH, FRONT_OUTER, ZF, (0, 0, -1.0), 3, 0.2, ZF - ZFI,
                                         front_pic, GA, 1.0, seed=141.0)
# REAR: plainer, two broad orders (his REAR view: outer moulding 2.52 m each side, crown 5.82 m; the clear opening
# 3.0 m wide, springing at 2.9 m, crown 4.75 m), narrower than the passage behind it
REAR_OUTER = outer_arch(2.52, 2.9, 5.82)
_ra, (RA_P, RA_N, RA_W) = arch_surround("rear_arch", REAR_ARCH, REAR_OUTER, ZR, (0, 0, 1.0), 2, 0.25, ZRI - ZR,
                                         rear_pic, GA, 1.0, seed=151.0)
FA_EDGE = FA_P + FA_N * FA_W[:, None]          # the outer edge of the front orders (the front face's hole)
RA_EDGE = RA_P + RA_N * RA_W[:, None]


def merlon_top(x0, x1, merlons, top, sill, seed=0.0):
    """A parapet's top outline from x1 back to x0: merlons (x from, x to) at about `top` (each a few cm higher or
    lower, its top a little tilted, as his are), embrasures at `sill`, the corners worn round."""
    pts = [(x1, sill)]
    for k, (a, b) in enumerate(sorted(merlons, reverse=True)):
        tb = top + 0.10 * (h01(k, 71.0 + seed) - 0.5); ta = tb + 0.05 * (h01(k, 73.0 + seed) - 0.5)
        pts += [(b, sill), (b, tb), (a, ta), (a, sill)]
    pts.append((x0, sill))
    return round_corners(np.array(pts, float), r=0.05)


FRONT_MERLONS = [(-2.30, -1.66), (-1.36, -0.72), (-0.32, 0.32), (0.72, 1.36), (1.66, 2.30)]
REAR_MERLONS = [(-2.44, -1.84), (-1.44, -0.84), (-0.44, 0.16), (0.52, 1.06), (1.46, 2.02)]
F_TOP = merlon_top(BX0, BX1, FRONT_MERLONS, 8.15, 7.6, 0.0)
R_TOP = merlon_top(BX0, BX1, REAR_MERLONS, 8.15, 7.6, 5.0)


def face_with_arch(edge, top):
    """The gate's front (or rear) face, as one outline going round the arch: (x, y)."""
    left = edge[edge[:, 0] < 0]; right = edge[edge[:, 0] >= 0]
    e = edge[np.argsort(np.arctan2(edge[:, 1] - 0.0, edge[:, 0]))[::-1]] if False else edge
    return np.r_[[[BX0, -0.3]], e[:1] * [1, 0] + [0, -0.3], e, e[-1:] * [1, 0] + [0, -0.3], [[BX1, -0.3]], top]


FRONT_OL = face_with_arch(FA_EDGE, F_TOP)
REAR_OL = face_with_arch(RA_EDGE, R_TOP)


def front_face_paint(P2):
    c, r = front_cr(P2[:, 0], P2[:, 1])
    rr = np.where(P2[:, 1] < 0.5, 665.0 - 50.0 * (1.0 - P2[:, 1]), r)
    return GATE_F.colour(c, rr), GATE_F.bump(c, rr, 50.0, STONE_G)


def rear_face_paint(P2):
    c, r = rear_cr(-P2[:, 0], P2[:, 1])
    rr = np.where(P2[:, 1] < 0.5, 665.0 - 50.0 * (1.0 - P2[:, 1]), r)
    return GATE_F.colour(c, rr), GATE_F.bump(c, rr, 50.0, STONE_G)


flat("gate_front", FRONT_OL, [], lambda P: np.c_[P[:, 0], P[:, 1], np.full(len(P), ZF)], [0, 0, 1.0], front_face_paint,
     "house", GA, 0.012 * SK, 1.0, game_step=0.4)
# the rear face is built looking at it from behind: its x is mirrored so the outline goes the same way round
RL = REAR_OL.copy(); RL[:, 0] *= -1
flat("gate_rear", RL, [], lambda P: np.c_[-P[:, 0], P[:, 1], np.full(len(P), ZR)], [0, 0, -1.0], rear_face_paint,
     "house", GA, 0.012 * SK, 1.0, game_step=0.4)
print(f"gate faces {time.time() - t0:.0f} s")


# ---- the clustered columns at the arch's jambs: a big shaft under the clear soffit and two smaller ones in the
# orders' corners, each with a base and a bell capital; painted from his view where they stand (FRONT: columns
# 330 to 398 and 557 to 620; REAR: plainer, two shafts)
def shaft(name, x, z, r, y0, y1, cap_y, picfn, mat, weight, n_around=None, around=False):
    def rad(t, q):
        y = y0 + (y1 - y0) * t
        base = 0.045 * B.smoothstep(0.42, 0.30, y) + 0.03 * B.smoothstep(0.12, 0.06, y)
        cap = 0.06 * B.smoothstep(cap_y - 0.28, cap_y - 0.02, y) * B.smoothstep(y1 + 0.01, y1 - 0.06, y)
        neck = -0.012 * np.exp(-((y - (cap_y - 0.30)) / 0.02) ** 2)
        return r + base + cap + neck
    n = max(8, int((y1 - y0) / (0.012 * SK)))
    path = np.c_[np.full(n, x), np.linspace(y0, y1, n), np.full(n, z)]
    na = n_around or int(np.clip(2 * np.pi * r / (0.01 * SK), 12, 64))
    V, F = L.tube(path, rad, n_around=na, up=(1.0, 0, 0))
    # around=True: painted at (the angle round the shaft, height), for a column swatch, else at (x, y); the angle is
    # kept as its sine and cosine (so the bake can blend across the back of the shaft without a jump) and taken back
    # out with atan2 when painting
    if around:
        th = np.arctan2(V[:, 0] - x, V[:, 2] - z)
        st = np.c_[np.sin(th), V[:, 1], np.cos(th)]
        pf = lambda st_, bump=False: picfn(np.arctan2(st_[:, 0], st_[:, 2]), st_[:, 1], bump=bump, r=r)
    else:
        st = V[:, [0, 1]].copy()
        pf = lambda st_, bump=False: picfn(st_[:, 0], st_[:, 1], bump=bump)
    V = V + L.vertex_normals(V, F) * pf(st, bump=True)[:, None] * 0.6
    def game():
        k = 9
        Pg = np.c_[np.full(k, x), np.linspace(y0, y1, k), np.full(k, z)]
        return L.tube(Pg, lambda t, q: rad(t, q), n_around=10, up=(1.0, 0, 0))
    return uv_part(name, V, F, st, lambda st_: pf(st_), "house", mat, weight, game=game)


# The columns are painted from his stone columns: the big round shaft at the left of his passage FRONT·ENTRY picture
# (columns 33 to 60, its middle at 46.5; its moulded capital rows 105-145, its drums rows 145-365, each drum joint as he
# drew it, its base rows 365-428), wrapped round each shaft (his column's width across the shaft's front and back
# alike) and fitted to the shaft's height. His FRONT view draws the same columns too small (and lit orange by the
# passage) to paint from.
COL_C, COL_HALF = 46.5, 10.0
# his column is drawn lit from the front (a bright stripe down its middle, dark at its sides): that light is taken
# out (each picture column of the swatch is evened to the swatch's mean, band by band: capital, drums, base), so the
# shaft keeps his drums, joints and mottling but no painted light, which would show as stripes once it is round
_cb_rows = {"cap": (105, 145), "shaft": (145, 365), "base": (365, 428)}
_colmean = {}
for _k, (_r0, _r1) in _cb_rows.items():
    _m = PASS.pic[_r0:_r1, 20:75].mean(0)
    _m = nd.gaussian_filter1d(_m, 1.5, axis=0)
    _colmean[_k] = (_m, PASS.pic[_r0:_r1, 34:60].reshape(-1, 3).mean(0))
COL_GAIN = np.clip(GREY_B.target / np.maximum(_colmean["shaft"][1], 1.0), 0.75, 1.35)
print("  column gain", np.round(COL_GAIN, 2))


def col_even(c, band):
    m, tgt = _colmean[band]
    k = np.clip(np.asarray(c, float) - 20.0, 0, m.shape[0] - 1.001)
    i = np.floor(k).astype(int); f = (k - i)[:, None]
    mc = m[i] * (1 - f) + m[np.minimum(i + 1, m.shape[0] - 1)] * f
    return tgt[None] / np.maximum(mc, 8.0)


def col_pic(cap_y, base_top=0.42, half=COL_HALF):
    """pic(angle round the shaft, height, r=its radius): his column swatch walked back and forth round the shaft (an
    even number of times, so it meets itself at the back), each pass his column's width at about his own scale."""
    yc = cap_y - 0.30
    def pic(th, y, bump=False, r=0.12):
        th = np.asarray(th, float); y = np.asarray(y, float)
        n_w = 2 * max(1, int(round(2 * np.pi * r * 98.0 / (4 * half))))
        u = 2 * tri((th + np.pi) / (2 * np.pi) * n_w) - 1
        r = np.where(y < base_top, 428.0 - np.clip(y, 0, base_top) / base_top * 63.0,
                     np.where(y > yc, 145.0 - np.clip((y - yc) / 0.30, 0, 1) * 40.0, 365.0 - (y - base_top) / (yc - base_top) * 220.0))
        c = np.where(y < base_top, 52.0 + 6.0 * u, COL_C + half * u)
        if bump:
            return PASS.bump(c, r, 98.0, P_STONE)
        ev = np.where((y < base_top)[:, None], col_even(c, "base"), np.where((y > yc)[:, None], col_even(c, "cap"), col_even(c, "shaft")))
        return PASS.colour(c, r) * ev * COL_GAIN
    return pic


def impost(name, x0, x1, z0, z1, ytop, h=0.24, n=None, mat=None):
    """A moulded stone capital block over a cluster of shafts: an ogee widening upward, a sunk fillet, a square top
    band, its edges worn round; painted from his columns' moulded capitals (the same picture, rows 105-145)."""
    U, Fu = B.cube_mesh(n or max(4, int(0.5 / (0.012 * SK))))
    Ug, Fug = B.cube_mesh(3)
    cx_, cz_, hx, hz = (x0 + x1) / 2, (z0 + z1) / 2, (x1 - x0) / 2, (z1 - z0) / 2
    def plc(Uu):
        q = Uu / (np.sum(np.abs(Uu) ** 8, 1) ** (1 / 8))[:, None]
        t = (q[:, 1] + 1) / 2
        inset = 0.075 * (1 - B.smoothstep(0.0, 0.6, t)) ** 1.4 + 0.018 * np.exp(-((t - 0.70) / 0.05) ** 2)
        return np.c_[cx_ + q[:, 0] * (hx - inset), ytop - h + t * h, cz_ + q[:, 2] * (hz - inset)], q, t
    V, q, t = plc(U)
    u = q[:, 0] * hx + q[:, 2] * hz
    st = np.c_[u, V[:, 1]]
    def paint(st_):
        st_ = np.asarray(st_, float)
        yy = np.clip((st_[:, 1] - (ytop - h)) / h, 0, 1)
        # the block's flat top would repeat the single highlight row at the capital's upper edge as pale stripes:
        # paint it from the middle of his capital instead, a little darker (it faces up into the arch's shadow)
        top = yy > 0.985
        c = 34.0 + tri(st_[:, 0] * 2.5) * 24.0; r = 145.0 - np.where(top, 0.55, yy) * 40.0
        return PASS.colour(c, r) * col_even(c, "cap") * COL_GAIN * np.where(top, 0.72, 1.0)[:, None]
    Vg, _, _ = plc(Ug)
    cen = np.array([cx_, ytop - h / 2, cz_])
    Fu = B.orient(V, Fu, (V - cen)[Fu].mean(1)); Fug = B.orient(Vg, Fug, (Vg - cen)[Fug].mean(1))
    return uv_part(name, V, Fu, st, paint, "house", GA if mat is None else mat, 1.0, game=lambda a=Vg, b=Fug: (a, b))


CAP_F = FRONT_ARCH["spring"]
for sgn in (-1, 1):
    tag = "l" if sgn < 0 else "r"
    # (n out from the clear edge, d back from the face, radius)
    for k, (n_, d_, r_) in enumerate([(-0.25, 0.56, 0.16), (0.11, 0.31, 0.09), (0.31, 0.11, 0.09)]):
        shaft(f"front_col_{tag}{k}", sgn * (PW + n_), ZF - d_, r_, -0.05, CAP_F, CAP_F, col_pic(CAP_F, half=12.0 if r_ > 0.12 else 8.0),
              GA, 1.0, around=True)
    for k, (n_, d_, r_) in enumerate([(0.58, 0.13, 0.10), (0.08, 0.36, 0.08)]):
        shaft(f"rear_col_{tag}{k}", sgn * (REAR_ARCH["half"] + n_), ZR + d_, r_, -0.05, REAR_ARCH["spring"], REAR_ARCH["spring"],
              col_pic(REAR_ARCH["spring"], half=8.0), GA, 1.0, around=True)
    # a moulded capital block on each shaft where the arch springs (his columns: each shaft has its own, and in a
    # cluster they meet)
    for k, (n_, d_, r_) in enumerate([(-0.25, 0.56, 0.16), (0.11, 0.31, 0.09), (0.31, 0.11, 0.09)]):
        xc, zc, e = sgn * (PW + n_), ZF - d_, r_ + 0.07
        impost(f"front_capital_{tag}{k}", xc - e, xc + e, zc - e, min(zc + e, ZF + 0.03), CAP_F + 0.09, h=0.22, n=8 if QUICK else None)
    for k, (n_, d_, r_) in enumerate([(0.58, 0.13, 0.10), (0.08, 0.36, 0.08)]):
        xc, zc, e = sgn * (REAR_ARCH["half"] + n_), ZR + d_, r_ + 0.06
        impost(f"rear_capital_{tag}{k}", xc - e, xc + e, max(zc - e, ZR - 0.03), zc + e, REAR_ARCH["spring"] + 0.08, h=0.2, n=8 if QUICK else None)

# ---- the crest: his gold scrollwork with the crescent moon over the plum heart, a raised carved piece on the front
# face over the arch's crown; its outline is his gold and plum pixels (columns 360-605, rows 270-395), its relief his
# light and dark, the heart a domed boss
GOLD = B.OnlyFrom(FOUR, nd.binary_erosion(CREST_M, iterations=1), period=(7, 5), reach=80)
_heart = CREST_M & _hp & ((_fh > 320) | (_fh < 12))
_heart_d = nd.distance_transform_edt(nd.binary_fill_holes(_heart))
_rr, _cc = np.nonzero(CREST_M)
_r0, _r1, _c0, _c1 = _rr.min() - 3, _rr.max() + 4, _cc.min() - 3, _cc.max() + 4
def _crest_prof(sd, x, y, e):
    c = x; r = -y
    dome = 0.9 * np.sqrt(np.clip(L.bilinear(_heart_d.astype(np.float32), c, r), 0, 30))
    return np.minimum(sd, 2.5) * 0.9 + dome + 1.2 * L.bilinear(FOUR.relief(0.8, 4.0), c, r)
Vc, Fc = L.slab(CREST_M[_r0:_r1, _c0:_c1], (_r0, _c0), max(1.0, SK * 0.5), _crest_prof)
Vc = np.c_[(Vc[:, 0] - 475.0) / 50.0, (665.0 + Vc[:, 1]) / 50.0, ZF + 0.035 + Vc[:, 2] * 0.02]
def crest_paint(P, N):
    c, r = front_cr(P[:, 0], P[:, 1])
    return GOLD.colour(c, r) * np.where(N[:, 2] < -0.2, 0.55, 1.0)[:, None]
proj_part("crest", Vc, Fc, crest_paint, "house", GA, 1.6, budget=2600)

# ---- the gate block's sides (the short returns between its corners and the towers' round walls), the parapets'
# backs and tops, the walkway
SIDE_STEP = 0.02 * SK
def grey_face(seed, shade=1.0):
    def paint(P2):
        return grey(P2, seed, shade), np.zeros(len(P2))
    return paint
for x_side, tw, nrm in ((BX0, TOWERS["banner"], -1.0), (BX1, TOWERS["broken"], 1.0)):
    zj = np.sqrt(max(tw["R"] ** 2 - (x_side - tw["cx"]) ** 2, 0)) - 0.05
    for zs, tag in ((1.0, "front"), (-1.0, "rear")):
        zo, zp = zs * ZF, zs * (ZF - PAR_T)
        top_end = 8.15 if any(abs(x_side - (a if nrm < 0 else b)) < 0.05 for a, b in (FRONT_MERLONS if zs > 0 else REAR_MERLONS)) else 7.6
        ol = np.array([(zs * zj, -0.3), (zo, -0.3), (zo, top_end), (zp, top_end), (zp, WALK_Y), (zs * zj, WALK_Y)])
        if (zs > 0) == (nrm > 0):
            ol = ol[::-1]
        flat(f"gate_side_{'l' if nrm < 0 else 'r'}_{tag}", ol, [], lambda P, x=x_side: np.c_[np.full(len(P), x), P[:, 1], P[:, 0]],
             [nrm, 0, 0], grey_face(21.0 + nrm + zs), "house", GA, SIDE_STEP, 0.7, game_step=0.6)
# the parapets' back faces (facing the walkway) and the merlon tops
for zs, top, tag in ((1.0, F_TOP, "front"), (-1.0, R_TOP, "rear")):
    zb = zs * (ZF - PAR_T)
    ol = np.r_[[[BX0, WALK_Y], [BX1, WALK_Y]], top]
    flat(f"parapet_{tag}_back", ol, [], lambda P, zb=zb: np.c_[P[:, 0], P[:, 1], np.full(len(P), zb)], [0, 0, -zs],
         grey_face(31.0 + zs, 0.9), "house", GA, SIDE_STEP, 0.6, game_step=0.5)
    Qs = densify(top, 0.02 * SK, closed=False)
    keep = np.r_[True, np.linalg.norm(np.diff(Qs, axis=0), axis=1) > 1e-7]; Qs = Qs[keep]
    n2 = B.outward2d(Qs)                           # outward (up, and out of the merlons' sides)
    na = max(4, int(PAR_T / (0.02 * SK)))
    Po = np.c_[Qs, np.full(len(Qs), zs * ZF)]; Pi = np.c_[Qs, np.full(len(Qs), zb)]
    V, F, s_, tt = B.loft(Po, Pi, na)
    n3 = np.repeat(np.c_[n2, np.zeros(len(n2))], na, 0)
    V = V + n3 * ((0.025 + 0.012 * B.h01(np.round(np.repeat(Qs[:, 0], na) / 0.4), 9.0 + zs)) * np.sin(np.pi * tt))[:, None]
    F = B.orient(V, F, n3[F].mean(1))
    st = np.c_[np.repeat(Qs[:, 0], na) + np.repeat(Qs[:, 1], na) * 0.0, tt * PAR_T + np.repeat(Qs[:, 1], na)]
    Vg, Fg, _, _ = B.loft(np.c_[top, np.full(len(top), zs * ZF)], np.c_[top, np.full(len(top), zb)], 2)
    Fg = B.orient(Vg, Fg, np.repeat(np.c_[B.outward2d(top), np.zeros(len(top))], 2, 0)[Fg].mean(1))
    uv_part(f"parapet_{tag}_caps", V, F, st, lambda st_, z=zs: grey(st_, 41.0 + z), "house", GA, 0.6, game=lambda a=Vg, b=Fg: (a, b))
# the walkway: the gate block's flat top between the parapets and the two towers (flagged stone)
def walk_outline():
    zt = ZF - PAR_T; zb = ZR + PAR_T
    tb, tk = TOWERS["banner"], TOWERS["broken"]
    zb_j = np.sqrt(tb["R"] ** 2 - (BX0 - tb["cx"]) ** 2); zk_j = np.sqrt(tk["R"] ** 2 - (BX1 - tk["cx"]) ** 2)
    zz = np.linspace(-zk_j, zk_j, 13); right = np.c_[tk["cx"] - np.sqrt(tk["R"] ** 2 - zz ** 2), zz]
    zz2 = np.linspace(zb_j, -zb_j, 13); left = np.c_[tb["cx"] + np.sqrt(tb["R"] ** 2 - zz2 ** 2), zz2]
    return np.r_[[[BX0, zb], [BX1, zb]], right, [[BX1, zt], [BX0, zt]], left]
# (the walkway itself is laid after the road, below: it is paved like the road)
print(f"gate block {time.time() - t0:.0f} s")


# ------------------------------------------------------------------ the passage
# Side walls: his LEFT picture is the -X wall (on your left as you walk in from the front), RIGHT the +X wall. Both
# are near-flat elevations: 98 pixels a metre (the floor at row 430 / 943; the corbels where the vault springs, 3.0 m
# up, rows 135 / 648), the stone keeping its own shape. Each window is put where the model's slit window is (in the
# middle of the passage, z -0.05): LEFT column = 975 + 98 (zs - z), RIGHT column = 1327 + 98 (z - zs). His walls are
# drawn longer (six corbels) than the model's passage, so only their middle stretch is used. The ends of his walls
# (the clustered columns) are not used for the walls; the foxgloves at the foot are modelled.
SLIT_PC = {-1: (975.0, 430.0, 1.0), 1: (1327.0, 943.0, -1.0)}       # per wall: window column, floor row, direction of z


def pass_cr(side, z, y):
    c0, r0, sz = SLIT_PC[side]
    return c0 + 98.0 * sz * (SLIT_PASS["z"] - np.asarray(z, float)), r0 - 98.0 * np.asarray(y, float)


def pass_glow_fn(side):
    """His passage walls are lit warm near the ends (the light of the torches beyond them): that warm light glows."""
    def glow(P):
        c, r = pass_cr(side, P[:, 2], P[:, 1])
        C = PASS_W.colour(c, r)
        h_, s_, v_ = hsv(C[None]); h_, s_, v_ = h_[0], s_[0], v_[0]
        return 0.30 * B.smoothstep(0.45, 0.75, v_) * ((h_ > 10) & (h_ < 48)).astype(float)
    return glow


SL_P = slit_sy(SLIT_PASS["w"], SLIT_PASS["y0"], SLIT_PASS["y1"], 0.20, n_side=8)
for side in (-1, 1):
    tag = "l" if side < 0 else "r"
    ol = np.array([(ZRI, -0.05), (ZFI, -0.05), (ZFI, VAULT["spring"]), (ZRI, VAULT["spring"])])
    hole = np.c_[SLIT_PASS["z"] + SL_P[:, 0], SL_P[:, 1]]
    def wpaint(P2, side=side):
        c, r = pass_cr(side, P2[:, 0], P2[:, 1])
        return PASS_W.colour(c, r), PASS_W.bump(c, r, 98.0, P_STONE)
    flat(f"pass_wall_{tag}", ol, [hole], lambda P, side=side: np.c_[np.full(len(P), side * PW), P[:, 1], P[:, 0]],
         [-side, 0, 0], wpaint, "house", PS, 0.012 * SK, 1.0, game_step=0.5, emis=pass_glow_fn(side))
    # the window: a recess 0.3 m deep with his slit's dark glass at the back
    Qf = densify(hole, 0.012 * SK)
    to3 = lambda Q, dx: np.c_[np.full(len(Q), side * (PW + dx)), Q[:, 1], Q[:, 0]]
    V, F, s_, tt = B.loft(to3(Qf, 0.0), to3(Qf, 0.3), max(4, int(0.3 / (0.012 * SK))), closed=True)
    axis_c = np.array([side * (PW + 0.15), (SLIT_PASS["y0"] + SLIT_PASS["y1"]) / 2, SLIT_PASS["z"]])
    F = B.orient(V, F, axis_c - V[F].mean(1))
    Vg, Fg, _, _ = B.loft(to3(hole, 0.0), to3(hole, 0.3), 2, closed=True); Fg = B.orient(Vg, Fg, axis_c - Vg[Fg].mean(1))
    uv_part(f"pass_slit_{tag}_side", V, F, np.c_[s_, tt * 0.3], lambda st_: B.grid_paint(PASS_B, st_[:, 0], st_[:, 1], seed=61.0) * 0.8,
            "house", PS, 0.6, game=lambda a=Vg, b=Fg: (a, b))
    def gpaint(P2, side=side):
        c, r = pass_cr(side, P2[:, 0], P2[:, 1])
        return PASS.colour(c, r), np.zeros(len(P2))
    flat(f"pass_slit_{tag}_glass", hole, [], lambda P, side=side: np.c_[np.full(len(P), side * (PW + 0.3)), P[:, 1], P[:, 0]],
         [-side, 0, 0], gpaint, "house", PS, 0.012 * SK, 0.6, game_step=0.5, emis=0.15)

# The vault: a pointed barrel vault springing 3.0 m up, its crown 5.9 m, laid in courses block by block from his
# passage walls' stone (the same stone), a little darker as his vault is; transverse ribs on corbels (his LEFT and
# RIGHT pictures: six corbels along each wall between the end columns), the end arches on the clustered columns at
# the four corners, and a ridge rib along the crown with carved bosses where the ribs cross it (empty-interior).
_vs = poly_mask(PASS.fg.shape, [[(850, 12), (1470, 12), (1470, 100), (850, 100)]])
_vault_col = np.median(PASS.pic[_vs & _pstone], 0)
_wall_col = np.median(PASS.pic[_pwall & _pstone & ~_pfox], 0)
VAULT_GAIN = np.clip(_vault_col / np.maximum(_wall_col, 1), 0.55, 1.1)
VP, VN = B.pointed_arch(VAULT["half"], VAULT["spring"], VAULT["crown"], n=int(60 / SK * 1.5) + 8)
VS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(VP, axis=0), axis=1))]
RIB_Z = np.linspace(ZFI - 0.17, ZRI + 0.17, 5)       # the end ribs and three between (his walls have six: the passage is shorter)


def vault_paint(st):
    st = np.asarray(st, float)
    return B.grid_paint(PASS_B, st[:, 0], st[:, 1] - ZRI, seed=71.0) * VAULT_GAIN


def build_vault():
    from scipy.interpolate import interp1d
    ns = int(VS[-1] / (0.015 * SK)); nz = int((ZFI - ZRI) / (0.015 * SK))
    sf = np.linspace(0, VS[-1], ns); zf = np.linspace(ZRI, ZFI, nz)
    Pf = interp1d(VS, VP, axis=0)(sf); Nf = L.normalize(interp1d(VS, VN, axis=0)(sf))
    S_, Z_ = np.meshgrid(sf, zf, indexing="ij")
    st = np.c_[S_.ravel(), Z_.ravel()]
    _, hrel = B.grid_paint(PASS_B, st[:, 0], st[:, 1] - ZRI, seed=71.0, relief=True)
    P3 = np.repeat(np.c_[Pf, np.zeros(ns)], nz, 0); P3[:, 2] = Z_.ravel()
    N3 = np.repeat(np.c_[Nf, np.zeros(ns)], nz, 0)
    V = P3 - N3 * hrel[:, None]
    ids = np.arange(ns * nz).reshape(ns, nz)
    a = ids[:-1, :-1]; b_ = ids[1:, :-1]; c = ids[:-1, 1:]; d = ids[1:, 1:]
    F = np.r_[np.c_[a.ravel(), b_.ravel(), c.ravel()], np.c_[b_.ravel(), d.ravel(), c.ravel()]]
    F = B.orient(V, F, -N3[F].mean(1))
    sg = np.linspace(0, VS[-1], 25); zg = np.unique(np.r_[ZRI, RIB_Z, ZFI, np.linspace(ZRI, ZFI, 6)])
    Pg = interp1d(VS, VP, axis=0)(sg); Ng = L.normalize(interp1d(VS, VN, axis=0)(sg))
    Vg = np.c_[np.repeat(Pg, len(zg), 0), np.tile(zg, len(sg))]
    idg = np.arange(len(sg) * len(zg)).reshape(len(sg), len(zg))
    a = idg[:-1, :-1]; b_ = idg[1:, :-1]; c = idg[:-1, 1:]; d = idg[1:, 1:]
    Fg = np.r_[np.c_[a.ravel(), b_.ravel(), c.ravel()], np.c_[b_.ravel(), d.ravel(), c.ravel()]]
    Fg = B.orient(Vg, Fg, -np.repeat(np.c_[Ng, np.zeros(len(sg))], len(zg), 0)[Fg].mean(1))
    uv_part("vault", V, F, st, vault_paint, "house", PS, 0.85, game=lambda a=Vg, b=Fg: (a, b))
build_vault()


def rib_profile(hw, dep):
    return np.array([(0.04, -hw), (-0.55 * dep, -hw), (-0.85 * dep, -0.8 * hw), (-dep, -0.45 * hw), (-dep - 0.025, 0.0),
                     (-dep, 0.45 * hw), (-0.85 * dep, 0.8 * hw), (-0.55 * dep, hw), (0.04, hw)])


def rib_paint(st):
    st = np.asarray(st, float)
    return B.grid_paint(PASS_B, st[:, 0] * 1.4, st[:, 1] * 3.0 + 0.2, seed=81.0, joint=0.25) * np.clip(VAULT_GAIN * 1.18, 0, 1.25)


def build_ribs():
    from scipy.interpolate import interp1d
    Vs, Fs, Ss, Gv, Gf = [], [], [], [], []
    for i, zr in enumerate(RIB_Z):
        end = i in (0, len(RIB_Z) - 1)
        hw, dep = (0.15, 0.20) if end else (0.09, 0.13)
        prof = rib_profile(hw, dep)
        ns = int(VS[-1] / (0.012 * SK)); sf = np.linspace(0, VS[-1], ns)
        Pf = interp1d(VS, VP, axis=0)(sf); Nf = L.normalize(interp1d(VS, VN, axis=0)(sf))
        wf = np.linspace(0, 1, max(9, int(2 * (hw + dep) / (0.01 * SK))))
        warc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]; warc /= warc[-1]
        prf = interp1d(warc, prof, axis=0)(wf)
        V, F, s_, w_, k_ = B.sweep(np.c_[Pf, np.full(ns, zr)], np.c_[Nf, np.zeros(ns)], (0, 0, 1.0), prf)
        Nrep = np.repeat(np.c_[Nf, np.zeros(ns)], len(prf), 0)
        want = -Nrep + np.c_[np.zeros(len(V)), np.zeros(len(V)), np.sign(np.tile(prf[:, 1], ns))] * 0.5
        F = B.orient(V, F, want[F].mean(1))
        Fs.append(F + sum(len(v) for v in Vs)); Vs.append(V); Ss.append(np.c_[s_, w_ + 3.0 * i])
        ng = 25; sg = np.linspace(0, VS[-1], ng)
        Pg = interp1d(VS, VP, axis=0)(sg); Ng = L.normalize(interp1d(VS, VN, axis=0)(sg))
        pg = prof[[0, 1, 3, 4, 5, 7, 8]]
        Vg, Fg, _, _, kg = B.sweep(np.c_[Pg, np.full(ng, zr)], np.c_[Ng, np.zeros(ng)], (0, 0, 1.0), pg)
        wantg = -np.repeat(np.c_[Ng, np.zeros(ng)], len(pg), 0) + np.c_[np.zeros(len(Vg)), np.zeros(len(Vg)), np.sign(np.tile(pg[:, 1], ng))] * 0.5
        Fg = B.orient(Vg, Fg, wantg[Fg].mean(1))
        Gf.append(Fg + sum(len(v) for v in Gv)); Gv.append(Vg)
    # the ridge rib along the crown
    nz = int((ZFI - ZRI) / (0.012 * SK)); zf = np.linspace(ZFI, ZRI, nz)
    prof = rib_profile(0.07, 0.10); wf = np.linspace(0, 1, 13)
    warc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]; warc /= warc[-1]
    prf = interp1d(warc, prof, axis=0)(wf)
    path = np.c_[np.zeros(nz), np.full(nz, VAULT["crown"]), zf]
    V, F, s_, w_, k_ = B.sweep(path, np.tile([0, 1.0, 0], (nz, 1)), (1.0, 0, 0), prf)
    want = np.tile([0, -1.0, 0], (len(V), 1)) + np.c_[np.sign(np.tile(prf[:, 1], nz)), np.zeros(len(V)), np.zeros(len(V))] * 0.5
    F = B.orient(V, F, want[F].mean(1))
    Fs.append(F + sum(len(v) for v in Vs)); Vs.append(V); Ss.append(np.c_[s_, w_ + 40.0])
    pg = prof[[0, 1, 3, 4, 5, 7, 8]]
    Vg, Fg, _, _, _ = B.sweep(np.c_[np.zeros(2), np.full(2, VAULT["crown"]), [ZFI, ZRI]], np.tile([0, 1.0, 0], (2, 1)), (1.0, 0, 0), pg)
    wantg = np.tile([0, -1.0, 0], (len(Vg), 1)) + np.c_[np.sign(np.tile(pg[:, 1], 2)), np.zeros(len(Vg)), np.zeros(len(Vg))] * 0.5
    Fg = B.orient(Vg, Fg, wantg[Fg].mean(1))
    Gf.append(Fg + sum(len(v) for v in Gv)); Gv.append(Vg)
    V, F = np.concatenate(Vs), np.concatenate(Fs); Vg, Fg = np.concatenate(Gv), np.concatenate(Gf)
    uv_part("vault_ribs", V, F, np.concatenate(Ss), rib_paint, "house", PS, 0.9, game=lambda a=Vg, b=Fg: (a, b))
build_ribs()

# the bosses where the ribs cross the ridge: carved rosettes, painted from the empty-interior picture's bosses
BOSS_BOX = (812.0, 200.0, 40.0, 34.0)          # one boss in the empty-interior picture (column, row, width, height)
def boss_paint(st):
    st = np.asarray(st, float)
    c = BOSS_BOX[0] + (0.5 + st[:, 0] / 0.42) * BOSS_BOX[2]; r = BOSS_BOX[1] + (0.5 + st[:, 1] / 0.42) * BOSS_BOX[3]
    return PASSE.colour(np.clip(c, BOSS_BOX[0], BOSS_BOX[0] + BOSS_BOX[2]), np.clip(r, BOSS_BOX[1], BOSS_BOX[1] + BOSS_BOX[3]))
BV, BF, BS, BGV, BGF = [], [], [], [], []
U, Fu = B.sphere_mesh(int(np.clip(24 / SK * 1.5, 8, 24))); Ug, Fug = B.sphere_mesh(4)
for i, zr in enumerate(RIB_Z[1:-1]):
    def place(Uu, zr=zr):
        ang = np.arctan2(Uu[:, 2], Uu[:, 0])
        rr = 0.19 * (1 + 0.22 * np.cos(4 * ang)) * np.sqrt(np.clip(1 - Uu[:, 1] ** 2, 0, 1)) + 0.0
        y = VAULT["crown"] - 0.10 + Uu[:, 1] * 0.09
        return np.c_[np.cos(ang) * rr, y, zr + np.sin(ang) * rr]
    V = place(U); BF.append(Fu + sum(len(v) for v in BV)); BV.append(V); BS.append(np.c_[V[:, 0], V[:, 2] - zr])
    Vg = place(Ug); BGF.append(Fug + sum(len(v) for v in BGV)); BGV.append(Vg)
V = np.concatenate(BV); F = np.concatenate(BF); F = B.orient(V, F, (V - np.c_[np.zeros(len(V)), np.full(len(V), VAULT["crown"] - 0.1), np.repeat(RIB_Z[1:-1], len(U))])[F].mean(1))
Vg = np.concatenate(BGV); Fg = np.concatenate(BGF)
Fg = B.orient(Vg, Fg, (Vg - np.c_[np.zeros(len(Vg)), np.full(len(Vg), VAULT["crown"] - 0.1), np.repeat(RIB_Z[1:-1], len(Ug))])[Fg].mean(1))
uv_part("vault_bosses", V, F, np.concatenate(BS), boss_paint, "house", PS, 1.0, game=lambda a=Vg, b=Fg: (a, b))

# corbels under the middle ribs on each wall (three: his LEFT picture has six along a longer wall; a carved bracket under each rib, columns 1020-1060,
# rows 108-140), painted from that corbel
CORB_BOX = (1022.0, 104.0, 38.0, 38.0)
def corbel_paint(st):
    st = np.asarray(st, float)
    c = CORB_BOX[0] + (0.5 + st[:, 0] / 0.3) * CORB_BOX[2]; r = CORB_BOX[1] + (VAULT["spring"] + 0.02 - st[:, 1]) / 0.40 * CORB_BOX[3]
    return PASS.colour(np.clip(c, CORB_BOX[0], CORB_BOX[0] + CORB_BOX[2]), np.clip(r, CORB_BOX[1], CORB_BOX[1] + CORB_BOX[3]))
CV, CF, CS, GV, GF = [], [], [], [], []
U, Fu = B.cube_mesh(max(3, int(0.3 / (0.012 * SK)))); Ug, Fug = B.cube_mesh(2)
for side in (-1, 1):
    for zr in RIB_Z[1:-1]:
        def place(Uu, side=side, zr=zr):
            t = (Uu[:, 1] + 1) / 2                         # 0 at the bottom, 1 at the top
            out = 0.06 + 0.18 * t ** 0.7                   # it widens upward like an upturned pyramid
            y = VAULT["spring"] - 0.42 + 0.44 * t
            x = side * (PW - (Uu[:, 0] + 1) / 2 * out - 0.0) + side * 0.03
            z = zr + Uu[:, 2] * (0.07 + 0.06 * t)
            return np.c_[x, y, z]
        V = place(U); CF.append(Fu + sum(len(v) for v in CV)); CV.append(V); CS.append(np.c_[V[:, 2] - zr, V[:, 1]])
        Vg = place(Ug); GF.append(Fug + sum(len(v) for v in GV)); GV.append(Vg)
V = np.concatenate(CV); F = np.concatenate(CF); Vg = np.concatenate(GV); Fg = np.concatenate(GF)
cen = lambda W: np.c_[np.sign(W[:, 0]) * (PW + 0.2), np.full(len(W), VAULT["spring"] - 0.5), W[:, 2]]
F = B.orient(V, F, (V - cen(V))[F].mean(1)); Fg = B.orient(Vg, Fg, (Vg - cen(Vg))[Fg].mean(1))
uv_part("pass_corbels", V, F, np.concatenate(CS), corbel_paint, "house", PS, 1.0, game=lambda a=Vg, b=Fg: (a, b))

# clustered columns at the four corners of the passage, carrying the end arches (his LEFT and RIGHT pictures: three
# shafts at each end of each wall), painted like the arches' columns from his FRONT·ENTRY column with its drums, the
# painted light taken out (copied straight from the ends of his LEFT and RIGHT walls they came out as orange stripes)
for side in (-1, 1):
    for front in (True, False):
        zc = ZFI if front else ZRI; sz = 1.0 if front else -1.0
        for k, (dx, dz, r_) in enumerate([(0.14, 0.14, 0.12), (0.08, 0.36, 0.075), (0.36, 0.08, 0.075)]):
            x = side * (PW - dx); z = zc - sz * dz
            shaft(f"pass_col_{'l' if side < 0 else 'r'}{'f' if front else 'b'}{k}", x, z, r_, -0.05, VAULT["spring"], VAULT["spring"],
                  col_pic(VAULT["spring"], half=10.0 if r_ > 0.1 else 7.0), PS, 1.0, around=True)
            e = r_ + 0.06
            impost(f"pass_capital_{'l' if side < 0 else 'r'}{'f' if front else 'b'}{k}", x - e, x + e, z - e, z + e,
                   VAULT["spring"] + 0.06, h=0.2, n=8 if QUICK else None, mat=PS)

# the paving: the empty-interior picture un-perspectived (a warp fitted to the feet of the walls and of the far arch).
# The warp is fitted in the picture's own frame (its passage drawn 5.2 m from the near wall ends to the far arch, at
# z 2.2 and -3.0): the floor is only ever painted from his near floor (floor_fold below), so the model's shorter
# passage keeps his slabs at their own size
_HZF, _HZR = 2.2, -3.0
HP = B.homog_fit([(-PW, _HZF), (PW, _HZF), (-REAR_ARCH["half"], _HZR), (REAR_ARCH["half"], _HZR), (0.0, _HZF), (0.0, _HZR)],
                 [(440, 842), (1236, 842), (702, 686), (972, 686), (838, 842), (837, 686)])
_eh, _es, _ev = hsv(PASSE.img)
_pfl = poly_mask(PASSE.fg.shape, [[(260, 941), (1420, 941), (1236, 842), (972, 690), (702, 690), (440, 842)]])
_pfl &= ~nd.binary_dilation(leafy(_eh, _es, _ev), iterations=3) & (_ev > 0.10)
FLOOR_W = B.OnlyFrom(PASSE, _pfl, period=(41, 23))
# his warm light pool on the floor is evened out most of the way (the paving is repeated, and a repeated pool would
# show); the walls' glow map keeps the warmth near the two ends
_fl = nd.gaussian_filter(np.where(_pfl, FLOOR_W.lum, 0).astype(np.float32), 45) / np.maximum(nd.gaussian_filter(_pfl.astype(np.float32), 45), 1e-3)
_fgain = np.clip(np.median(FLOOR_W.lum[_pfl]) / np.maximum(_fl, 0.05), 0.55, 1.6)
FLOOR_W.pic = np.clip(FLOOR_W.pic * _fgain[..., None] ** 0.8, 0, 255).astype(np.float32)
FLOOR_W.lum = (FLOOR_W.pic @ np.array([0.3, 0.55, 0.15], np.float32)) / 255; FLOOR_W._rel = {}
# only the near part of his floor is used (the passage's front stretch, z 1.0 to 3.2 m), where his perspective
# still gives 40 to 120 pixels a metre along it (further back his slabs are a few pixels deep and would smear)
FL_Z0, FL_Z1, FL_X = 1.0, 3.2, 1.8


def floor_cr(X, Z):
    q = np.c_[X, Z, np.ones(len(X))] @ HP.T
    c, r = q[:, 0] / q[:, 2], q[:, 1] / q[:, 2]
    r = np.where(r > 936, 936 - (r - 936), r)
    return c, r


def floor_fold(X, Z, shift=0.0):
    """Any point of a paved floor -> a point of his near floor: walked back and forth over it, each pass along the
    passage shifted sideways so the repeats do not line up."""
    k = np.floor((Z - FL_Z0 + shift) / (FL_Z1 - FL_Z0))
    Zw = FL_Z0 + tri((Z - FL_Z0 + shift) / (FL_Z1 - FL_Z0)) * (FL_Z1 - FL_Z0)
    Xw = -FL_X + tri((X + FL_X + 1.37 * k) / (2 * FL_X)) * 2 * FL_X
    return floor_cr(Xw, Zw)


def floor_paint(P2):
    c, r = floor_fold(P2[:, 0], P2[:, 1])
    return FLOOR_W.colour(c, r), np.clip(FLOOR_W.bump(c, r, 60.0, [(0.01, 0.08, 0.010), (0.004, 0.02, 0.002)]), -0.008, 0.008)
flat("pass_floor", np.array([(-PW, ZR), (PW, ZR), (PW, ZF), (-PW, ZF)]), [], lambda P: np.c_[P[:, 0], np.zeros(len(P)), P[:, 1]],
     [0, 1.0, 0], floor_paint, "house", PS, 0.012 * SK, 1.0, game_step=0.5)

# the end walls inside: between the vault's outline and each arch's clear opening, facing into the passage
def vault_outline_from_foot(y0):
    return np.r_[[[-PW, y0]], VP, [[PW, y0]]]
FA_C, _ = B.pointed_arch(FRONT_ARCH["half"], FRONT_ARCH["spring"], FRONT_ARCH["crown"], n=40)
RA_C, _ = B.pointed_arch(REAR_ARCH["half"], REAR_ARCH["spring"], REAR_ARCH["crown"], n=40)
ring_f = np.r_[[[-PW, FRONT_ARCH["spring"]]], VP, [[PW, FRONT_ARCH["spring"]]], FA_C[::-1][1:-1]]
ring_r = np.r_[[[-PW, -0.05]], VP, [[PW, -0.05]], [[REAR_ARCH["half"], -0.05]], RA_C[::-1], [[-REAR_ARCH["half"], -0.05]]]
for nm_, ol, zz, nz_ in (("pass_end_front", ring_f, ZFI, -1.0), ("pass_end_rear", ring_r, ZRI, 1.0)):
    flat(nm_, ol, [], lambda P, zz=zz: np.c_[P[:, 0], P[:, 1], np.full(len(P), zz)], [0, 0, nz_],
         lambda P2: (B.grid_paint(PASS_B, P2[:, 0] + 3.0, P2[:, 1], seed=91.0) * 0.92, np.zeros(len(P2))), "house", PS,
         0.015 * SK, 0.8, game_step=0.5)
print(f"passage {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ the rear's bronze brackets
# His REAR view: a bronze T-bracket each side of the arch (columns 1160-1210 and 1390-1428, rows 398-474: 2.2 m
# each side of the middle, 3.8 to 5.35 m up). The gate copy has them replaced by stone; here they are modelled
# and painted from a copy of his REAR view that holds only their bronze.
_bz = (((_fh < 42) | (_fh > 335)) & (_fs > 0.30) & (_fv > 0.22)) & _brk & FOUR.fg
BRONZE_R = B.OnlyFrom(FOUR, nd.binary_opening(_bz, iterations=1), period=(5, 7), reach=60)
for sgn, xc in ((1, (1293.0 - 1185.0) / 50.0), (-1, (1293.0 - 1409.0) / 50.0)):
    pieces = [((xc, 3.95, 5.25), 0.11, 0.05), ((xc, 5.10, 5.22), 0.50, 0.05)]
    BVs, BFs, BGv, BGf = [], [], [], []
    U, Fu = B.cube_mesh(max(3, int(0.3 / (0.01 * SK)))); Ug, Fug = B.cube_mesh(2)
    for (x_, y0_, y1_), w_, d_ in pieces:
        def plc(Uu, x_=x_, y0_=y0_, y1_=y1_, w_=w_, d_=d_):
            q = Uu / (np.sum(np.abs(Uu) ** 8, 1) ** (1 / 8))[:, None]          # softly rounded edges
            return np.c_[x_ + q[:, 0] * w_ / 2, (y0_ + y1_) / 2 + q[:, 1] * (y1_ - y0_) / 2, ZR - 0.005 - (q[:, 2] + 1) / 2 * d_]
        BFs.append(Fu + sum(len(v) for v in BVs)); BVs.append(plc(U)); BGf.append(Fug + sum(len(v) for v in BGv)); BGv.append(plc(Ug))
    # three round bosses down the stem and the hook at its foot
    for yb in (4.1, 4.6, 5.1):
        S, Fs_ = B.sphere_mesh(8)
        BFs.append(Fs_ + sum(len(v) for v in BVs)); BVs.append(np.c_[xc + S[:, 0] * 0.045, yb + S[:, 1] * 0.045, ZR - 0.055 - S[:, 2] * 0.03])
    V = np.concatenate(BVs); F = np.concatenate(BFs); F = B.orient(V, F, (V - np.array([xc, 4.6, ZR + 0.2]))[F].mean(1))
    Vg = np.concatenate(BGv); Fg = np.concatenate(BGf)
    proj_part(f"rear_bracket_{'r' if sgn > 0 else 'l'}", V, F, lambda P, N: BRONZE_R.colour(*rear_cr(P[:, 0], P[:, 1])) * np.where(N[:, 2] > 0.3, 0.6, 1.0)[:, None],
              "house", GA, 0.8, game=lambda a=Vg, b=Fg: (a, b))

# ------------------------------------------------------------------ the tower tops: a flagged roof, a rubble floor
# The banner tower's top is a flat flagged roof 8.2 m up behind its merlons (no picture shows it from above: plain
# stone, block by block, from his tower walls); the broken tower is hollow at its top, 1.5 m deep down to a heap
# of rubble at 7.5 m (a lumpy floor and fallen blocks, the same stone, darker).
for tname in TOWERS:
    T = TOWERS[tname]; r_in = T["R"] + OVER - PARA
    th = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    ol = np.c_[T["cx"] + r_in * np.sin(th), r_in * np.cos(th)]
    if tname == "banner":
        flat("banner_roof", ol, [], lambda P, y=T["floor"]: np.c_[P[:, 0], np.full(len(P), y), P[:, 1]], [0, 1.0, 0],
             lambda P2: (B.grid_paint(GREY_B, P2[:, 0] * 1.3, P2[:, 1] * 1.3, seed=101.0) * 0.85, np.zeros(len(P2))), "house", TH,
             0.03 * SK, 0.3, game_step=0.6)
    else:
        cxb = T["cx"]
        def rub_h(P2, cxb=cxb, r_in=r_in):
            rr = np.hypot(P2[:, 0] - cxb, P2[:, 1])
            return (0.10 + 0.08 * np.sin(P2[:, 0] * 4.1 + 1.0) * np.sin(P2[:, 1] * 3.3) + 0.05 * np.sin(P2[:, 0] * 9.0 + P2[:, 1] * 7.0)) \
                * B.smoothstep(r_in, r_in - 0.4, rr) + 0.12 * B.smoothstep(r_in - 0.6, r_in, rr)
        def rub_paint(P2, f=rub_h):
            C, hr = B.grid_paint(GREY_B, P2[:, 0] * 2.1, P2[:, 1] * 2.3, seed=111.0, relief=True)
            return C * 0.68, f(P2) + hr * 2.0
        p = flat("broken_rubble_floor", ol, [], lambda P, y=T["floor"]: np.c_[P[:, 0], np.full(len(P), y), P[:, 1]], [0, 1.0, 0],
                 rub_paint, "house", TH, 0.02 * SK, 0.35, game_step=0.35)
        def rub_game(ol=ol, y=T["floor"], f=rub_h):
            Pg, Fg = B.face2d(ol, [], 0.35); Vg = np.c_[Pg[:, 0], y + f(Pg), Pg[:, 1]]
            return Vg, B.orient(Vg, Fg, [0, 1.0, 0])
        p.game = rub_game
print(f"tower tops {time.time() - t0:.0f} s")


# ------------------------------------------------------------------ stones: fallen blocks, rubble (from the main painting)
# The main painting's fallen blocks at the foot (four of them, their stone and moss only) paint every loose block
# and rubble stone, along each block's own three axes.
_hM, _sM, _vM = hsv(MAIN.img)
RUB_BOXES = [(308.0, 812.0, 80.0, 55.0), (395.0, 842.0, 52.0, 40.0), (355.0, 870.0, 38.0, 28.0), (558.0, 884.0, 48.0, 36.0)]
_rubm = poly_mask(MAIN.fg.shape, [[(c, r), (c + w, r), (c + w, r + h), (c, r + h)] for c, r, w, h in RUB_BOXES])
RUB = B.OnlyFrom(MAIN, MAIN.fg & _rubm & ~leafy(_hM, _sM, _vM) & (_vM > 0.16), period=(31, 23))
M_PPM = 60.0                                    # the main painting: pixels a metre at the foot


def block_tri(pic, box, dims, P, N, seed, relief=None, k=4):
    """Paint a block from one box of the rubble copy along the block's own three axes (as the watchtower does)."""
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


def stone_block(name, centre, Rm, dims, seed, box, node="props", mat=None, weight=0.5, budget=120):
    """A fallen block: a box with softly rounded edges, two to four corners knocked off, a little uneven, its
    stone's light and dark raised as relief."""
    mat = GR if mat is None else mat
    rng = np.random.default_rng(seed)
    dims = np.asarray(dims, float); e = dims / 2
    n = int(np.clip(max(dims) / (0.03 * SK), 8, 60))
    U, F = B.cube_mesh(n)
    q = U / (np.sum(np.abs(U) ** 6, 1) ** (1 / 6))[:, None] * e
    for _ in range(rng.integers(2, 5)):
        nc = L.normalize((rng.choice([-1.0, 1.0], 3) + rng.normal(0, 0.35, 3))[None])[0]
        d = np.abs(nc) @ e - rng.uniform(0.12, 0.30) * min(dims)
        ex = q @ nc - d; m = ex > 0; q[m] -= ex[m, None] * nc
    q += L.normalize(U) * (0.018 * min(dims) * B.noise3(q, seed, f=0.8))[:, None]
    Nl = L.vertex_normals(q, F)
    _, hgt = block_tri(RUB, box, dims, q, Nl, seed, relief=[(0.012, 0.08, 0.02), (0.004, 0.02, 0.004)])
    q = q + Nl * hgt[:, None]
    V = q @ Rm.T + np.asarray(centre, float)
    c_ = np.asarray(centre, float)
    p = add(name, V, F, np.zeros((len(V), 3)), node, mat, weight, budget=budget)
    p.paint3d = lambda P, N, c_=c_, Rm=Rm: block_tri(RUB, box, dims, (P - c_) @ Rm, N @ Rm, seed)[0]
    p.C = p.paint3d(V, L.vertex_normals(V, F))
    return p


_rubble_rng = np.random.default_rng(23)
for i, (cx_, cz_, n_) in enumerate([(TOWERS["broken"]["cx"], 0.0, 9)]):
    k = 0
    while k < n_:
        a = _rubble_rng.uniform(0, 2 * np.pi); r = _rubble_rng.uniform(0.2, 1.3); s = _rubble_rng.uniform(0.22, 0.42)
        c = np.array([cx_ + r * np.sin(a), TOWERS["broken"]["floor"] + 0.12 + 0.2 * s, r * np.cos(a)])
        stone_block(f"top_rubble{k}", c, B.rot_y(_rubble_rng.uniform(0, 360)) @ B.rot_x(_rubble_rng.uniform(-20, 20)),
                    (s * 1.3, s * 0.7, s), 500 + k, RUB_BOXES[k % 4], node="house", mat=TH, weight=0.3, budget=60)
        k += 1


# ------------------------------------------------------------------ the two stubs of ruined curtain wall
# Each runs back and out from its tower (his FRONT, side and REAR views agree on how far: about 4.1 m out to the
# side and 5.4 m back for the left one), 0.8 m thick. Its outer face (toward the front and the side) is painted
# from his side view, where it is seen nearly face on (LEFT for the left stub, RIGHT for the right one, 72.3
# pixels a metre, the ground at row 770); its stepped, broken top and its window are read from that view's
# outline (the top edge column by column, the window where his background shows through the wall), so the hole
# and the painted window match. Its back face is painted from his REAR view where that view shows it, and
# elsewhere copies the outer face's stone at the same place; the tops, steps, ends and the window's sides are plain
# stone block by block. Their directions (the left one 52 degrees back from the side, the right one 60) are set so
# they reach as far out in the FRONT view and as far back in the side views as his pictures draw them, as near as
# one straight wall can, and meet each tower clear of its slit windows.
STUB_T = 0.8
STUBS = {"left": dict(tower="banner", ang=-142.0, side_col=lambda z: 503.5 + 72.3 * z),
         "right": dict(tower="broken", ang=150.0, side_col=lambda z: 1264.5 - 72.3 * z)}
_rear_stub = poly_mask(FOUR.fg.shape, [[(1615, 360), (1774, 360), (1774, 700), (1615, 700)], [(880, 360), (1010, 360), (1010, 700), (880, 700)]])
_rear_win = nd.binary_dilation((_fv < 0.24) & _rear_stub & FOUR.fg, iterations=3) | (~FOUR.fg & _rear_stub)
REAR_OKW = nd.gaussian_filter((_rear_stub & FOUR.fg & ~_rear_win).astype(np.float32), 2.0)


def stub_geom(S):
    T = TOWERS[S["tower"]]
    d = np.array([np.sin(S["ang"] * D2R), np.cos(S["ang"] * D2R)])
    n = np.array([d[1], -d[0]]);  n = n if n[1] > 0 else -n            # the outer face looks toward the front
    return T, d, n


def stub_world(S, Q, off):
    T, d, n = stub_geom(S)
    t, y = Q[:, 0], Q[:, 1]
    return np.c_[T["cx"] + d[0] * t + n[0] * off, y, d[1] * t + n[1] * off]


def trace_stub(S):
    """The stub's top, column by column in his side view, and its window (the background showing through)."""
    T, d, n = stub_geom(S)
    ts = np.arange(1.6, 9.0, 0.05); ys = []
    for t in ts:
        z = d[1] * t + n[1] * STUB_T / 2
        col = int(round(S["side_col"](z)))
        if col < 0 or col >= SIDE.W:
            ys.append(np.nan); continue
        colm = SIDE.fg[395:762, col]
        i = np.nonzero(colm)[0]
        ys.append((770.0 - (395 + i[0])) / 72.3 if len(i) else np.nan)
    ys = np.array(ys)
    tower_edge = abs(S["side_col"](0.0) - S["side_col"](T["R"] * 1.0)) / 72.3          # hidden behind the tower there
    vis = np.abs(d[1] * ts + n[1] * STUB_T / 2) > T["R"] + 0.5
    first = np.nonzero(vis & ~np.isnan(ys))[0][0]
    ys[:first] = ys[first]
    end = first + np.nonzero(np.isnan(ys[first:]) | (ys[first:] < 0.75))[0][0]
    ts, ys = ts[:end], ys[:end]
    ys = nd.median_filter(ys, 3, mode="nearest")
    ys = np.round(ys / 0.05) * 0.05
    # the window: the biggest patch of background inside the stub's own stretch of the view
    c_lo = int(min(S["side_col"](d[1] * ts[first]), S["side_col"](d[1] * ts[-1])))
    c_hi = int(max(S["side_col"](d[1] * ts[first]), S["side_col"](d[1] * ts[-1])))
    sub = ~SIDE.fg[380:765, c_lo:c_hi]
    lab, nl = nd.label(sub); best = None
    for k in range(1, nl + 1):
        rr, cc = np.nonzero(lab == k)
        if rr.min() > 0 and cc.min() > 0 and cc.max() < sub.shape[1] - 1 and rr.max() < sub.shape[0] - 1 and len(rr) > 300:
            if best is None or len(rr) > best[0]:
                best = (len(rr), cc.min() + c_lo, cc.max() + c_lo, rr.min() + 380, rr.max() + 380)
    _, c0w, c1w, r0w, r1w = best
    z0w = (c0w - S["side_col"](0.0)) / (S["side_col"](1.0) - S["side_col"](0.0)); z1w = (c1w - S["side_col"](0.0)) / (S["side_col"](1.0) - S["side_col"](0.0))
    t0w, t1w = sorted([(z0w - n[1] * STUB_T / 2) / d[1], (z1w - n[1] * STUB_T / 2) / d[1]])
    win = dict(t=(t0w + t1w) / 2, w=(t1w - t0w), y0=(770.0 - r1w) / 72.3, y1=(770.0 - r0w) / 72.3)
    return ts, ys, win


def stepped(ts, ys):
    """A stepped outline from the traced top: level runs joined by upright steps half way between samples."""
    pts = [(ts[0], ys[0])]
    for i in range(1, len(ts)):
        if ys[i] != ys[i - 1]:
            tm = (ts[i] + ts[i - 1]) / 2
            pts += [(tm, ys[i - 1]), (tm, ys[i])]
    pts.append((ts[-1] + 0.025, ys[-1]))
    return np.array(pts)


STUB_INFO = {}
for sname, S in STUBS.items():
    T, d, n = stub_geom(S)
    ts, ys, win = trace_stub(S)
    ts0 = T["R"] - 0.25
    top = stepped(np.r_[ts0, ts[ts > ts0]], np.r_[ys[0], ys[ts > ts0]])
    t1 = top[-1, 0]
    ol = np.r_[[[ts0, -0.3], [t1, -0.3]], top[::-1]]                      # foot, the end, then back along the top
    sw = slit_sy(win["w"], win["y0"], win["y1"], win["w"] * 0.62, n_side=8)
    hole = np.c_[win["t"] + sw[:, 0], sw[:, 1]]
    STUB_INFO[sname] = dict(t0=round(float(ts0), 2), t1=round(float(t1), 2), top_max=round(float(ys.max()), 2),
                            window=dict((k, round(float(v), 2)) for k, v in win.items()))
    print("  top:", " ".join(f"{a:.2f}:{b:.2f}" for a, b in top[::2]))
    print(f"  stub {sname}: t {ts0:.2f}..{t1:.2f}, top {ys.max():.2f} m, window t {win['t']:.2f} w {win['w']:.2f} y {win['y0']:.2f}..{win['y1']:.2f}")

    def out_paint(P2, S=S):
        W3 = stub_world(S, P2, STUB_T / 2)
        y = P2[:, 1]; yy = np.where(y < 0.5, 1.0 - y, y)
        c, r = S["side_col"](W3[:, 2]), 770.0 - 72.3 * yy
        leaf = L.bilinear(LEAF_SIDE, c, r)
        return TW_SIDE.colour(c, r), TW_SIDE.bump(c, r, 72.3, STONE) + 0.07 * leaf ** 0.7

    def in_paint(P2, S=S, op=out_paint):
        W3 = stub_world(S, P2, -STUB_T / 2)
        y = P2[:, 1]; yy = np.where(y < 0.5, 1.0 - y, y)
        c, r = rear_cr(W3[:, 0], yy)
        w = np.clip(L.bilinear(REAR_OKW, c, r) * 1.4 - 0.2, 0, 1)
        Co, ho = op(P2)
        return Co * (1 - w[:, None]) + FOUR.colour(c, r) * w[:, None], ho * (1 - w) + FOUR.bump(c, r, 50.0, STONE) * w

    flat(f"stub_{sname}_out", ol, [hole], lambda P, S=S: stub_world(S, P, STUB_T / 2), [n[0], 0, n[1]], out_paint, "house", TL,
         0.012 * SK, 1.0, game_step=0.45)
    flat(f"stub_{sname}_back", ol, [hole], lambda P, S=S: stub_world(S, P, -STUB_T / 2), [-n[0], 0, -n[1]], in_paint, "house", TL,
         0.015 * SK, 0.6, game_step=0.45)
    # the top, its steps and the end: from the outer face to the back, plain stone
    Qs = np.r_[[[t1, -0.3]], densify(np.r_[[[t1, -0.3]], top[::-1]], 0.02 * SK, closed=False)[1:]]
    keep = np.r_[True, np.linalg.norm(np.diff(Qs, axis=0), axis=1) > 1e-7]; Qs = Qs[keep]
    na = max(4, int(STUB_T / (0.02 * SK)))
    V, F, s_, tt = B.loft(stub_world(S, Qs, STUB_T / 2), stub_world(S, Qs, -STUB_T / 2), na)
    n2 = B.outward2d(Qs)                           # outward: up off the top and steps, out of the end
    n3 = np.repeat(np.c_[n2[:, 0] * d[0], n2[:, 1], n2[:, 0] * d[1]], na, 0)
    V = V + n3 * (0.012 * np.sin(np.pi * tt) * B.h01(np.round(s_ / 0.45), 3.0 + len(sname)))[:, None]
    F = B.orient(V, F, n3[F].mean(1))
    tg = np.r_[[[t1, -0.3]], top[::-1]]
    Vg, Fg, _, _ = B.loft(stub_world(S, tg, STUB_T / 2), stub_world(S, tg, -STUB_T / 2), 2)
    ng = B.outward2d(tg)
    Fg = B.orient(Vg, Fg, np.repeat(np.c_[ng[:, 0] * d[0], ng[:, 1], ng[:, 0] * d[1]], 2, 0)[Fg].mean(1))
    uv_part(f"stub_{sname}_caps", V, F, np.c_[s_, tt * STUB_T], lambda st_, k=len(sname): grey(st_, 120.0 + k, 0.92), "house", TL, 0.5,
            game=lambda a=Vg, b=Fg: (a, b))
    # the window's sides
    Qh = densify(hole, 0.015 * SK)
    V, F, s_, tt = B.loft(stub_world(S, Qh, STUB_T / 2), stub_world(S, Qh, -STUB_T / 2), max(4, int(STUB_T / (0.015 * SK))), closed=True)
    ctr = stub_world(S, np.array([[win["t"], (win["y0"] + win["y1"]) / 2]]), 0.0)[0]
    F = B.orient(V, F, ctr - V[F].mean(1))
    Vg, Fg, _, _ = B.loft(stub_world(S, hole, STUB_T / 2), stub_world(S, hole, -STUB_T / 2), 2, closed=True)
    Fg = B.orient(Vg, Fg, ctr - Vg[Fg].mean(1))
    uv_part(f"stub_{sname}_window", V, F, np.c_[s_, tt * STUB_T], lambda st_, k=len(sname): grey(st_, 130.0 + k, 0.8), "house", TL, 0.5,
            game=lambda a=Vg, b=Fg: (a, b))
    # fallen blocks at its end, off to the side of it (rubble)
    rng = np.random.default_rng(31 + len(sname))
    for k in range(5):
        tt_ = t1 + rng.uniform(-0.6, 0.9); off = rng.uniform(-1.4, 1.4); s = rng.uniform(0.3, 0.6)
        c = stub_world(S, np.array([[tt_, 0.0]]), off)[0]; c[1] = 0.12 * s
        stone_block(f"stub_{sname}_rubble{k}", c, B.rot_y(rng.uniform(0, 360)) @ B.rot_x(rng.uniform(-12, 12)),
                    (s * 1.4, s * 0.7, s), 700 + 10 * len(sname) + k, RUB_BOXES[k % 4], node="ground", weight=0.6, budget=70)
print(f"wall stubs {time.time() - t0:.0f} s")


# ------------------------------------------------------------------ the portcullis (its own node)
# His FRONT view (at four times size): eight upright bars 0.475 m apart (columns 390 to 554; his lattice sits 3
# pixels left of the arch's middle, so it is read from column 472 as its middle), cross straps (his rows 410, 437,
# 464, 493: 5.10, 4.56, 4.01, 3.44 m up, a fifth hidden under the crown), a gold rivet at every crossing, and a
# metal spike under every bar, tips at row 522 (2.86 m up). Made as an iron grid: the upright and the cross bars
# are the same 10 cm square section in one plane, 0.475 m apart both ways, so the holes are square (his straps are
# drawn a little wider than his bars and 0.55 m apart: the grid is evened out so it reads as a lattice, not as a
# timber frame), the bottom cross bar where his is (3.44 m). It hangs in a slot in the front arch's soffit, 0.65 m
# behind the arch's face, stuck where his picture has it; its top (6.2 m, inside the masonry over the arch) is the
# node's origin, so a game can slide it up and down. The bars are painted from a copy of his FRONT view holding
# only the lattice's iron (its darker, unlit pixels: no gaps, no rivets, no arch stone), the rivets from a copy
# holding only his bright gold rivets, the spikes from one holding only his pale spikes.
PORT_X = (np.arange(8) - 3.5) * 0.475
PORT_Y = [3.44 + 0.475 * k for k in range(6)]        # 3.44 ... 5.815 (the top one inside the wall over the arch)
PORT_TOP, SPIKE_TIP, BAR_FOOT = 6.2, 2.86, 3.26
PORT_W = 0.10                                         # every bar: 10 cm square
_clear_px = np.c_[475.0 + 50.0 * FA_C[:, 0], 665.0 - 50.0 * FA_C[:, 1]]
_clear_px = np.r_[_clear_px, [[575.0, 530.0], [375.0, 530.0]]]
_port_m = poly_mask(FOUR.fg.shape, [_clear_px.tolist()])
_port_m = nd.binary_erosion(_port_m, iterations=3) & FOUR.fg
_rivet_m = _port_m & (_fv > 0.55) & (_fs > 0.30) & (_fh > 18) & (_fh < 55)
_spike_m = _port_m & poly_mask(FOUR.fg.shape, [[(380, 500), (570, 500), (570, 523), (380, 523)]]) & (_fv > 0.40)
_iron_m = _port_m & (_fv > 0.19) & (_fv < 0.56) & ~nd.binary_dilation(_rivet_m, iterations=2) & \
    ~poly_mask(FOUR.fg.shape, [[(380, 498), (570, 498), (570, 530), (380, 530)]])
IRON = B.OnlyFrom(FOUR, _iron_m, period=(24, 27), reach=200)
RIVET = B.OnlyFrom(FOUR, _rivet_m, period=(5, 5), reach=200)
SPIKE = B.OnlyFrom(FOUR, _spike_m, period=(13, 7), reach=120)
print(f"  portcullis copies: iron {_iron_m.sum()} px, rivets {_rivet_m.sum()} px, spikes {_spike_m.sum()} px")


def port_cr(x, y):
    return 472.0 + 50.0 * np.asarray(x, float), 665.0 - 50.0 * np.asarray(y, float)


def port_paint(zfront, src=None, back=0.78):
    src = src or IRON
    def paint(P, N):
        c, r = port_cr(P[:, 0], P[:, 1])
        return src.colour(c, r) * np.where(N[:, 2] < -0.3, back, 1.0)[:, None]
    return paint


PIVOTS_U4 = {"portcullis": (0.0, PORT_TOP, ZPORT)}
bar_step = 0.008 * SK
for i, xb in enumerate(PORT_X):
    V, F, al, ar, game_b, _ = B.beam([(xb, BAR_FOOT, ZPORT), (xb, PORT_TOP, ZPORT)], PORT_W, PORT_W, up=(0, 0, 1.0), step=bar_step,
                                     rough=0.03, seed=200 + i)
    c, r = port_cr(V[:, 0], V[:, 1])
    V = V + L.vertex_normals(V, F) * IRON.bump(c, r, 50.0, [(0.006, 0.04, 0.003)])[:, None]
    proj_part(f"portcullis_bar{i}", V, F, port_paint(ZPORT + 0.05), "portcullis", PR, 1.4, game=game_b)
    # the spike under it: a four-sided point, its foot the bar's own size
    m = 12
    a_ = np.linspace(0, 2 * np.pi, 4, endpoint=False) + np.pi / 4
    ys_ = np.linspace(BAR_FOOT + 0.03, SPIKE_TIP, m)
    rr_ = 0.062 * (1 - (BAR_FOOT - ys_) / (BAR_FOOT - SPIKE_TIP)) ** 1.15
    rr_[0] = 0.062
    ring = lambda r, y: np.c_[xb + r * np.cos(a_), np.full(4, y), ZPORT + r * np.sin(a_)]
    SP = np.concatenate([ring(r, y) for r, y in zip(rr_, ys_)])
    SF = []
    for j in range(m - 1):
        for q in range(4):
            a0, a1 = j * 4 + q, j * 4 + (q + 1) % 4; b0, b1 = a0 + 4, a1 + 4
            SF += [(a0, b0, a1), (a1, b0, b1)]
    SF += [(0, 1, 2), (0, 2, 3)]
    SF = np.array(SF); SP = np.r_[SP, [[xb, SPIKE_TIP - 0.005, ZPORT]]]
    SF = np.r_[SF, [[(m - 1) * 4 + q, len(SP) - 1, (m - 1) * 4 + (q + 1) % 4] for q in range(4)]]
    SF = B.orient(SP, SF, (SP - np.c_[np.full(len(SP), xb), SP[:, 1], np.full(len(SP), ZPORT)])[SF].mean(1) + np.array([0, -0.01, 0]))
    def g_spike(SP=SP):
        return SP[[0, 1, 2, 3, len(SP) - 1]], np.array([[0, 4, 1], [1, 4, 2], [2, 4, 3], [3, 4, 0], [0, 1, 2], [0, 2, 3]])
    proj_part(f"portcullis_spike{i}", SP, SF, port_paint(ZPORT + 0.05, SPIKE, 0.85), "portcullis", PR, 0.8, game=g_spike)
for j, ys in enumerate(PORT_Y):
    V, F, al, ar, game_s, _ = B.beam([(PORT_X[0] - 0.24, ys, ZPORT), (PORT_X[-1] + 0.24, ys, ZPORT)], PORT_W, PORT_W, up=(0, 1.0, 0),
                                     step=bar_step, rough=0.03, seed=300 + j)
    c, r = port_cr(V[:, 0], V[:, 1])
    V = V + L.vertex_normals(V, F) * IRON.bump(c, r, 50.0, [(0.006, 0.04, 0.003)])[:, None]
    proj_part(f"portcullis_cross{j}", V, F, port_paint(ZPORT + 0.05), "portcullis", PR, 1.4, game=game_s)
# a gold rivet, a low dome, on both faces of every crossing
RV, RF, RGV, RGF = [], [], [], []
Sv, Sf = B.sphere_mesh(int(np.clip(10 / SK * 1.5, 6, 12)))
for ys in PORT_Y:
    for xb in PORT_X:
        for fz in (1.0, -1.0):
            RF.append(Sf + sum(len(v) for v in RV))
            RV.append(np.c_[xb + Sv[:, 0] * 0.036, ys + Sv[:, 1] * 0.036, ZPORT + fz * (PORT_W / 2 - 0.006) + Sv[:, 2] * 0.024])
            g4 = np.array([[xb - 0.03, ys, ZPORT + fz * 0.042], [xb, ys + 0.03, ZPORT + fz * 0.042], [xb + 0.03, ys, ZPORT + fz * 0.042],
                           [xb, ys - 0.03, ZPORT + fz * 0.042], [xb, ys, ZPORT + fz * 0.068]])
            RGF.append(np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]) + sum(len(v) for v in RGV)); RGV.append(g4)
V = np.concatenate(RV); F = np.concatenate(RF)
cen_r = np.c_[np.round((V[:, 0] - PORT_X[0]) / 0.475) * 0.475 + PORT_X[0], np.round((V[:, 1] - PORT_Y[0]) / 0.475) * 0.475 + PORT_Y[0], np.full(len(V), ZPORT)]
F = B.orient(V, F, (V - cen_r)[F].mean(1))
Vg = np.concatenate(RGV); Fg = np.concatenate(RGF)
cen_g = np.c_[np.round((Vg[:, 0] - PORT_X[0]) / 0.475) * 0.475 + PORT_X[0], np.round((Vg[:, 1] - PORT_Y[0]) / 0.475) * 0.475 + PORT_Y[0], np.full(len(Vg), ZPORT)]
Fg = B.orient(Vg, Fg, (Vg - cen_g)[Fg].mean(1))
proj_part("portcullis_rivets", V, F, lambda P, N: RIVET.colour(*port_cr(P[:, 0], P[:, 1])) * np.where(N[:, 2] < -0.3, 0.85, 1.0)[:, None],
          "portcullis", PR, 0.9, game=lambda a=Vg, b=Fg: (a, b))
print(f"portcullis {time.time() - t0:.0f} s")


# ------------------------------------------------------------------ the banner (its own node) and its pole
# His FRONT view: a bronze pole with round finials (columns 157 to 296, row 302: 6.4 to 3.6 m left of the middle,
# 7.25 m up) held out from the banner tower on two brackets, and from it the banner: plum cloth, gold border and
# fleur-de-lis, a V-shaped end, below it pale worn cloth torn into tails with gaps between them. The cloth is a
# thin sheet cut to his outline (the traced outline, its holes and the gaps between the tails are real gaps), hung
# 0.4 m in front of the tower (his LEFT view: 2.3 m in front of the tower's middle), with soft upright folds that
# grow toward its foot. Both faces are painted from a copy of his FRONT view holding only the cloth (the back the
# same weave seen from behind, darker); its origin is on the pole, so a game can make it sway.
BAN_Z, POLE_Y = 2.42, 7.25
_bm = BANNER_M.copy(); _bm[301:313, 181:267] = True              # the top hem reaches up round the pole
_brr, _bcc = np.nonzero(_bm)
_b0r, _b1r, _b0c, _b1c = _brr.min() - 3, _brr.max() + 4, _bcc.min() - 3, _bcc.max() + 4
Vb, Fb = L.slab(_bm[_b0r:_b1r, _b0c:_b1c], (_b0r, _b0c), max(0.5, 0.42 * SK), lambda sd, x, y, e: np.minimum(sd, 1.2) * 0.28 + 0.06)
bx = (Vb[:, 0] - 475.0) / 50.0; by = (665.0 + Vb[:, 1]) / 50.0
amp = 0.018 + 0.05 * B.smoothstep(6.8, 2.2, by)
fold = amp * np.sin((bx + 5.0) / 0.40 * 2 * np.pi + 0.7) + 0.5 * amp * np.sin((bx + 5.0) / 0.17 * 2 * np.pi + 2.0 + by * 0.8)
billow = 0.05 * np.sin(np.clip((bx + 5.92) / 1.76, 0, 1) * np.pi) * B.smoothstep(7.1, 5.5, by)
BAN_V = np.c_[bx, by, BAN_Z + Vb[:, 2] / 50.0 + fold + billow]


def banner_paint(P, N):
    c, r = front_cr(P[:, 0], P[:, 1])
    return CLOTH.colour(c, r) * np.where(N[:, 2] < 0, 0.72, 1.0)[:, None]


proj_part("banner", BAN_V, Fb, banner_paint, "banner", PR, 1.5, game=lambda: L.simplify(BAN_V, Fb, 3200))
PIVOTS_U4["banner"] = (-5.02, POLE_Y, BAN_Z)
# the pole, its finials and the two brackets back to the tower wall: bronze, from his pole
_pole_m = poly_mask(FOUR.fg.shape, [[(POLE_PIC["c0"], POLE_PIC["row"] - 8), (POLE_PIC["c1"], POLE_PIC["row"] - 8), (POLE_PIC["c1"], POLE_PIC["row"] + 8),
                                     (POLE_PIC["c0"], POLE_PIC["row"] + 8)]]) & (_fh > 15) & (_fh < 55) & (_fs > 0.30) & (_fv > 0.30)
POLE_B = B.OnlyFrom(FOUR, _pole_m, period=(9, 3), reach=60)
px0, px1 = (POLE_PIC["c0"] + 12 - 475.0) / 50.0, (POLE_PIC["c1"] - 12 - 475.0) / 50.0
pole_paint = lambda P, N: POLE_B.colour(475.0 + 50.0 * P[:, 0], POLE_PIC["row"] - 25.0 * (P[:, 1] - POLE_Y))
V, F = L.tube(np.c_[np.linspace(px0, px1, 60), np.full(60, POLE_Y), np.full(60, BAN_Z)], 0.045, n_around=24, up=(0, 1.0, 0))
PV, PF = [V], [F]
for xe in (px0 - 0.08, px1 + 0.08):
    Sv, Sf = B.sphere_mesh(14); PF.append(Sf + sum(len(v) for v in PV)); PV.append(np.c_[xe + Sv[:, 0] * 0.09, POLE_Y + Sv[:, 1] * 0.09, BAN_Z + Sv[:, 2] * 0.09])
T_b = TOWERS["banner"]
for xa in (-5.62, -4.0):
    zw = np.sqrt(T_b["R"] ** 2 - (xa - T_b["cx"]) ** 2) - 0.08
    V2, F2 = L.tube(np.c_[np.full(10, xa), np.full(10, POLE_Y), np.linspace(zw, BAN_Z, 10)], 0.032, n_around=16, up=(0, 1.0, 0))
    PF.append(F2 + sum(len(v) for v in PV)); PV.append(V2)
V = np.concatenate(PV); F = np.concatenate(PF)
proj_part("banner_pole", V, F, pole_paint, "props", PR, 0.8, budget=420)
print(f"banner {time.time() - t0:.0f} s")


# ------------------------------------------------------------------ the ground: grass, the road, foxgloves, blocks
# The grassy base reaches 10 m in front of the gate and 7 m behind it and round the towers and the stubs, with
# rounded corners and a slightly wandering edge (his base is an island of turf, not a sheet). It is painted from a
# copy of the main painting's ground at the foot of the left tower and the left stub: his grass, moss, the dark
# soil between and the fallen petals (his loose blocks, paving and foxgloves taken out and replaced by the ground
# next to them). One band of it, 640 by 50 pixels running along the slope of his ground's edge (11 m along, about
# 1.9 m deep at this scale), is laid over the whole base in a seamless blend: four copies of the band, each faded
# out at its own edges and each row of bands slid along by a different amount, so no copy's edge, mirror or
# repeat line shows (the first build folded one box of grass back and forth and showed big mirrored X marks).
# The band's light is evened out first. The relief is the grass's own light and dark, a few low humps away from
# the road and moss mounds at the towers' feet. The road (4.4 m wide) runs through the gate, paved with the
# passage's paving (his empty-interior picture, un-perspectived), level with the passage floor.
_ri, _ci = np.indices(MAIN.fg.shape)
_gfoot = (_ri > 800) & (_ri < 985) & (_ci > 20) & (_ci < 760)
_olive = (_hM >= 38) & (_hM < 130) & (_sM > 0.28) & (_vM > 0.12)
_flw = (_hM > 245) & (_hM <= 310) & (_sM > 0.20) & (_vM > 0.38)                  # foxgloves and fallen wisteria
_stn = nd.binary_dilation(nd.binary_opening((_vM > 0.30) & ((_hM >= 300) | (_hM < 20)) & ~_olive, iterations=2), iterations=3)
_grass = MAIN.fg & nd.binary_erosion(MAIN.fg, iterations=4) & _gfoot & ~_stn & ~nd.binary_dilation(_flw, iterations=1)
GRASS = B.OnlyFrom(MAIN, _grass, period=(23, 17), reach=300)
_gl = nd.gaussian_filter(np.where(_grass, GRASS.lum, 0).astype(np.float32), 40) / np.maximum(nd.gaussian_filter(_grass.astype(np.float32), 40), 1e-3)
_ggain = np.clip(np.median(GRASS.lum[_grass]) / np.maximum(_gl, 0.03), 0.6, 1.7)
GRASS.pic = np.clip(GRASS.pic * _ggain[..., None] ** 0.8, 0, 255).astype(np.float32)
GRASS.lum = (GRASS.pic @ np.array([0.3, 0.55, 0.15], np.float32)) / 255; GRASS._rel = {}
GB_C0, GB_R0, GB_W, GB_H, GB_SLOPE = 60.0, 820.0, 640.0, 50.0, 0.14       # the band: from (60, 820) along the slope
_gbc = np.arange(int(GB_C0), int(GB_C0 + GB_W))
GRASS_MEAN = np.stack([GRASS.pic[(GB_R0 + GB_SLOPE * (_gbc - GB_C0) + dv).astype(int), _gbc] for dv in range(int(GB_H))]).reshape(-1, 3).mean(0)
ROAD_X = 2.2
G_X0, G_X1, G_Z0, G_Z1, G_RC = -13.0, 12.5, -10.0, 13.0, 4.0                # the base's extent and its corners' radius


def grass_blend(fn, u, v):
    """Four copies of the band at band coordinates (u along it, v down it, in pixels): weights and samples."""
    wu = 1 - np.abs(2 * np.mod(u, GB_W) / GB_W - 1); wv = 1 - np.abs(2 * np.mod(v, GB_H) / GB_H - 1)
    ka, kb = np.floor(v / GB_H), np.floor((v + GB_H / 2) / GB_H)
    sa, sb = np.mod(ka * 0.618, 1.0) * GB_W, np.mod(kb * 0.618 + 0.31, 1.0) * GB_W
    ra, rb = np.mod(v, GB_H), np.mod(v + GB_H / 2, GB_H)
    out = []
    for uu, sh, rv in ((u, sa, ra), (u + GB_W / 2, sa, ra), (u, sb, rb), (u + GB_W / 2, sb, rb)):
        c = GB_C0 + np.mod(uu + sh, GB_W)
        out.append(fn(c, GB_R0 + GB_SLOPE * (c - GB_C0) + rv))
    return [wu * wv, (1 - wu) * wv, wu * (1 - wv), (1 - wu) * (1 - wv)], out


def ground_h(X, Z):
    X = np.asarray(X, float); Z = np.asarray(Z, float)
    away = B.smoothstep(ROAD_X + 0.25, ROAD_X + 1.2, np.abs(X))
    lumps = 0.07 * np.sin(X * 1.3 + 0.5) * np.sin(Z * 1.1) + 0.04 * np.sin(X * 2.9 + Z * 2.3) + 0.06
    mounds = 0.0
    for T in TOWERS.values():
        rr = np.hypot(X - T["cx"], Z)
        mounds = mounds + 0.16 * np.exp(-((rr - T["R"] - 0.35) / 0.55) ** 2)
    return (lumps + mounds) * away


def ground_paint(P2):
    X, Z = P2[:, 0], P2[:, 1]
    wx = X + 0.6 * np.sin(Z * 0.37 + 1.0) + 0.25 * np.sin(Z * 1.3)
    wz = Z + 0.6 * np.sin(X * 0.31 + 2.0) + 0.25 * np.sin(X * 1.1 + 0.4)
    u, v = wx * M_PPM, wz * M_PPM * 0.45                 # his ground recedes, so the band's rows are about 2.2 times deeper
    ws, cs = grass_blend(GRASS.colour, u, v)
    norm = np.sqrt(sum(w * w for w in ws))               # keeps the blend as contrasty as his grass
    col = GRASS_MEAN + sum(w[:, None] * (c - GRASS_MEAN) for w, c in zip(ws, cs)) / norm[:, None]
    _, bs = grass_blend(lambda c, r: GRASS.bump(c, r, M_PPM, [(0.01, 0.08, 0.02), (0.003, 0.02, 0.006)]), u, v)
    bump = sum(w * b for w, b in zip(ws, bs)) / norm
    return np.clip(col, 0, 255), bump + ground_h(X, Z)


def base_outline(sgn):
    """One half of the grassy base, beside the road: the road's edge, then round the outside (rounded corners, a
    wandering edge that settles to straight next to the road)."""
    xo = G_X0 if sgn < 0 else G_X1
    xi = sgn * ROAD_X
    pts = [(xi, z) for z in np.linspace(G_Z0, G_Z1, 46)]
    cx = xo - sgn * G_RC
    pts += [(x, G_Z1) for x in np.linspace(xi, cx, 24)[1:]]
    pts += [(cx + sgn * G_RC * np.sin(a), G_Z1 - G_RC + G_RC * np.cos(a)) for a in np.linspace(0, np.pi / 2, 14)[1:]]
    pts += [(xo, z) for z in np.linspace(G_Z1 - G_RC, G_Z0 + G_RC, 40)[1:]]
    pts += [(cx + sgn * G_RC * np.cos(a), G_Z0 + G_RC - G_RC * np.sin(a)) for a in np.linspace(0, np.pi / 2, 14)[1:]]
    pts += [(x, G_Z0) for x in np.linspace(cx, xi, 24)[1:-1]]
    P = np.array(pts, float)
    out = np.r_[P[1:] - P[:-1], [P[0] - P[-1]]]
    nrm = np.c_[out[:, 1], -out[:, 0]]; nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-9)
    ctr = np.array([(xi + xo) / 2, (G_Z0 + G_Z1) / 2])
    nrm *= np.sign(np.sum(nrm * (P - ctr), axis=1, keepdims=True) + 1e-9)          # pointing out of the base
    s_ = np.r_[0, np.cumsum(np.linalg.norm(out[:-1], axis=1))]
    wob = (0.17 * np.sin(s_ * 0.55 + 1.3 * sgn) + 0.09 * np.sin(s_ * 1.7 + 0.4)) * B.smoothstep(ROAD_X + 0.2, ROAD_X + 1.6, np.abs(P[:, 0]))
    wob[:46] = 0.0                                                                 # the road's edge stays straight
    return P + nrm * wob[:, None]


GROUND_PARTS = []
for sgn, tw in ((-1.0, TOWERS["banner"]), (1.0, TOWERS["broken"])):
    poly = base_outline(sgn)
    thh = np.linspace(0, 2 * np.pi, 64, endpoint=False)
    hole = np.c_[tw["cx"] + (tw["R"] - 0.05) * np.sin(thh), (tw["R"] - 0.05) * np.cos(thh)]
    tag = "l" if sgn < 0 else "r"
    gp = flat(f"ground_{tag}", poly, [hole], lambda P: np.c_[P[:, 0], np.zeros(len(P)), P[:, 1]], [0, 1.0, 0], ground_paint, "ground", GR,
              0.05 * SK, 0.5, game_step=0.6)
    def g_game(poly=poly, hole=hole):
        Pg, Fg = B.face2d(poly, [hole], 0.6)
        Vg = np.c_[Pg[:, 0], ground_h(Pg[:, 0], Pg[:, 1]), Pg[:, 1]]
        return Vg, B.orient(Vg, Fg, [0, 1.0, 0])
    gp.game = g_game
    GROUND_PARTS.append(gp)


ROAD_W = B.OnlyFrom(PASSE, _pfl, period=(41, 23))
_rl = nd.gaussian_filter(np.where(_pfl, ROAD_W.lum, 0).astype(np.float32), 45) / np.maximum(nd.gaussian_filter(_pfl.astype(np.float32), 45), 1e-3)
_gain = np.clip(np.median(ROAD_W.lum[_pfl]) / np.maximum(_rl, 0.05), 0.55, 1.6)
ROAD_W.pic = np.clip(ROAD_W.pic * _gain[..., None] ** 0.85, 0, 255).astype(np.float32)
_rs = np.array([0.94, 0.92, 1.0])                 # a little cooler than under the vault
ROAD_W.pic = np.clip(ROAD_W.pic * _rs, 0, 255).astype(np.float32)
ROAD_W.lum = (ROAD_W.pic @ np.array([0.3, 0.55, 0.15], np.float32)) / 255; ROAD_W._rel = {}


def road_paint(P2):
    c, r = floor_fold(P2[:, 0] * 0.98, P2[:, 1], shift=0.9)
    return ROAD_W.colour(c, r), np.clip(ROAD_W.bump(c, r, 60.0, [(0.01, 0.08, 0.010), (0.004, 0.02, 0.002)]), -0.008, 0.008)
# the road sits in the ground's texture set (4096 px), so the passage's set keeps its room for the passage
for nm_, z0_, z1_ in (("road_front", ZF, G_Z1), ("road_rear", G_Z0, ZR)):
    flat(nm_, np.array([(-ROAD_X, z0_), (ROAD_X, z0_), (ROAD_X, z1_), (-ROAD_X, z1_)]), [], lambda P: np.c_[P[:, 0], np.zeros(len(P)), P[:, 1]],
         [0, 1.0, 0], road_paint, "ground", GR, 0.012 * SK, 1.0, game_step=0.6)
# the gate block's walkway: paved like his road (the same slabs at the same size, a little darker: no warm light up there)
def walkway_paint(P2):
    C, h = road_paint(P2 + np.array([0.37, 5.1]))
    return C * 0.9, h
flat("walkway", walk_outline(), [], lambda P: np.c_[P[:, 0], np.full(len(P), WALK_Y), P[:, 1]], [0, 1.0, 0], walkway_paint, "house", GA,
     SIDE_STEP, 0.5, game_step=0.8)
print(f"ground {time.time() - t0:.0f} s")

# foxgloves: lilac spikes of bells on green stalks with a few leaves at the foot (his main painting and every view:
# along the towers' and stubs' feet, a few along the passage walls' feet). The bells are painted from a copy of the
# main painting holding only the foxgloves' lilac, the stalks and leaves from its foxglove leaves.
_foxbox = poly_mask(MAIN.fg.shape, [[(470, 760), (680, 760), (680, 930), (470, 930)], [(1080, 700), (1290, 700), (1290, 860), (1080, 860)]])
_lil = MAIN.fg & _foxbox & (_hM > 245) & (_hM < 305) & (_sM > 0.26) & (_vM > 0.40)
FOX = B.OnlyFrom(MAIN, _lil, period=(7, 11), reach=120)
_lvs = MAIN.fg & _foxbox & (_hM > 55) & (_hM < 120) & (_sM > 0.28) & (_vM > 0.25)
FOXLEAF = B.OnlyFrom(MAIN, _lvs, period=(9, 7), reach=120)
FOX_SPIKE = ((523.0, 822.0), (528.0, 872.0))    # one spike in the main painting (top, bottom)


def foxglove(name, x, z, h, seed, node="ground", y0=0.0):
    rng = np.random.default_rng(seed)
    lean = rng.normal(0, 0.06, 2)
    top = np.array([x + lean[0] * h, y0 + h, z + lean[1] * h])
    base = np.array([x, y0, z])
    BV, BF, BS = [], [], []
    # a full spire of bells, as his are: 40 drooping bells round the top two thirds of the stalk, big at the foot
    # of the spire and small at its tip
    nb = int(np.clip(54 / SK * 1.5, 18, 40)) if not QUICK else 18
    S0, Sf0 = B.sphere_mesh(4)
    for k in range(nb):
        f = 0.34 + 0.66 * k / nb
        ctr = base + (top - base) * f
        ang = k * 2.4 + rng.uniform(-0.3, 0.3)
        rb = 0.06 * (1.2 - 0.78 * f)
        off = np.array([np.sin(ang), 0, np.cos(ang)]) * rb * 1.05
        P = ctr + off + S0 * np.array([rb, rb * 1.35, rb]) + np.array([0, -0.3 * rb, 0])
        BF.append(Sf0 + sum(len(v) for v in BV)); BV.append(P)
        cpx = FOX_SPIKE[1][0] + (FOX_SPIKE[0][0] - FOX_SPIKE[1][0]) * f + np.sin(ang) * 5 + S0[:, 0] * 3
        rpx = FOX_SPIKE[1][1] + (FOX_SPIKE[0][1] - FOX_SPIKE[1][1]) * f - S0[:, 1] * 3
        BS.append(np.c_[cpx, rpx])
    V = np.concatenate(BV); F = np.concatenate(BF); St = np.concatenate(BS)
    cen = lambda W: base + np.outer(np.clip(((W - base) @ (top - base)) / ((top - base) @ (top - base)), 0, 1), top - base)
    F = B.orient(V, F, (V - cen(V))[F].mean(1))
    def g_spike(base=base, top=top):
        k = 6; Pg = base[None] + np.outer(np.linspace(0.0, 1.0, k), top - base)
        return L.tube(Pg, lambda t, q: 0.012 + 0.11 * B.smoothstep(0.28, 0.40, t) * (1.2 - 0.8 * t), n_around=6)
    uv_part(name, V, F, St, lambda st: FOX.colour(st[:, 0], st[:, 1]), node, GR, 0.9, game=g_spike)
    # the stalk and leaves
    LV, LF, LS = [], [], []
    Vt, Ft = L.tube(base[None] + np.outer(np.linspace(0, 0.98, 12), top - base), 0.008, n_around=8)
    LF.append(Ft); LV.append(Vt); LS.append(np.c_[np.full(len(Vt), 520.0), 880.0 - (Vt[:, 1] - y0) * 20])
    for j in range(5):
        a = rng.uniform(0, 2 * np.pi); ln = rng.uniform(0.22, 0.36)
        tt = np.linspace(0, 1, 10)
        path = base[None] + np.c_[np.sin(a) * ln * tt, 0.10 * ln * np.sin(np.pi * tt * 0.9) + 0.02, np.cos(a) * ln * tt]
        Vl, Fl, al_, ar_, _, _ = B.beam(path, 0.045, 0.006, up=(0, 1.0, 0), step=0.012 * SK, rough=0.0, seed=seed + j)
        LF.append(Fl + sum(len(v) for v in LV)); LV.append(Vl); LS.append(np.c_[500.0 + al_ * 60, 890.0 + ar_ * 6])
    V = np.concatenate(LV); F = np.concatenate(LF)
    uv_part(name + "_leaves", V, F, np.concatenate(LS), lambda st: FOXLEAF.colour(st[:, 0], st[:, 1]), node, GR, 0.5, budget=60)


FOX_SPOTS = []
_frng = np.random.default_rng(41)
for T in TOWERS.values():                     # round each tower's foot, not on the road
    for a in np.linspace(0, 2 * np.pi, 9, endpoint=False) + _frng.uniform(0, 0.5):
        r_ = T["R"] + 0.55 + _frng.uniform(0, 0.3)
        x_, z_ = T["cx"] + r_ * np.sin(a), r_ * np.cos(a)
        if abs(x_) < ROAD_X + 0.6:
            continue
        FOX_SPOTS.append((x_, z_))
for sname, S in STUBS.items():                # along each stub's outer foot
    for t_ in (3.2, 4.6, 5.9):
        FOX_SPOTS.append(tuple(stub_world(S, np.array([[t_, 0.0]]), STUB_T / 2 + 0.35)[0][[0, 2]]))
k = 0
for (x_, z_) in FOX_SPOTS:
    for j in range(2):
        dx, dz = _frng.normal(0, 0.12, 2)
        foxglove(f"foxglove{k}", x_ + dx, z_ + dz, _frng.uniform(0.7, 1.05), 900 + k, y0=float(ground_h(np.array([x_ + dx]), np.array([z_ + dz]))[0]) - 0.02)
        k += 1
for zp in (-0.6, 0.4):                         # along the passage walls' feet, clear of the middle 3.2 m and the corner columns
    for side in (-1, 1):
        foxglove(f"foxglove{k}", side * 1.82, zp + 0.3 * side, _frng.uniform(0.55, 0.8), 900 + k, node="ground")
        k += 1
print(f"foxgloves: {k} spikes, {time.time() - t0:.0f} s")

# the loose blocks round the foot (main painting: big squared blocks fallen at the towers' feet and beside the road),
# kept off the road and 1.2 m clear of it
BLOCK_SPOTS = [(-7.3, 2.4, 0.9), (-6.6, 3.9, 0.6), (-3.2, 4.6, 0.55), (-8.4, 0.6, 0.7), (-3.4, -3.9, 0.6), (-6.9, -2.6, 0.75),
               (6.6, 2.6, 0.8), (5.5, 3.9, 0.55), (3.5, 4.4, 0.5), (7.8, 0.4, 0.6), (3.6, -3.7, 0.6), (6.4, -2.4, 0.7),
               (-4.6, 6.5, 0.45), (5.0, 6.8, 0.5), (-9.8, -1.5, 0.5), (9.0, -2.0, 0.55)]
for k, (x_, z_, s) in enumerate(BLOCK_SPOTS):
    rng = np.random.default_rng(600 + k)
    dims = (s * rng.uniform(1.1, 1.5), s * rng.uniform(0.6, 0.85), s * rng.uniform(0.8, 1.1))
    gy = float(ground_h(np.array([x_]), np.array([z_]))[0])
    stone_block(f"block{k}", (x_, gy + 0.32 * dims[1], z_), B.rot_y(rng.uniform(0, 360)) @ B.rot_x(rng.uniform(-8, 8)), dims, 600 + k,
                RUB_BOXES[k % 4], node="props", weight=0.7, budget=110)
print(f"blocks {time.time() - t0:.0f} s")

# ------------------------------------------------------------------ the numbers for the manifest (all PROPOSALS)
INFO_EXTRA = dict(
    size_label="17 m wide · 10.5 m tall",
    walls_m=dict(
        shape="gatehouse", length=None, depth=round(ZF - ZR, 2),
        towers=dict(banner=dict(centre_x=TOWERS["banner"]["cx"], diameter=round(2 * TOWERS["banner"]["R"], 2),
                                diameter_over_top_ring=round(2 * (TOWERS["banner"]["R"] + OVER), 2), merlon_tops=TOWERS["banner"]["top"],
                                roof=TOWERS["banner"]["floor"]),
                    broken=dict(centre_x=TOWERS["broken"]["cx"], diameter=round(2 * TOWERS["broken"]["R"], 2),
                                diameter_over_top_ring=round(2 * (TOWERS["broken"]["R"] + OVER), 2), highest_stub=max(y for _, _, y in CROWN_BROKEN),
                                rubble_floor=TOWERS["broken"]["floor"])),
        gate_block=dict(x=[BX0, BX1], z=[ZR, ZF], parapet_merlon_tops=8.15, walkway=WALK_Y),
        passage=dict(width=2 * PW, length=round(ZF - ZR, 2), vaulted_length=round(ZFI - ZRI, 2), height_to_vault_crown=VAULT["crown"],
                     vault_springs=VAULT["spring"]),
        front_arch=dict(clear_width=2 * FRONT_ARCH["half"], springs=FRONT_ARCH["spring"], crown=FRONT_ARCH["crown"],
                        width_between_column_feet=3.2),
        rear_arch=dict(clear_width=2 * REAR_ARCH["half"], springs=REAR_ARCH["spring"], crown=REAR_ARCH["crown"]),
        wall_stubs=STUB_INFO, wall_stub_thickness=STUB_T),
    door=dict(kind="open gateway", opening_m=dict(x=[-1.6, 1.6], bottom=0.0, top=FRONT_ARCH["crown"]),
              note="No door: an open gateway. opening_m is the way in under the front arch: 3.2 m between the clustered "
                   "columns at the foot, 4.0 m above their capitals (2.85 m up), 5.62 m to the crown.",
              portcullis=dict(node="portcullis", origin_m=[0.0, PORT_TOP, ZPORT], lowest_point_m=SPIKE_TIP,
                              travel_note="Modelled where his picture has it, stuck part-way down: its spike tips 2.86 m above "
                                          "the paving. Its origin is the top middle of the lattice (6.2 m up, inside the front wall "
                                          "over the arch), so a game slides it on Y: about -2.9 m brings the tips to the ground "
                                          "(shut). Raised, its top stays hidden inside the wall up to +0.6 m (the walkway floor, "
                                          "6.8 m); raised further it would come up through the walkway, so a game lifting it right "
                                          "out of the opening (about +2.8 m) should hide what rises above 6.8 m.")),
    inside=dict(floor_rect_m=dict(x=[-PW, PW], z=[ZR, ZF], y=0.0), through=True, clear_height_m=VAULT["crown"],
                note=f"The gate passage: open at both ends, walked in at the front (+Z) and out at the back (-Z), "
                     f"{ZF - ZR:.1f} m from the front face to the rear face. Its vault runs from z {ZFI} to {ZRI} between "
                     f"the front and rear walls."),
    glow_points_m=dict(passage_front=[0.0, 3.0, round(ZFI - 0.2, 2)], passage_rear=[0.0, 3.0, round(ZRI + 0.2, 2)],
                       warm_slit_windows="the warm tower slits glow in the GLB's glow map"),
    node_origins_m={"portcullis": [0.0, PORT_TOP, ZPORT], "banner": [-5.02, POLE_Y, BAN_Z]},
)

_hx = np.concatenate([p.V[:, 0] for p in PARTS if p.node == "house"])
_hy = max(float(p.V[:, 1].max()) for p in PARTS if p.node == "house")
INFO_EXTRA["walls_m"]["length"] = round(float(_hx.max() - _hx.min()), 2)
INFO_EXTRA["walls_m"]["height"] = round(_hy, 2)
INFO_EXTRA["size_label"] = f"{_hx.max() - _hx.min():.0f} m wide · {_hy:.1f} m tall"
print("built part:", INFO_EXTRA["size_label"])

# ==== PARTS GO ABOVE THIS LINE ====


# ------------------------------------------------------------------ bake and save
tot = sum(p.ntri for p in PARTS)
print(f"SCULPT {tot:,} triangles in {len(PARTS)} parts ({time.time() - t0:.0f} s)")
json.dump({p.name: [p.V.min(0).round(2).tolist(), p.V.max(0).round(2).tolist(), p.node, MATS[p.mat], int(p.ntri)] for p in PARTS},
          open(os.path.join(U4, "parts.json"), "w"), indent=0)
for p in PARTS:
    p.N = L.vertex_normals(p.V, p.F)
# the towers' upper halves (above the string course, seen from 5 m and more below) take the smaller size; the
# ground set (grass, road, foxgloves) the bigger, since a walker looks down at it all the way
SIZES = {PS: TEX_BIG, GA: TEX_BIG, TL: TEX_BIG, TH: TEX_SMALL, PR: TEX_SMALL, GR: TEX_BIG}
SIZES.update({k: int(v) for k, v in json.loads(os.environ.get("U4_SIZES", "{}")).items()})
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
NODE_NAMES = ("house", "portcullis", "banner", "props", "ground")
NODES = {nm: {p.name for p in PARTS if p.node == nm} for nm in NODE_NAMES}
PIVOTS = {k: v for k, v in globals().get("PIVOTS_U4", {}).items()}
os.makedirs(kit.OUTROOT, exist_ok=True)
glb = os.path.join(kit.OUTROOT, NAME + ".glb")
extras = dict(proposal=True, origin="the middle of the gate passage's floor plan at ground level; +Y up; the front (crest and "
                                    "banner) faces +Z; the banner tower is toward -X")
size_b, node_tris = B.write_glb_building(glb, TITLE, mats, NODES, pivots=PIVOTS, extras=extras)
allV = np.concatenate([m["g"]["V"] for m in mats])
bb0, bb1 = allV.min(0), allV.max(0)
INFO_EXTRA = globals().get("INFO_EXTRA", {})
info = dict(id=NAME, name=TITLE, file=NAME + ".glb", sculpt_triangles=int(tot),
            triangles=int(sum(len(m["g"]["F"]) for m in mats)), node_triangles=node_tris, kb=round(size_b / 1024),
            size_m=[round(float(x), 3) for x in bb1 - bb0], bounds_m=[[round(float(x), 3) for x in bb0], [round(float(x), 3) for x in bb1]],
            **INFO_EXTRA,
            textures={m["name"]: f"{m['g']['color'].shape[0]} px colour JPEG q85, {m['g']['normal'].shape[0]} px normal map JPEG q80"
                      + (", glow map" if m["g"].get("emissive") is not None else "") for m in mats},
            texels_per_metre={k: round(v) for k, v in sorted(dens.items())},
            seconds=round(time.time() - t0))
os.makedirs(kit.STATS, exist_ok=True)
if "walls_m" in info:
    json.dump(info, open(os.path.join(kit.STATS, NAME + ".json"), "w"), indent=1)
for m in mats:
    Image.fromarray(m["g"]["color"]).save(os.path.join(U4, f"tex_{m['name']}.jpg"), quality=88)
    if m["g"].get("emissive") is not None:
        Image.fromarray(m["g"]["emissive"]).save(os.path.join(U4, f"tex_{m['name']}_glow.jpg"), quality=88)
print(json.dumps({k: v for k, v in info.items() if k not in ("walls_m", "glow_points_m", "texels_per_metre", "door", "inside")}, indent=1))
print("texels per metre:", {k: round(v) for k, v in sorted(dens.items()) if "slit" not in k and "block" not in k})
print(f"GLB {size_b / 1e6:.1f} MB")
