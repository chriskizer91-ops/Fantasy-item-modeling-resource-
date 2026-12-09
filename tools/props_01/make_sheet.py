"""Make the proof sheet: for each item, his picture beside the game model drawn from the same
angle, then front, right side, back, top and three-quarter views, with the numbers.

Run:  python3 -I make_sheet.py out.jpg id [id ...]     (ids as in manifest.json)
Draws with render.py (one headless Chrome at a time).
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from render import render

REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, "collections", "altar-pieces-and-places", "models", "props")
ART = os.path.join(REPO, "collections", "altar-pieces-and-places", "art")
TMP = "/home/claude/work/props01/sheet"
BG = (29, 22, 38); INK = (243, 232, 214); SOFT = (191, 174, 153); GOLD = (231, 185, 106)
PICVIEW = {}


def font(sz, bold=False):
    for f in (["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"] if bold else []) + \
             ["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(f):
            return ImageFont.truetype(f, sz)
    return ImageFont.load_default()


def bbox_of(im, bg, tol=18):
    a = np.asarray(im.convert("RGB")).astype(int)
    m = (np.abs(a - np.array(bg)).sum(-1) > tol)
    m = nd.binary_opening(m, iterations=1)
    ys, xs = np.nonzero(m)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def matched(pic, ren, size):
    """Scale and place the model render so the item fills the same box as in his picture."""
    pb = bbox_of(pic, (0, 0, 0), 30); rb = bbox_of(ren, BG)
    s = (pb[3] - pb[1]) / (rb[3] - rb[1])
    crop = ren.crop(rb).resize((max(1, round((rb[2] - rb[0]) * s)), max(1, round((rb[3] - rb[1]) * s))), Image.LANCZOS)
    out = Image.new("RGB", pic.size, BG)
    cx = (pb[0] + pb[2]) / 2 - crop.width / 2
    out.paste(crop, (round(cx), pb[1]))
    return out.resize((size, size), Image.LANCZOS)


def fit(im, size, margin=8):
    """Crop a view to the model and fit it to the tile, so thin or small views still show."""
    try:
        b = bbox_of(im, BG)
    except ValueError:
        return im.resize((size, size))
    c = im.crop(b); k = min((size - 2 * margin) / c.width, (size - 2 * margin) / c.height, 2.5)
    c = c.resize((max(1, int(c.width * k)), max(1, int(c.height * k))), Image.LANCZOS)
    out = Image.new("RGB", (size, size), BG); out.paste(c, ((size - c.width) // 2, (size - c.height) // 2))
    return out


def art_path(i):
    """His picture for item i, whatever its file type (.png or .jpg); None when the item was built from words.
    A prop's picture sits in a reference pack (art/refs/...), so it is found through the catalog: the model's
    catalog_id (in the manifest) gives the row, and the row's art_file gives the picture."""
    for ext in (".png", ".jpg", ".jpeg"):
        if os.path.exists(os.path.join(ART, i + ext)):
            return os.path.join(ART, i + ext)
    try:
        import csv
        cid = next(m for m in json.load(open(os.path.join(OUT, "manifest.json"))) if m["id"] == i).get("catalog_id")
        row = next(r for r in csv.DictReader(open(os.path.join(os.path.dirname(ART), "catalog.csv"))) if r["id"] == cid)
        f = os.path.join(os.path.dirname(ART), row["art_file"])
        return f if row["art_file"] and os.path.exists(f) else None
    except (StopIteration, OSError, KeyError):
        return None


def view_picture(i):
    """The picture to put beside the model. For a picture with several views of the weapon (two views side by side, a
    turnaround sheet) the item script saves a copy of the ONE view the model is matched to, with the background
    painted black, as /home/claude/work/props01/<id>/sheet-picture.png; that copy is used. Otherwise his picture."""
    one = f"/home/claude/work/props01/{i}/sheet-picture.png"
    return one if os.path.exists(one) else art_path(i)


