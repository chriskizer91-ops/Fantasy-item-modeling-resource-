"""One strip per weapon from an effects viewer: Plain, Shadow, Fate charging, Fate releasing, side by side.

Run:  python3 -I tools/effects/preview_strip.py viewer.html out_folder id [id ...]
(ids in the order they are packed in the viewer). Writes out_folder/effects-preview-<id>.jpg (1800 px wide).
Fate's flash comes 2.8 seconds into each 3.4 second charge, so the release is shot at 2.9 seconds.
"""
import os, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

html, out = os.path.abspath(sys.argv[1]), sys.argv[2]
ids = sys.argv[3:]
SHOTS = [("none", 1), ("shadow", 2.5), ("fate", 2.5), ("fate", 2.9)]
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
        for fx, t in SHOTS:
            pg.goto(f"file://{html}?still&i={i}&fx={fx}&t={t}&yaw=0")
            pg.wait_for_function("document.body.dataset.ready === '1'", timeout=180000)
            f = os.path.join(tmp, f"{i}_{fx}_{t}.png"); pg.screenshot(path=f)
            tiles.append(Image.open(f).convert("RGB").resize((450, 999), Image.LANCZOS))
        S = Image.new("RGB", (1800, 999))
        for k, im in enumerate(tiles):
            S.paste(im, (k * 450, 0))
        f = os.path.join(out, f"effects-preview-{name}.jpg"); S.save(f, quality=88); print(f)
    print("page errors:", errs or "none")
    b.close()
