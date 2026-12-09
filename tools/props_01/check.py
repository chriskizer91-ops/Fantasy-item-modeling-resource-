"""Quick check: his picture, the model from the picture's angle, and five more views in one image.
Run: python3 -I check.py <id> [size]"""
import json, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import render
from make_sheet import matched, art_path, view_picture, square, OUT
i = sys.argv[1]; S = "/home/claude/work/props01/scratch/"
d = json.load(open(f"/home/claude/work/props01/{i}.json"))
glb = os.path.join(OUT, d["file"]); pv = d.get("pic_view", {})
os.makedirs(S, exist_ok=True)
render(S + f"ck_{i}_p", glb, ["pic"], size=700, **{k: v for k, v in pv.items() if k in ("roll", "tilt", "back")})
render(S + f"ck_{i}_v", glb, ["front", "right", "back", "top", "three"], size=400)
M = Image.new("RGB", (1800, 900), (29, 22, 38))
pp = view_picture(i)
if pp:
    pic = square(Image.open(pp).convert("RGB"))
    M.paste(pic.resize((450, 450)), (0, 0)); M.paste(matched(pic, Image.open(S + f"ck_{i}_p_pic.png").convert("RGB"), 450), (450, 0))
else:   # built from a written description: no picture to compare with
    M.paste(Image.open(S + f"ck_{i}_p_pic.png").convert("RGB").resize((450, 450)), (0, 0))
for k, v in enumerate(["front", "right", "back", "top", "three"]):
    im = Image.open(S + f"ck_{i}_v_{v}.png").resize((360, 360))
    M.paste(im, ((k % 5) * 360, 470))
M.save(S + f"check_{i}.png"); print(S + f"check_{i}.png", d["triangles"], d["kb"], d["size_m"])
