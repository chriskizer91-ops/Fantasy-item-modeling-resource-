"""Make the proof sheet for a building: a tall page for a phone. Each of his pictures sits beside the
game model drawn from the same side: the main painting (three-quarter); then the model alone from its
four corners (the angles a player sees it from: two front corners, two back corners); then front, rear,
left, right, the empty room inside; then the model from above (the open roof) and the numbers.

Run:  python3 -I make_sheet.py out.jpg [id]      (id as in manifest.json; default the old stone house)
For the round tower (u1-the-broken-watchtower) the page also has his four inside walls beside the model's,
the look up the shaft, the look down from the stair's broken end and the look in through the breach. For the
gatehouse (u4-the-castle-gatehouse): his four passage walls and the passage in perspective beside the model's, from
above, behind each wall stub, the battlements, the walk's start, under the portcullis, the vault, the passage both
ways, the crest, the banner, the broken top and the banner tower's back.
Draws with render.py (one headless Chrome).
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from render import render, VIEWS

REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, "collections", "altar-pieces-and-places", "models")
ART = os.path.join(REPO, "collections", "altar-pieces-and-places", "art")
TMP = "/home/claude/work/ruins01/sheet"
BG = (29, 22, 38); INK = (243, 232, 214); SOFT = (191, 174, 153); GOLD = (231, 185, 106)
W = 1440; TILE = 700; GAP = 20

# which of his pictures goes beside which view (file, crop box or None, label)
REFS = "refs/u3-the-old-stone-house/"
PAIRS = {
    "u3-the-old-stone-house": [
        ("three", "u3-out-the-old-stone-house.png", None, "His painting", "Model, about the same angle"),
        ("front", REFS + "exterior-four-views.png", (10, 110, 890, 720), "FRONT", "Model, front"),
        ("rear", REFS + "exterior-four-views.png", (900, 110, 1765, 720), "REAR", "Model, rear"),
        ("left", REFS + "side-views-left-and-right.png", (40, 40, 860, 780), "LEFT SIDE", "Model, left side"),
        ("right", REFS + "side-views-left-and-right.png", (920, 40, 1730, 780), "RIGHT SIDE", "Model, right side"),
        ("inside", REFS + "empty-interior.png", None, "The empty room", "Model, inside (door behind you)"),
    ]}
# the model alone from its four corners, each turned 40 degrees off the front or back and looking 25-30
# degrees down (the angles a player mostly sees it from): (name, azimuth, elevation, label)
CORNERS = [("fr", 40, 25, "Model, front-right corner"), ("fl", -40, 25, "Model, front-left corner"),
           ("br", 140, 30, "Model, back-right corner"), ("bl", -140, 30, "Model, back-left corner")]


def font(sz, bold=False):
    for f in (["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"] if bold else []) + \
             ["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(f):
            return ImageFont.truetype(f, sz)
    return ImageFont.load_default()


def bbox_of(im, bg, tol=40):
    a = np.asarray(im.convert("RGB")).astype(int)
    m = nd.binary_opening(np.abs(a - np.array(bg)).sum(-1) > tol, iterations=2)
    ys, xs = np.nonzero(m)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def fit(im, w, h, bg=None, margin=10):
    """Crop to what is drawn (not the plain background) and fit it to a w x h tile."""
    if bg is not None:
        im = im.crop(bbox_of(im, bg))
    k = min((w - 2 * margin) / im.width, (h - 2 * margin) / im.height)
    c = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    out = Image.new("RGB", (w, h), BG); out.paste(c, ((w - c.width) // 2, (h - c.height) // 2))
    return out


# ---- the round tower (U1): his main painting, the four outside views, the four inside walls and the empty
# room, each beside the model from the same side; then the corners, from above, up the shaft and down from the
# stair's broken end, and the numbers
TR = "refs/u1-the-broken-watchtower/"
TOWER = {
    "u1-the-broken-watchtower": dict(
        pairs=[
            ("main", "u1-out-the-broken-watchtower.png", None, "His painting", "Model, about the same angle",
             dict(az=-15, el=20, center=[0, 7.6, 0], half=9.0)),
            ("front", TR + "exterior-four-views.png", (0, 0, 768, 1000), "FRONT", "Model, front",
             dict(az=0, el=0, center=[0, 7.8, 0], half=8.9)),
            ("rear", TR + "exterior-four-views.png", (768, 0, 1536, 1000), "REAR", "Model, rear",
             dict(az=180, el=0, center=[0, 7.8, 0], half=8.9)),
            ("left", TR + "side-views-left-and-right.png", (0, 0, 768, 1024), "LEFT SIDE", "Model, left side",
             dict(az=-90, el=0, center=[0, 7.8, 0], half=8.9)),
            ("right", TR + "side-views-left-and-right.png", (768, 0, 1536, 1024), "RIGHT SIDE", "Model, right side",
             dict(az=90, el=0, center=[0, 7.8, 0], half=8.9)),
            ("in_front", TR + "interior-four-walls.png", (0, 0, 768, 512), "Inside: FRONT (entry)", "Model, door wall",
             dict(persp=True, pos=[0, 2.2, -1.9], look=[0, 2.3, 2.5], fov=72)),
            ("in_left", TR + "interior-four-walls.png", (768, 0, 1536, 512), "Inside: LEFT", "Model, left wall",
             dict(persp=True, pos=[1.9, 2.2, 0.0], look=[-2.5, 2.3, 0.0], fov=72)),
            ("in_back", TR + "interior-four-walls.png", (0, 512, 768, 1024), "Inside: BACK", "Model, back wall",
             dict(persp=True, pos=[0, 2.2, 1.9], look=[0, 2.3, -2.5], fov=72)),
            ("in_right", TR + "interior-four-walls.png", (768, 512, 1536, 1024), "Inside: RIGHT", "Model, right wall",
             dict(persp=True, pos=[-1.25, 2.2, 0.0], look=[2.5, 2.3, 0.0], fov=72)),
            ("room", TR + "empty-interior.png", None, "The empty room", "Model, from the doorway",
             dict(persp=True, pos=[0, 2.2, 2.0], look=[0, 2.6, -2.5], fov=62, door=-90)),
        ],
        corners=[("fr", 40, 20, "Model, front-right corner"), ("fl", -40, 20, "Model, front-left corner"),
                 ("br", 140, 25, "Model, back-right corner"), ("bl", -140, 25, "Model, back-left corner")],
        extra=[("top", dict(az=0, el=90, center=[0, 8, 0], half=8.0), "From above"),
               ("up", dict(persp=True, pos=[0.3, 1.5, 0.2], look=[0.0, 16, -0.6], fov=90), "Up the shaft from the floor"),
               ("down", None, "Down from the stair's broken end"),
               ("breach", dict(persp=True, pos=[-6.5, 6.5, 8.5], look=[-0.6, 6.0, 0.4], fov=55), "In through the breach"),
               ("breach_main", dict(persp=True, pos=[-4.6, 9.0, 11.0], look=[-0.5, 6.5, 0], fov=55),
                "The breach from his painting's side"),
               ("breach_left", dict(persp=True, pos=[-11.0, 8.0, 1.5], look=[0, 7.0, 0], fov=55), "The breach from the left"),
               ("approach", dict(persp=True, pos=[0, 1.6, 6.8], look=[0, 2.3, 3.2], fov=62),
                "Walking up to the door (the walk's start)"),
               ("room_up", dict(persp=True, pos=[0, 2.2, 2.0], look=[0, 3.6, -1.5], fov=75, door=-90),
                "From the doorway, up at the stair")],
    )}


def main_tower(out, bid, man):
    T = TOWER[bid]; glb = os.path.join(OUT, man["file"])
    os.makedirs(TMP, exist_ok=True)
    st = man["stair"]; tp = st["top_tread_m"]
    specs = []
    for v, pic, box, la, lb, sp in T["pairs"]:
        s = dict(name=v, **sp)
        s.update(w=1280, h=853) if v.startswith("in_") or v == "room" else s.update(w=1000, h=1400)
        specs.append(s)
    for v, az, el, _ in T["corners"]:
        specs.append(dict(name=v, az=az, el=el, w=1000, h=1200, center=[0, 7.4, 0], half=9.4))
    for v, sp, _ in T["extra"]:
        if v == "down":       # standing at the stair's broken end, looking down into the room
            sp = dict(persp=True, pos=[tp[0] * 0.92, tp[1] + 1.6, tp[2] * 0.92], look=[0.2, 0.6, -0.4], fov=80)
        specs.append(dict(name=v, **sp, w=1000, h=1000))
    files, names = render(os.path.join(TMP, bid), glb, specs)
    R = {os.path.basename(f)[len(bid) + 1:-4]: Image.open(f).convert("RGB") for f in files}
    print("nodes in the GLB:", names)

    rows = []; f_lab = font(30, True); f_sm = font(26)
    for v, pic, box, la, lb, sp in T["pairs"]:
        P = Image.open(os.path.join(ART, pic)).convert("RGB")
        if box:
            P = P.crop(box)
        inside = v.startswith("in_") or v == "room"
        pbg = tuple(int(x) for x in np.median(np.asarray(P)[:6].reshape(-1, 3), 0))
        h = 470 if inside else 900
        rows.append((la, lb, fit(P, TILE, h, None if inside else pbg), fit(R[v], TILE, h, None if inside else BG)))
        if v == "main":                   # right after his painting: the model as a player sees it
            for (va, *_, la2), (vb, *_, lb2) in zip(T["corners"][0::2], T["corners"][1::2]):
                rows.append((la2, lb2, fit(R[va], TILE, 820, BG), fit(R[vb], TILE, 820, BG)))
    ex = {v: (lab, fit(R[v], TILE, TILE, BG if v == "top" else None)) for v, _, lab in T["extra"]}
    rows.append((ex["top"][0], ex["up"][0], ex["top"][1], ex["up"][1]))
    rows.append((ex["breach"][0], ex["down"][0], ex["breach"][1], ex["down"][1]))
    if "breach_main" in ex:
        rows.append((ex["breach_main"][0], ex["breach_left"][0], ex["breach_main"][1], ex["breach_left"][1]))
        rows.append((ex["approach"][0], ex["room_up"][0], ex["approach"][1], ex["room_up"][1]))

    nt = man["nodes"]; wm = man["walls_m"]; dr = man["door"]; ins = man["inside"]
    op = dr["opening_m"]
    lines = [
        (f"Sculpt {man['sculpt_triangles']:,} triangles", INK),
        (f"Game model {man['triangles']:,} triangles", INK),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[:3]), SOFT),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[3:]), SOFT),
        (f"GLB {man['kb'] / 1024:.1f} MB · {len(man['textures'])} texture sets", INK),
        ("SIZE (a proposal for you to confirm)", GOLD),
        (f"Room inside {wm['inside_diameter']} m across", INK),
        (f"Tower {wm['outside_diameter']} m across at the door,", INK),
        (f"  {wm['outside_diameter_at_foot']} m at the foot, {wm['height']} m tall", SOFT),
        (f"Wall {wm['thickness']} m thick at the door", INK),
        (f"Door opening {op['x'][1] - op['x'][0]:.1f} m wide, {op['top'] - op['bottom']:.2f} m high", INK),
        (f"Floor {wm['floor']} m up: three steps", INK),
        (f"Stair treads {st['tread_width_m']} m wide, {st['riser_m']} m steps", INK),
        (f"  {st['treads']} treads, breaks off {st['top_tread_height_m']} m up", SOFT),
        ("Two door leaves; both open inward", SOFT),
    ]
    head_h = 170; lab_h = 46
    H = head_h + sum(lab_h + r[2].height + GAP for r in rows) + lab_h + 46 * len(lines) + 60
    S = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(S)
    d.text((W // 2, 50), man["name"], fill=INK, font=font(56, True), anchor="mm")
    d.text((W // 2, 115), "his pictures (left) beside the game model (right)", fill=SOFT, font=font(30), anchor="mm")
    y = head_h; x0, x1 = (W - 2 * TILE - GAP) // 2, (W + GAP) // 2
    for la, lb, a, b in rows:
        d.text((x0 + 6, y + 8), la, fill=GOLD, font=f_lab); d.text((x1 + 6, y + 8), lb, fill=GOLD, font=f_lab)
        y += lab_h
        S.paste(a, (x0, y)); S.paste(b, (x1, y)); y += a.height + GAP
    d.text((x0 + 6, y + 8), "Numbers", fill=GOLD, font=f_lab); y += lab_h
    for t, c in lines:
        d.text((x0 + 10, y), t, fill=c, font=f_sm); y += 46
    S.save(out, quality=86)
    print(out, S.size, round(os.path.getsize(out) / 1e6, 2), "MB")


# ---- the gatehouse (U4): his main painting, the four outside views, the four walls of the gate passage and the
# passage in perspective, each beside the model from the same side; then the corners, from above, the walk's start,
# under the portcullis, the passage from its middle both ways, the crest, the banner (front and back), the broken
# tower's top, and the numbers
GR_ = "refs/u4-the-castle-gatehouse/"
GATE = {
    "u4-the-castle-gatehouse": dict(
        pairs=[
            ("main", "u4-out-the-castle-gatehouse.png", None, "His painting", "Model, about the same angle",
             dict(persp=True, pos=[-11.0, 13.5, 22.0], look=[0.2, 3.6, 0.0], fov=39), "out"),
            ("front", GR_ + "exterior-four-views.png", (60, 100, 900, 700), "FRONT", "Model, front",
             dict(az=0, el=0, center=[0.1, 5.3, 0], half=6.0), "out"),
            ("rear", GR_ + "exterior-four-views.png", (880, 100, 1774, 700), "REAR", "Model, rear",
             dict(az=180, el=0, center=[-0.68, 5.3, 0], half=6.0), "out"),
            ("left", GR_ + "side-views-left-and-right.png", (0, 0, 880, 860), "LEFT SIDE", "Model, left side",
             dict(az=-90, el=0, center=[-4.65, 4.69, -0.88], half=5.95), "out"),
            ("right", GR_ + "side-views-left-and-right.png", (880, 0, 1774, 860), "RIGHT SIDE", "Model, right side",
             dict(az=90, el=0, center=[4.25, 4.69, -0.86], half=5.95), "out"),
            ("p_front", GR_ + "gate-passage-interior-four-walls.png", (0, 0, 764, 460), "Passage: FRONT (entry)",
             "Model, looking out the front", dict(persp=True, pos=[0.0, 1.7, -1.15], look=[0.0, 2.6, 3.0], fov=70), "in"),
            ("p_left", GR_ + "gate-passage-interior-four-walls.png", (772, 0, 1536, 460), "Passage: LEFT wall",
             "Model, left wall", dict(persp=True, pos=[1.75, 1.7, 0.0], look=[-2.0, 2.0, 0.0], fov=72), "in"),
            ("p_back", GR_ + "gate-passage-interior-four-walls.png", (0, 512, 764, 972), "Passage: BACK",
             "Model, looking out the back", dict(persp=True, pos=[0.0, 1.7, 1.0], look=[0.0, 2.6, -3.0], fov=70), "in"),
            ("p_right", GR_ + "gate-passage-interior-four-walls.png", (772, 512, 1536, 972), "Passage: RIGHT wall",
             "Model, right wall", dict(persp=True, pos=[-1.75, 1.7, 0.0], look=[2.0, 2.0, 0.0], fov=72), "in"),
            ("p_empty", GR_ + "gate-passage-empty-interior.png", None, "The passage", "Model, from the front arch",
             dict(persp=True, pos=[0.0, 1.7, 2.6], look=[0.0, 2.3, -3.0], fov=62), "in"),
        ],
        corners=[("fr", 40, 22, "Model, front-right corner"), ("fl", -40, 22, "Model, front-left corner"),
                 ("br", 140, 26, "Model, back-right corner"), ("bl", -140, 26, "Model, back-left corner")],
        extra=[("top", dict(az=0, el=90, center=[-0.5, 0, 1.5], half=12.5), "From above"),
               ("above_back", dict(az=200, el=52, center=[0.0, 3.0, -1.5], half=11.0), "From above, behind"),
               ("stubL_back", dict(persp=True, pos=[-3.0, 3.0, -7.6], look=[-7.7, 2.0, -3.9], fov=60),
                "Behind the left wall stub"),
               ("stubR_back", dict(persp=True, pos=[1.3, 3.0, -6.9], look=[6.5, 2.0, -3.9], fov=60),
                "Behind the right wall stub"),
               ("battle", dict(persp=True, pos=[-1.5, 12.5, 6.0], look=[-4.65, 9.5, 0.5], fov=50),
                "The banner tower's battlements"),
               ("battleg", dict(persp=True, pos=[1.5, 10.5, 6.5], look=[0.0, 7.8, 1.5], fov=50),
                "The gate's battlements"),
               ("slit_back", dict(persp=True, pos=[-3.5, 2.6, -7.5], look=[-5.4, 3.0, -1.9], fov=50),
                "Banner tower's back: its slits"),
               ("walk", dict(persp=True, pos=[0.0, 1.6, 7.9], look=[0.0, 3.4, 1.9], fov=62),
                "The walk's start: eye 1.6 m on the road"),
               ("under", dict(persp=True, pos=[0.0, 1.6, 1.6], look=[0.0, 5.5, 0.0], fov=80),
                "Under the portcullis, looking up"),
               ("vault", dict(persp=True, pos=[0.0, 1.6, 0.0], look=[0.0, 6.0, -0.4], fov=85), "The vault from below"),
               ("mid_rear", dict(persp=True, pos=[0.0, 1.6, 0.6], look=[0.0, 2.6, -6.0], fov=88),
                "Mid-passage, looking out the back"),
               ("mid_front", dict(persp=True, pos=[0.0, 1.6, -0.6], look=[0.0, 2.6, 6.0], fov=88),
                "Mid-passage, looking out the front"),
               ("crest", dict(persp=True, pos=[0.4, 6.4, 6.1], look=[0.0, 6.55, 1.9], fov=34), "The crest close up"),
               ("banner", dict(persp=True, pos=[-4.4, 4.4, 9.5], look=[-5.0, 4.6, 2.4], fov=46), "The banner close up"),
               ("banner_back", dict(persp=True, pos=[-7.6, 2.8, 3.8], look=[-5.0, 4.4, 2.4], fov=55),
                "The banner from the side (its back)"),
               ("broken_top", dict(persp=True, pos=[7.0, 14.0, 5.0], look=[4.25, 8.4, 0.0], fov=40),
                "Into the broken tower's top")],
    )}


SQUARE_G = ("top", "above_back", "under", "vault", "banner", "banner_back")


def main_gate(out, bid, man):
    T = GATE[bid]; glb = os.path.join(OUT, man["file"])
    os.makedirs(TMP, exist_ok=True)
    specs = []
    for v, pic, box, la, lb, sp, kind in T["pairs"]:
        s = dict(name=v, **sp)
        if kind == "in":
            s.update(w=1280, h=800)
        elif v == "main":
            s.update(w=1440, h=960)
        else:
            s.update(w=1200, h=860)
        specs.append(s)
    for v, az, el, _ in T["corners"]:
        specs.append(dict(name=v, az=az, el=el, w=1000, h=900, center=[-0.3, 4.6, -0.5], half=7.4))
    for v, sp, _ in T["extra"]:
        specs.append(dict(name=v, **sp, w=1000, h=1000 if v in SQUARE_G else 760))
    files, names = render(os.path.join(TMP, bid), glb, specs)
    R = {os.path.basename(f)[len(bid) + 1:-4]: Image.open(f).convert("RGB") for f in files}
    print("nodes in the GLB:", names)

    rows = []; f_lab = font(30, True); f_sm = font(26)
    for v, pic, box, la, lb, sp, kind in T["pairs"]:
        P = Image.open(os.path.join(ART, pic)).convert("RGB")
        if box:
            P = P.crop(box)
        pbg = tuple(int(x) for x in np.median(np.asarray(P)[:6].reshape(-1, 3), 0))
        if kind == "in" or v == "main":
            h = 470 if kind == "in" else 520
            rows.append((la, lb, fit(P, TILE, h), fit(R[v], TILE, h)))
        else:
            rows.append((la, lb, fit(P, TILE, 560, pbg), fit(R[v], TILE, 560)))
        if v == "main":                   # right after his painting: the model as a player sees it
            for (va, *_, la2), (vb, *_, lb2) in zip(T["corners"][0::2], T["corners"][1::2]):
                rows.append((la2, lb2, fit(R[va], TILE, 640, BG), fit(R[vb], TILE, 640, BG)))
    ex = {v: (lab, fit(R[v], TILE, TILE if v in SQUARE_G else 530)) for v, _, lab in T["extra"]}
    order = [("top", "above_back"), ("stubL_back", "stubR_back"), ("battle", "battleg"), ("walk", "crest"), ("under", "vault"),
             ("mid_rear", "mid_front"), ("broken_top", "slit_back"), ("banner", "banner_back")]
    for a, b in order:
        A, Bq = ex[a][1], ex[b][1]
        hh = max(A.height, Bq.height)
        if A.height != hh:
            A = fit(A, TILE, hh)
        if Bq.height != hh:
            Bq = fit(Bq, TILE, hh)
        rows.append((ex[a][0], ex[b][0], A, Bq))

    nt = man["nodes"]; wm = man["walls_m"]; dr = man["door"]; ins = man["inside"]; pa = wm["passage"]
    tw = wm["towers"]; fa, ra = wm["front_arch"], wm["rear_arch"]; pc = dr["portcullis"]
    lines = [
        (f"Sculpt {man['sculpt_triangles']:,} triangles", INK),
        (f"Game model {man['triangles']:,} triangles", INK),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[:3]), SOFT),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[3:]), SOFT),
        (f"GLB {man['kb'] / 1024:.1f} MB · {len(man['textures'])} texture sets", INK),
        ("SIZE (a proposal for you to confirm)", GOLD),
        (f"Passage {pa['width']:.1f} m wide, {pa['length']:.1f} m long, {pa['height_to_vault_crown']} m to the vault", INK),
        (f"Front arch {fa['clear_width']:.1f} m wide ({fa['width_between_column_feet']} m between the column feet),", INK),
        (f"  {fa['crown']} m to its crown · rear arch {ra['clear_width']:.1f} m wide, {ra['crown']} m high", SOFT),
        (f"Portcullis spike tips {pc['lowest_point_m']} m above the paving", INK),
        (f"Banner tower {tw['banner']['diameter']} m across, {tw['banner']['merlon_tops']} m to its merlons", INK),
        (f"Broken tower {tw['broken']['diameter']} m across, {tw['broken']['highest_stub']} m at its highest", INK),
        (f"Front with the wall stubs {wm['length']} m wide", INK),
        (f"Gate block between the towers, {wm['depth']:.1f} m deep", INK),
        ("Wall stubs 0.8 m thick, every merlon 0.45 m thick", INK),
        ("No door: an open gateway you walk through", SOFT),
    ]
    head_h = 170; lab_h = 46
    H = head_h + sum(lab_h + r[2].height + GAP for r in rows) + lab_h + 46 * len(lines) + 60
    S = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(S)
    d.text((W // 2, 50), man["name"], fill=INK, font=font(56, True), anchor="mm")
    d.text((W // 2, 115), "his pictures (left) beside the game model (right)", fill=SOFT, font=font(30), anchor="mm")
    y = head_h; x0, x1 = (W - 2 * TILE - GAP) // 2, (W + GAP) // 2
    for la, lb, a, b in rows:
        d.text((x0 + 6, y + 8), la, fill=GOLD, font=f_lab); d.text((x1 + 6, y + 8), lb, fill=GOLD, font=f_lab)
        y += lab_h
        S.paste(a, (x0, y)); S.paste(b, (x1, y)); y += a.height + GAP
    d.text((x0 + 6, y + 8), "Numbers", fill=GOLD, font=f_lab); y += lab_h
    for t, c in lines:
        d.text((x0 + 10, y), t, fill=c, font=f_sm); y += 46
    S.save(out, quality=86)
    print(out, S.size, round(os.path.getsize(out) / 1e6, 2), "MB")


# ---- the round tent (N3): his main painting, the four outside views, the four inside walls, the empty room and the
# furnished room, each beside the model from the same side; then the corners, from above, from low behind, the roof
# and cap close up, the door shut and open from outside and from inside, up at the crown, the floor, the walk's start
# at phone size and the middle of the room, and the numbers
NR = "refs/n3-the-herders-round-tent/"
TENT = {
    "n3-the-herders-round-tent": dict(
        pairs=[
            ("main", "n3-out-the-herders-round-tent.png", None, "His painting", "Model, about the same angle",
             dict(persp=True, pos=[-5.6, 8.0, 13.0], look=[0.0, 1.0, 0.0], fov=29), "main"),
            ("front", NR + "exterior-four-views.png", (0, 0, 728, 480), "FRONT", "Model, front",
             dict(az=0, el=0, center=[0, 2.35, 0], half=3.45, hide=["ground"]), "out"),
            ("rear", NR + "exterior-four-views.png", (728, 0, 1456, 480), "REAR", "Model, rear",
             dict(az=180, el=0, center=[0, 2.35, 0], half=3.45, hide=["ground"]), "out"),
            ("left", NR + "exterior-four-views.png", (0, 520, 728, 1080), "LEFT SIDE", "Model, left side",
             dict(az=-90, el=0, center=[0, 2.35, 0], half=3.45, hide=["ground"]), "out"),
            ("right", NR + "exterior-four-views.png", (728, 520, 1456, 1080), "RIGHT SIDE", "Model, right side",
             dict(az=90, el=0, center=[0, 2.35, 0], half=3.45, hide=["ground"]), "out"),
            ("in_front", NR + "interior-four-walls.png", (20, 70, 708, 450), "Inside: FRONT (entry)", "Model, door wall",
             dict(persp=True, pos=[0, 1.5, -2.0], look=[0, 1.5, 2.8], fov=72), "in"),
            ("in_left", NR + "interior-four-walls.png", (748, 70, 1436, 450), "Inside: LEFT", "Model, left wall",
             dict(persp=True, pos=[2.0, 1.5, 0.0], look=[-2.8, 1.5, 0.0], fov=72), "in"),
            ("in_back", NR + "interior-four-walls.png", (20, 590, 708, 970), "Inside: BACK", "Model, back wall",
             dict(persp=True, pos=[0, 1.5, 2.0], look=[0, 1.5, -2.8], fov=72), "in"),
            ("in_right", NR + "interior-four-walls.png", (748, 590, 1436, 970), "Inside: RIGHT", "Model, right wall",
             dict(persp=True, pos=[-2.0, 1.5, 0.0], look=[2.8, 1.5, 0.0], fov=72), "in"),
            ("room", NR + "empty-interior.png", None, "The empty room", "Model, from the doorway (leaf hidden)",
             dict(persp=True, pos=[0, 1.7, 2.8], look=[0, 1.9, -2.5], fov=70, hide=["door"]), "in"),
            ("furnished", "n3-in-the-herders-round-tent.png", None, "His furnished room",
             "Model (no furniture: not part of it)", dict(persp=True, pos=[0, 1.7, 2.4], look=[0, 1.6, -2.5], fov=62, door=90),
             "in"),
        ],
        corners=[("fr", 40, 22, "Model, front-right corner"), ("fl", -40, 22, "Model, front-left corner"),
                 ("br", 140, 26, "Model, back-right corner"), ("bl", -140, 26, "Model, back-left corner")],
        extra=[("top", dict(az=0, el=90, center=[0, 0, 0], half=6.1), "From straight above"),
               ("lowback", dict(persp=True, pos=[-2.5, 0.5, -7.5], look=[0, 2.2, 0], fov=50), "From low behind"),
               ("roofclose", dict(persp=True, pos=[2.0, 5.6, 3.6], look=[0, 3.7, 0], fov=45), "The roof and cap close up"),
               ("eaves", dict(persp=True, pos=[1.7, 1.1, 4.4], look=[-0.3, 1.1, 2.8], fov=55, door=90),
                "The doorway's side and threshold"),
               ("door_out", dict(persp=True, pos=[0.6, 1.7, 6.2], look=[0, 1.5, 3.0], fov=50), "The door shut, outside"),
               ("door_out_open", dict(persp=True, pos=[0.6, 1.7, 6.2], look=[0, 1.5, 3.0], fov=50, door=90),
                "The door open, outside"),
               ("door_in", dict(persp=True, pos=[0.4, 1.6, -0.5], look=[0, 1.4, 3.0], fov=60), "The door shut, inside"),
               ("door_in_open", dict(persp=True, pos=[0.4, 1.6, -0.5], look=[0, 1.4, 3.0], fov=60, door=90),
                "The door open, inside"),
               ("leaf_edge", dict(persp=True, pos=[-1.8, 1.6, 0.7], look=[-0.7, 1.2, 1.9], fov=55, door=90),
                "The open leaf's edge and back"),
               ("hang_back", dict(persp=True, pos=[2.4, 2.0, 0.4], look=[2.9, 1.7, -0.6], fov=60),
                "A hanging's edge, from the side"),
               ("up", dict(persp=True, pos=[0.2, 1.6, 0.3], look=[0, 6, 0], fov=85), "Straight up at the crown"),
               ("floor", dict(persp=True, pos=[0, 3.0, 1.5], look=[0, 0.1, -0.8], fov=70), "The floor"),
               ("walk", None, "The walk's start (phone, eye 1.6 m)"),
               ("mid", dict(persp=True, pos=[0.3, 1.7, 0.2], look=[-2.0, 1.5, -2.0], fov=80, w=412, h=915),
                "Standing in the middle (phone)")],
    )}
# ---- the fortune tent (N2): as the round tent, with no door leaf: the doorway with its beads from outside and inside,
# the cap and moth, a tassel, a guy rope with its peg and a crook lantern close up from two sides each
N2R = "refs/n2-the-fortune-tent/"


def _n2_lines(man):
    nt = man["nodes"]; wm = man["walls_m"]; dr = man["door"]; op = dr["opening_m"]; cw = dr["clear_way_m"]
    return [
        (f"Sculpt {man['sculpt_triangles']:,} triangles", INK),
        (f"Game model {man['triangles']:,} triangles", INK),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[:3]), SOFT),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[3:]), SOFT),
        (f"GLB {man['kb'] / 1024:.1f} MB · {len(man['textures'])} texture sets", INK),
        ("SIZE (a proposal for you to confirm)", GOLD),
        (f"Room inside {wm['inside_diameter']} m across at the floor", INK),
        (f"Tent {wm['outside_diameter']} m across at its foot outside", INK),
        (f"  {wm['height']} m to the moth's wings", SOFT),
        (f"Wall meets the ceiling {wm['wall_height']} m up", INK),
        (f"  cloth {wm['thickness']} m thick; eaves {wm['eaves_m']['height']} m", SOFT),
        (f"Gold cap from {wm['roof']['cap_foot_m']} m; inside crown {wm['roof']['inside_crown_ring_m']} m", INK),
        (f"Doorway {op['x'][1] - op['x'][0]:.2f} m wide, {op['top']:.2f} m tall", INK),
        (f"  curtains leave {cw['x'][1] - cw['x'][0]:.2f} m clear up to {cw['top']} m", SOFT),
        (f"Floor {wm['floor']} m up; carpet {wm['carpet_m']['diameter']} m across", INK),
        (f"{wm['guy_ropes']['count']} guy ropes, pegs {wm['guy_ropes']['peg_radius_m']} m out", INK),
        (f"No door leaf: {dr['beads']['strings']} bead strings", SOFT), ("  you walk through them", SOFT),
    ]


TENT["n2-the-fortune-tent"] = dict(
    pairs=[
        ("main", "n2-out-the-fortune-tent.png", None, "His painting", "Model, about the same angle",
         dict(persp=True, pos=[-3.84, 7.8, 14.3], look=[0.0, 1.8, 0.0], fov=28), "main"),
        ("front", N2R + "exterior-four-views.png", (0, 0, 728, 480), "FRONT", "Model, front",
         dict(az=0, el=0, center=[0, 2.4, 0], half=4.0, hide=["ground"]), "out"),
        ("rear", N2R + "exterior-four-views.png", (728, 0, 1456, 480), "REAR", "Model, rear",
         dict(az=180, el=0, center=[0, 2.4, 0], half=4.0, hide=["ground"]), "out"),
        ("left", N2R + "exterior-four-views.png", (0, 520, 728, 1015), "LEFT SIDE", "Model, left side",
         dict(az=-90, el=0, center=[0, 2.4, 0], half=4.0, hide=["ground"]), "out"),
        ("right", N2R + "exterior-four-views.png", (728, 520, 1456, 1015), "RIGHT SIDE", "Model, right side",
         dict(az=90, el=0, center=[0, 2.4, 0], half=4.0, hide=["ground"]), "out"),
        ("in_front", N2R + "interior-four-walls.png", (30, 108, 712, 452), "Inside: FRONT (entry)", "Model, door wall",
         dict(persp=True, pos=[0, 1.45, -2.2], look=[0, 1.45, 2.8], fov=58), "in"),
        ("in_left", N2R + "interior-four-walls.png", (743, 108, 1425, 452), "Inside: LEFT", "Model, left wall",
         dict(persp=True, pos=[2.2, 1.45, 0.0], look=[-2.8, 1.45, 0.0], fov=58), "in"),
        ("in_back", N2R + "interior-four-walls.png", (30, 583, 712, 927), "Inside: BACK", "Model, back wall",
         dict(persp=True, pos=[0, 1.45, 2.2], look=[0, 1.45, -2.8], fov=58), "in"),
        ("in_right", N2R + "interior-four-walls.png", (743, 583, 1425, 927), "Inside: RIGHT", "Model, right wall",
         dict(persp=True, pos=[-2.2, 1.45, 0.0], look=[2.8, 1.45, 0.0], fov=58), "in"),
        ("room", N2R + "empty-interior.png", None, "The empty room", "Model, from the doorway",
         dict(persp=True, pos=[0, 1.6, 2.15], look=[0, 1.75, -2.5], fov=74, hide=["beads"]), "in"),
        ("furnished", "n2-in-the-fortune-tent.png", None, "His furnished room",
         "Model (no furniture: not part of it)", dict(persp=True, pos=[0, 1.6, 2.15], look=[0, 1.6, -2.5], fov=66,
                                                      hide=["beads"]), "in"),
    ],
    corners=[("fr", 40, 22, "Model, front-right corner"), ("fl", -40, 22, "Model, front-left corner"),
             ("br", 140, 26, "Model, back-right corner"), ("bl", -140, 26, "Model, back-left corner")],
    corner_view=dict(center=[0, 2.1, 0], half=4.6),
    extra=[("top", dict(az=0, el=90, center=[0, 0, 0], half=4.4), "From straight above"),
           ("lowback", dict(persp=True, pos=[-2.5, 0.5, -8.5], look=[0, 2.2, 0], fov=50), "From low behind"),
           ("roofclose", dict(persp=True, pos=[1.3, 5.0, 2.2], look=[0, 4.15, 0], fov=34), "The cap and moth close up"),
           ("roofback", dict(persp=True, pos=[-1.0, 5.2, -2.3], look=[0, 4.15, 0], fov=34), "The cap and moth from behind"),
           ("door_out", dict(persp=True, pos=[0.3, 1.5, 6.0], look=[0, 1.3, 3.0], fov=46), "The doorway and beads, outside"),
           ("door_in", dict(persp=True, pos=[0.2, 1.5, 0.2], look=[0, 1.3, 3.0], fov=62), "The doorway and beads, inside"),
           ("tassel_a", dict(persp=True, pos=[1.95, 2.1, 3.15], look=[1.39, 2.06, 2.25], fov=36), "A tassel, from outside"),
           ("tassel_b", dict(persp=True, pos=[2.35, 2.1, 1.70], look=[1.39, 2.06, 2.25], fov=36), "The same tassel, from its side"),
           ("rope_a", dict(persp=True, pos=[3.9, 1.0, 3.4], look=[3.15, 0.45, 1.85], fov=46), "A guy rope and its peg"),
           ("rope_b", dict(persp=True, pos=[4.8, 0.9, 0.7], look=[3.15, 0.45, 1.85], fov=46), "The same, from the other side"),
           ("lant_a", dict(persp=True, pos=[1.75, 1.95, 5.0], look=[1.6, 2.0, 3.05], fov=42), "The purple lantern on its crook"),
           ("lant_b", dict(persp=True, pos=[3.7, 2.1, 3.5], look=[1.6, 2.0, 3.05], fov=42), "The same, from the side"),
           ("up", dict(persp=True, pos=[0.2, 1.6, 0.3], look=[0, 6, 0], fov=85), "Straight up at the ceiling"),
           ("floor", dict(persp=True, pos=[0, 3.35, 0.01], look=[0, 0, 0], fov=96), "The floor from above"),
           ("walk", None, "The walk's start (phone, eye 1.6 m)"),
           ("mid", dict(persp=True, pos=[0.3, 1.7, 0.2], look=[-2.0, 1.5, -2.0], fov=80, w=412, h=915),
            "Standing in the middle (phone)")],
    order=[("top", "lowback"), ("roofclose", "roofback"), ("door_out", "door_in"), ("tassel_a", "tassel_b"),
           ("rope_a", "rope_b"), ("lant_a", "lant_b"), ("up", "floor"), ("walk", "mid")],
    lines=_n2_lines,
)
SQUARE_T = ("top", "up", "floor", "roofclose", "door_out", "door_out_open", "door_in", "door_in_open")


def main_tent(out, bid, man):
    T = TENT[bid]; glb = os.path.join(OUT, man["file"])
    os.makedirs(TMP, exist_ok=True)
    specs = []
    for v, pic, box, la, lb, sp, kind in T["pairs"]:
        s = dict(name=v, **sp)
        s.update(w=1280, h=800) if kind == "in" else (s.update(w=1440, h=960) if kind == "main" else s.update(w=1100, h=900))
        specs.append(s)
    for v, az, el, _ in T["corners"]:
        specs.append(dict(name=v, az=az, el=el, w=1000, h=900, **T.get("corner_view", dict(center=[0, 1.9, 0], half=4.4))))
    wk = man["walk"]; so = wk["start_outside"]; eye = wk["eye_height_m"]
    for v, sp, _ in T["extra"]:
        if v == "walk":           # the viewer's walking camera on a phone held upright: 80 degrees up and down
            p_ = so["position_m"]
            sp = dict(persp=True, pos=[p_[0], p_[1] + eye, p_[2]], look=so["look_at_m"], fov=80, w=412, h=915)
        if v == "mid":            # the walk's inside spot (the middle of the room), on the same phone
            si = wk["start_inside"]; p_ = si["position_m"]
            sp = dict(persp=True, pos=[p_[0], p_[1] + eye, p_[2]], look=si["look_at_m"], fov=80, w=412, h=915)
        s = dict(name=v, **sp); s.setdefault("w", 1000); s.setdefault("h", 1000 if v in SQUARE_T else 760)
        specs.append(s)
    files, names = render(os.path.join(TMP, bid), glb, specs)
    R = {os.path.basename(f)[len(bid) + 1:-4]: Image.open(f).convert("RGB") for f in files}
    print("nodes in the GLB:", names)

    rows = []; f_lab = font(30, True); f_sm = font(26)
    for v, pic, box, la, lb, sp, kind in T["pairs"]:
        P = Image.open(os.path.join(ART, pic)).convert("RGB")
        if box:
            P = P.crop(box)
        pbg = tuple(int(x) for x in np.median(np.asarray(P)[:6].reshape(-1, 3), 0))
        if kind == "in":
            rows.append((la, lb, fit(P, TILE, 440), fit(R[v], TILE, 440)))
        elif kind == "main":
            rows.append((la, lb, fit(P, TILE, 470), fit(R[v], TILE, 470)))
            for (va, *_, la2), (vb, *_, lb2) in zip(T["corners"][0::2], T["corners"][1::2]):
                rows.append((la2, lb2, fit(R[va], TILE, 560, BG), fit(R[vb], TILE, 560, BG)))
        else:
            rows.append((la, lb, fit(P, TILE, 470, pbg), fit(R[v], TILE, 470, BG)))
    ex = {v: (lab, R[v]) for v, _, lab in T["extra"]}
    order = T.get("order", [("top", "lowback"), ("roofclose", "eaves"), ("door_out", "door_out_open"),
                            ("door_in", "door_in_open"), ("leaf_edge", "hang_back"), ("up", "floor"), ("walk", "mid")])
    for a, b in order:
        A, Bq = ex[a][1], ex[b][1]
        hh = 1000 if a == "walk" else (TILE if a in SQUARE_T else 530)
        rows.append((ex[a][0], ex[b][0], fit(A, TILE, hh, BG if a == "top" else None, 4), fit(Bq, TILE, hh, None, 4)))

    nt = man["nodes"]; wm = man["walls_m"]; dr = man["door"]; op = dr["opening_m"]
    lines = T["lines"](man) if "lines" in T else [
        (f"Sculpt {man['sculpt_triangles']:,} triangles", INK),
        (f"Game model {man['triangles']:,} triangles", INK),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[:3]), SOFT),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[3:]), SOFT),
        (f"GLB {man['kb'] / 1024:.1f} MB · {len(man['textures'])} texture sets", INK),
        ("SIZE (a proposal for you to confirm)", GOLD),
        (f"Room inside {wm['inside_diameter']} m across at the floor", INK),
        (f"Tent {wm['outside_diameter']} m across outside, {wm['height']} m to the pipe's cap", INK),
        (f"Wall {wm['wall_height']} m high, felt {wm['thickness']} m thick", INK),
        (f"Crown ring's collar {wm['roof']['collar_top_m']} m up", INK),
        (f"Door opening {op['x'][1] - op['x'][0]:.2f} m wide, {op['top']:.2f} m tall", INK),
        (f"  ({op['top'] - op['bottom']:.2f} m clear above the {dr['threshold_m']} m threshold)", SOFT),
        (f"Floor {wm['floor']} m up", INK),
        (f"{wm['guy_ropes']['count']} guy ropes, pegs {wm['guy_ropes']['peg_radius_m']} m out", INK),
        ("Door hinged on its left (seen from outside);", SOFT), ("  it opens into the room", SOFT),
    ]
    head_h = 170; lab_h = 46
    H = head_h + sum(lab_h + r[2].height + GAP for r in rows) + lab_h + 46 * len(lines) + 60
    S = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(S)
    d.text((W // 2, 50), man["name"], fill=INK, font=font(56, True), anchor="mm")
    d.text((W // 2, 115), "his pictures (left) beside the game model (right)", fill=SOFT, font=font(30), anchor="mm")
    y = head_h; x0, x1 = (W - 2 * TILE - GAP) // 2, (W + GAP) // 2
    for la, lb, a, b in rows:
        d.text((x0 + 6, y + 8), la, fill=GOLD, font=f_lab); d.text((x1 + 6, y + 8), lb, fill=GOLD, font=f_lab)
        y += lab_h
        S.paste(a, (x0, y)); S.paste(b, (x1, y)); y += a.height + GAP
    d.text((x0 + 6, y + 8), "Numbers", fill=GOLD, font=f_lab); y += lab_h
    for t, c in lines:
        d.text((x0 + 10, y), t, fill=c, font=f_sm); y += 46
    S.save(out, quality=86)
    print(out, S.size, round(os.path.getsize(out) / 1e6, 2), "MB")


def main():
    out = sys.argv[1]; bid = sys.argv[2] if len(sys.argv) > 2 else "u3-the-old-stone-house"
    man = {m["id"]: m for m in json.load(open(os.path.join(OUT, "manifest.json")))}[bid]
    if bid in TOWER:
        return main_tower(out, bid, man)
    if bid in GATE:
        return main_gate(out, bid, man)
    if bid in TENT:
        return main_tent(out, bid, man)
    glb = os.path.join(OUT, man["file"])
    os.makedirs(TMP, exist_ok=True)
    specs = []
    for v, *_ in PAIRS[bid]:
        s = dict(name=v, **VIEWS[v])
        if v == "inside":
            s.update(w=1280, h=720)
        else:
            s.update(w=1200, h=1200, half=4.7, center=[0.0, 1.9, 0.6])
            if v != "three":
                s["hide"] = ["ground"]            # the elevations: the house, as his straight-on views draw it
        specs.append(s)
    specs.append(dict(name="top", **VIEWS["top"], w=1200, h=1200, half=4.6, center=[0.0, 1.0, 0.75]))
    for v, az, el, _ in CORNERS:
        specs.append(dict(name=v, az=az, el=el, w=1200, h=1200, half=5.2, center=[0.0, 1.5, 0.75]))
    files, names = render(os.path.join(TMP, bid), glb, specs)
    R = {os.path.basename(f)[len(bid) + 1:-4]: Image.open(f).convert("RGB") for f in files}
    print("nodes in the GLB:", names)

    rows = []
    f_lab = font(30, True); f_sm = font(26)
    for v, pic, box, lab_a, lab_b in PAIRS[bid]:
        P = Image.open(os.path.join(ART, pic)).convert("RGB")
        if box:
            P = P.crop(box)
        pbg = tuple(int(x) for x in np.median(np.asarray(P)[:6].reshape(-1, 3), 0))
        h = 400 if v == "inside" else (480 if v == "three" else 560)
        a = fit(P, TILE, h, None if v in ("inside",) else pbg)
        b = fit(R[v], TILE, h, None if v == "inside" else BG)
        rows.append((lab_a, lab_b, a, b))
        if v == "three":                  # right after his painting: the model as a player sees it
            for (va, *_, la), (vb, *_, lb) in zip(CORNERS[0::2], CORNERS[1::2]):
                rows.append((la, lb, fit(R[va], TILE, 560, BG), fit(R[vb], TILE, 560, BG)))
    top = fit(R["top"], TILE, TILE, BG)

    nt = man["nodes"]; wm = man["walls_m"]; dr = man["door"]; ins = man["inside"]
    lines = [
        (f"Sculpt {man['sculpt_triangles']:,} triangles", INK),
        (f"Game model {man['triangles']:,} triangles", INK),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[:3]), SOFT),
        ("  " + " · ".join(f"{k} {v['triangles']:,}" for k, v in list(nt.items())[3:]), SOFT),
        (f"GLB {man['kb'] / 1024:.1f} MB · 2048 px textures", INK),
        ("SIZE (a proposal for you to confirm)", GOLD),
        (f"Walls {wm['length']} x {wm['depth']} m, {wm['thickness']} m thick", INK),
        (f"Eaves {wm['eaves']} m · ridge {wm['ridge_ends']} m", INK),
        (f"Chimney top {wm['chimney_top']} m", INK),
        (f"Door 1.9 m tall · floor {wm['floor']} m up", INK),
        (f"Room inside {ins['floor_rect_m']['x'][1] * 2:.1f} x {ins['floor_rect_m']['z'][1] * 2:.2f} m", INK),
        ("Door hinge on its left (seen from", SOFT), ("  outside); it opens inward", SOFT),
    ]
    head_h = 170; lab_h = 46
    H = head_h + sum(lab_h + r[2].height + GAP for r in rows) + lab_h + TILE + 60
    S = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(S)
    d.text((W // 2, 50), man["name"], fill=INK, font=font(56, True), anchor="mm")
    d.text((W // 2, 115), "his pictures (left) beside the game model (right)", fill=SOFT, font=font(30), anchor="mm")
    y = head_h
    x0, x1 = (W - 2 * TILE - GAP) // 2, (W + GAP) // 2
    for lab_a, lab_b, a, b in rows:
        d.text((x0 + 6, y + 8), lab_a, fill=GOLD, font=f_lab); d.text((x1 + 6, y + 8), lab_b, fill=GOLD, font=f_lab)
        y += lab_h
        S.paste(a, (x0, y)); S.paste(b, (x1, y)); y += a.height + GAP
    d.text((x0 + 6, y + 8), "From above: the roof is open", fill=GOLD, font=f_lab)
    d.text((x1 + 6, y + 8), "Numbers", fill=GOLD, font=f_lab)
    y += lab_h
    S.paste(top, (x0, y))
    ty = y + 10
    for t, c in lines:
        d.text((x1 + 10, ty), t, fill=c, font=f_sm); ty += 46 if not t.startswith("  ") else 40
    S.save(out, quality=86)
    print(out, S.size, round(os.path.getsize(out) / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
