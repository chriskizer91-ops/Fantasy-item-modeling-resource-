"""One strip per weapon showing how its hanging part hangs: point up, level, point down (each settled), and mid-swing.

Run:  python3 -I tools/effects/dangle_strip.py viewer.html out_folder id [id ...]
(ids in the order they are packed in the viewer, as for preview_strip.py). Writes out_folder/dangle-<id>.jpg
(1800 px wide: four phone-shaped stills side by side, each labelled) and reports page errors. The stills are shot in the Plain look;
the charm settles for 2.5 seconds in each pose, and the swing is shot 0.5 seconds in, from point up, as the cut ends.
"""
import os, sys, tempfile
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

html, out = os.path.abspath(sys.argv[1]), sys.argv[2]
ids = sys.argv[3:]
SHOTS = [("Point up", "pose=up"), ("Level", "pose=level"), ("Point down", "pose=down"), ("Mid-swing", "pose=up&swing=0.5")]
tmp = tempfile.mkdtemp()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                          args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": 412, "height": 915}, device_scale_factor=2)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    for i, name in enumerate(ids):
        tiles = []
        for label, qs in SHOTS:
            pg.goto(f"file://{html}?still&i={i}&fx=none&t=0&yaw=0&{qs}")
            pg.wait_for_function("document.body.dataset.ready === '1'", timeout=180000)
            f = os.path.join(tmp, f"{i}_{len(tiles)}.png"); pg.screenshot(path=f)
            tiles.append((label, Image.open(f).convert("RGB").resize((450, 999), Image.LANCZOS)))
        S = Image.new("RGB", (1800, 1027), (18, 13, 24)); d = ImageDraw.Draw(S)
        for k, (label, im) in enumerate(tiles):   # a label above each still
            S.paste(im, (k * 450, 28)); d.text((k * 450 + 12, 8), label, fill=(231, 185, 106))
        f = os.path.join(out, f"dangle-{name}.jpg"); S.save(f, quality=88); print(f)
    print("page errors:", errs or "none")
    b.close()
