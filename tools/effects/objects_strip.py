"""One strip per object from an objects viewer: lit, light off, Shadow, Fate charging, and mid-sway, side by side.

Run:  python3 -I tools/effects/objects_strip.py viewer.html out_folder id [id ...]
(ids in the order they are packed in the viewer). Writes out_folder/objects-preview-<id>.jpg (2250 px wide) and
reports page errors. The sway tile is the same as the first for an object that stands.
"""
import os, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

html, out = os.path.abspath(sys.argv[1]), sys.argv[2]
ids = sys.argv[3:]
SHOTS = [("lit", "fx=none&t=1"), ("off", "fx=none&t=1&light=0"), ("shadow", "fx=shadow&t=2.5"),
         ("fate", "fx=fate&t=2.5"), ("sway", "fx=none&t=1&sway=0.45")]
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
        for tag, qs in SHOTS:
            pg.goto(f"file://{html}?still&i={i}&{qs}&yaw=0")
            pg.wait_for_function("document.body.dataset.ready === '1'", timeout=180000)
            f = os.path.join(tmp, f"{i}_{tag}.png"); pg.screenshot(path=f)
            tiles.append(Image.open(f).convert("RGB").resize((450, 999), Image.LANCZOS))
        S = Image.new("RGB", (450 * len(tiles), 999))
        for k, im in enumerate(tiles):
            S.paste(im, (k * 450, 0))
        f = os.path.join(out, f"objects-preview-{name}.jpg"); S.save(f, quality=88); print(f)
    print("page errors:", errs or "none")
    b.close()
