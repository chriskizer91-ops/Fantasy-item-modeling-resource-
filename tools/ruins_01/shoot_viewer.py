"""Check the built ruins viewer the way he would use it on his phone (412 x 915, a Pixel 7a): it loads,
one finger turns the view, the door opens, "Step inside" goes in and one finger looks round.

Run:  python3 -I shoot_viewer.py viewer.html out_prefix
Writes out_prefix_1-loaded.png, _2-door-open, _3-turned, _4-inside, _5-inside-look, _6-door-shut and prints any page errors.
"""
import os, sys, time
from playwright.sync_api import sync_playwright


def drag(pg, x0, y0, dx, dy, steps=12):
    pg.mouse.move(x0, y0); pg.mouse.down()
    for k in range(1, steps + 1):
        pg.mouse.move(x0 + dx * k / steps, y0 + dy * k / steps); time.sleep(0.03)
    pg.mouse.up()


def main():
    html, pre = os.path.abspath(sys.argv[1]), sys.argv[2]
    errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                              args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = b.new_page(viewport={"width": 412, "height": 915}, device_scale_factor=2, has_touch=False)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        t = time.time()
        pg.goto("file://" + html)
        pg.wait_for_function("document.getElementById('msg').textContent === ''", timeout=240000)
        print(f"loaded in {time.time() - t:.1f} s")
        time.sleep(2); pg.screenshot(path=f"{pre}_1-loaded.png")
        pg.click("#door"); time.sleep(2.5); pg.screenshot(path=f"{pre}_2-door-open.png")
        drag(pg, 300, 450, -170, 30); time.sleep(2); pg.screenshot(path=f"{pre}_3-turned.png")
        pg.click("#inside"); time.sleep(2); pg.screenshot(path=f"{pre}_4-inside.png")
        drag(pg, 300, 450, -120, 0); time.sleep(2); pg.screenshot(path=f"{pre}_5-inside-look.png")
        pg.click("#inside"); pg.click("#door"); time.sleep(2.5); pg.screenshot(path=f"{pre}_6-door-shut.png")
        b.close()
    print("page errors:", errs or "none")


if __name__ == "__main__":
    main()