def square(pic):
    """Keep his picture's shape: pad it to a square with black, don't squash it."""
    side = max(pic.size)
    sq = Image.new("RGB", (side, side), (0, 0, 0)); sq.paste(pic, ((side - pic.width) // 2, (side - pic.height) // 2))
    return sq


def main():
    out = sys.argv[1]; ids = sys.argv[2:]
    if out.endswith("-sheet") or ids == ["--all"]:
        man_all = json.load(open(os.path.join(OUT, "manifest.json")))
        allids = [m["id"] for m in man_all]
        per = 6
        for k in range(0, len(allids), per):
            sys.argv = [sys.argv[0], f"{out}-{k // per + 1}.jpg"] + allids[k:k + per]
            main()
        return
    os.makedirs(TMP, exist_ok=True)
    man = {m["id"]: m for m in json.load(open(os.path.join(OUT, "manifest.json")))}
    W = 1080; blocks = []
    for i in ids:
        m = man[i]
        glb = os.path.join(OUT, m["file"])
        pre = os.path.join(TMP, i)
        pv = {k: v for k, v in (m.get("pic_view") or PICVIEW.get(i, {})).items() if k in ("roll", "tilt", "back")}
        render(pre + "_p", glb, ["pic"], size=900, **pv)
        render(pre + "_v", glb, ["front", "right", "back", "top", "three"], size=420)
        described = art_path(i) is None   # built from words: there is no picture
        if described:
            render(pre + "_q", glb, ["pic"], size=900, **{**pv, "back": 0 if pv.get("back") else 1})
            left = fit(Image.open(pre + "_p_pic.png").convert("RGB"), 530)
            right = fit(Image.open(pre + "_q_pic.png").convert("RGB"), 530)
        else:
            pic = square(Image.open(view_picture(i)).convert("RGB"))
            ren = Image.open(pre + "_p_pic.png").convert("RGB")
            left = pic.resize((530, 530), Image.LANCZOS)
            right = matched(pic, ren, 530)
        B = Image.new("RGB", (W, 60 + 530 + 34 + 210 + 34 + 140), BG)
        d = ImageDraw.Draw(B)
        d.text((12, 10), m["name"], font=font(30, True), fill=INK)
        d.text((W - 12, 18), "proposal sizes", font=font(16), fill=SOFT, anchor="ra")
        B.paste(left, (6, 60)); B.paste(right, (544, 60))
        d.text((12, 596), "Built from a written description (no picture): one side" if described else
               "His picture (one view of it, background blacked)" if view_picture(i) != art_path(i) else "His picture", font=font(18), fill=SOFT)
        d.text((550, 596), "The other side" if described else "Game model, same angle", font=font(18), fill=SOFT)
        names = ["front", "right", "back", "top", "three"]
        his = "back" if (m.get("pic_view") or {}).get("back") else "front"     # which side his picture shows
        labels = ["front (+Z)" + ("" if described else ", his side" if his == "front" else ", copied side"), "side (+X)",
                  "back (-Z)" + (", his side" if his == "back" and not described else ""),
                  "end-on (from the tip)" if m["group"] == "blades" else "top", "three-quarter"]
        y0 = 630
        for k, (nm, lb) in enumerate(zip(names, labels)):
            im = fit(Image.open(f"{pre}_v_{nm}.png").convert("RGB"), 210)
            B.paste(im, (6 + k * 214, y0))
            d.text((6 + k * 214 + 105, y0 + 214), lb, font=font(16), fill=SOFT, anchor="ma")
        sz = m["size_m"]
        lines = [f"Sculpt {m['sculpt_triangles']:,} triangles  ->  game model {m['triangles']:,} triangles   "
                 f"File {m['kb']:,} KB",
                 "Parts: " + ", ".join(f"{k} {v['triangles']:,}" for k, v in m.get("nodes", {}).items()),
                 f"Size {sz[0]*100:.1f} x {sz[1]*100:.1f} x {sz[2]*100:.1f} cm (wide x tall x deep).  {m.get('size_note','')}"]
        d.text((12, y0 + 246), lines[0], font=font(18), fill=GOLD)
        d.text((12, y0 + 270), lines[1], font=font(15), fill=SOFT)
        import textwrap
        for k, ln in enumerate(textwrap.wrap(lines[2], 118)[:4]):
            d.text((12, y0 + 292 + 19 * k), ln, font=font(15), fill=INK)
        blocks.append(B)
    head = Image.new("RGB", (W, 110), BG); d = ImageDraw.Draw(head)
    d.text((12, 14), "Fantasy Objects  -  3D models", font=font(34, True), fill=INK)
    words = [i for i in ids if art_path(i) is None]
    sub = ("Built from written descriptions, with no picture. See descriptions.md." if len(words) == len(ids) else
           "His picture beside the game model from the same angle, then five more views.")
    d.text((12, 64), sub, font=font(18), fill=SOFT)
    H = head.height + sum(b.height + 16 for b in blocks)
    S = Image.new("RGB", (W, H), BG); S.paste(head, (0, 0)); y = head.height
    for b in blocks:
        S.paste(b, (0, y)); y += b.height + 16
        ImageDraw.Draw(S).line([(12, y - 8), (W - 12, y - 8)], fill=(74, 60, 90), width=2)
    assert S.height <= 7900
    S.save(out, quality=88)
    print(out, S.size)


if __name__ == "__main__":
    main()
