"""A phone-shaped (1080 x 1920) picture of each model from his picture's angle on the plum background,
with its name, size and triangle count. Run: python3 -I phone_picture.py [id ...]   (writes /home/claude/work/props01/phone-<id>.png)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from render import render
from make_sheet import bbox_of, font, BG, INK, SOFT
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.dirname(HERE)), "collections", "altar-pieces-and-places", "models", "props")
ONLY = sys.argv[1:]
for m in json.load(open(os.path.join(OUT, "manifest.json"))):
    if (ONLY and m["id"] not in ONLY) or not os.path.exists(f"/home/claude/work/props01/{m['id']}.json"):
        continue
    pv = {k: v for k, v in m["pic_view"].items() if k in ("roll", "tilt", "back")}
    f = render(f"/home/claude/work/props01/scratch/ph_{m['id']}", os.path.join(OUT, m["file"]), ["pic"], size=1800, **pv)[0]
    im = Image.open(f).convert("RGB"); c = im.crop(bbox_of(im, BG))
    k = min(1000 / c.width, 1640 / c.height); c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS)
    S = Image.new("RGB", (1080, 1920), BG); S.paste(c, ((1080 - c.width) // 2, 200 + (1680 - c.height) // 2))
    d = ImageDraw.Draw(S)
    d.text((540, 70), m["name"], font=font(54, True), fill=INK, anchor="ma")
    tall = max(m["size_m"]) * 100
    d.text((540, 140), f"{tall:.0f} cm (proposal)  ·  {m['triangles']:,} triangles", font=font(32), fill=SOFT, anchor="ma")
    out = f"/home/claude/work/props01/phone-{m['id']}.png"; S.save(out); print(out)
