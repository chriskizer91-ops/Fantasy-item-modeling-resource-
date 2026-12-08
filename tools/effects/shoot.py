"""Screenshots of the effects viewer for checking: python3 -I tools/effects/shoot.py viewer.html out_prefix i fx t [w h]"""
import sys
from playwright.sync_api import sync_playwright

html, prefix, i, fx, t = sys.argv[1:6]
w, h = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (412, 915)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                          args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto(f"file://{html}?still&i={i}&fx={fx}&t={t}&yaw=0")
    pg.wait_for_function("document.body.dataset.ready === '1'", timeout=120000)
    out = f"{prefix}_{i}_{fx}_{t}.png"
    pg.screenshot(path=out)
    print(out, "errors:", errs or "none")
    b.close()
