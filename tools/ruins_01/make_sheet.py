"""Make the proof sheet for a building: a tall page for a phone. Each of his pictures sits beside the
game model drawn from the same side: the main painting (three-quarter); then the model alone from its
four corners (the angles a player sees it from: two front corners, two back corners); then front, rear,
left, right, the empty room inside; then the model from above (the open roof) and the numbers.

Run:  python3 -I make_sheet.py out.jpg [id]      (id as in manifest.json; default the old stone house)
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


def main():
    out = sys.argv[1]; bid = sys.argv[2] if len(sys.argv) > 2 else "u3-the-old-stone-house"
    man = {m["id"]: m for m in json.load(open(os.path.join(OUT, "manifest.json")))}[bid]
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
