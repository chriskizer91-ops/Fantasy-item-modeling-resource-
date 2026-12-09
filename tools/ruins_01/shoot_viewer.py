"""Check the built ruins viewer the way he would use it on his phone (412 x 915, a Pixel 7a).

It proves, with pictures and numbers, that a building can be turned from outside AND walked through:
  1 loaded (outside view)      2 turned with one finger       3 Walk pressed: standing on the path
  4 walked forward into the shut door: it swings open         5 walked on through the doorway: inside
  6 dragged to look down the room   7 walked on: the far end of the room stops you
  8 Go outside                 9 Go inside (the jump button)  10 Outside view again
and prints where the walker stood at each step and any page errors.
A building with no door (an open gateway) skips the door-pushing; one whose inside is a passage open at both ends
(the manifest's inside.through) must let the walker in at the front and out at the back, and a side wall must stop
a straight line across it.

Run:  python3 -I shoot_viewer.py viewer.html out_prefix [id]   (or a page's http address in place of the file;
      id = which building, when the page holds more than one; none = the first)
It ends with WALK CHECK PASSED or a list of what failed.
"""
import os, sys, time
from playwright.sync_api import sync_playwright


def drag(pg, x0, y0, dx, dy, steps=12):
    pg.mouse.move(x0, y0); pg.mouse.down()
    for k in range(1, steps + 1):
        pg.mouse.move(x0 + dx * k / steps, y0 + dy * k / steps); time.sleep(0.03)
    pg.mouse.up()


def main():
    html, pre = sys.argv[1], sys.argv[2]
    which = "&id=" + sys.argv[3] if len(sys.argv) > 3 else ""
    url = html if html.startswith("http") else "file://" + os.path.abspath(html)      # a built file, or a served page
    errs, bad = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                              args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = b.new_page(viewport={"width": 412, "height": 915}, device_scale_factor=2, has_touch=False)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "Failed to load resource" not in m.text else None)
        pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 and not r.url.endswith("favicon.ico") else None)
        state = lambda: pg.evaluate("viewerState()")

        def shot(n, what):
            time.sleep(0.6); pg.screenshot(path=f"{pre}_{n}.png"); s = state(); print(f"{n:<16} {what:<46} {s}"); return s

        def walk(key, seconds):                   # hold a key the way a thumb holds the stick
            pg.keyboard.down(key); time.sleep(seconds); pg.keyboard.up(key)

        def push_stick(dx, dy, seconds):          # the on-screen stick itself
            r = pg.eval_on_selector("#stick", "e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }")
            pg.mouse.move(r[0], r[1]); pg.mouse.down(); pg.mouse.move(r[0] + dx, r[1] + dy, steps=4); time.sleep(seconds); pg.mouse.up()

        t = time.time()
        pg.goto(url + "?noturn" + which)
        pg.wait_for_function("document.getElementById('msg').textContent === ''", timeout=240000)
        print(f"loaded in {time.time() - t:.1f} s")
        time.sleep(1.5); shot("01-outside", "outside view")
        drag(pg, 300, 450, -170, 30); shot("02-turned", "one finger turned the building")
        pg.click("#walk"); s = shot("03-walk-start", "Walk: standing on the path, facing the door")
        if s["mode"] != "walk" or s["inside"]: bad.append("Walk did not start outside")
        z0 = s["z"]; info = pg.evaluate("viewerInfo()")
        # The checking browser draws slowly (no graphics card), so each stretch is walked until it is done, not for
        # a set time. A real phone walks at the manifest's pace.
        t0 = time.time()
        if info["doors"]:
            while state()["door"] < 0.02 and time.time() - t0 < 90:      # keep pushing the stick until the door gives
                push_stick(0, -45, 0.5)
            time.sleep(2.5)                           # let it swing
            s = shot("04-at-the-door", "stick pushed forward: the door is pushed open")
            if s["door"] < 0.9: bad.append("walking into the door did not open it")
        else:                                         # an open gateway: just walk up to it with the stick
            while state()["z"] > z0 - 1.0 and time.time() - t0 < 90:
                push_stick(0, -45, 0.5)
            s = shot("04-at-the-gate", "stick pushed forward: walking up to the open gateway")
        if not s["z"] < z0 - 0.5: bad.append("the stick did not move the walker")
        t0 = time.time()
        while not state()["inside"] and time.time() - t0 < 90:       # keep walking until the doorway is behind you
            walk("w", 0.5)
        s = shot("05-inside", "walked on through the doorway")
        if not s["inside"]: bad.append("could not walk in through the doorway")
        if info["through"]:
            # a passage open at both ends: a side wall must stop a straight line across it, and walking on must
            # bring you out at the back
            r = info["rect"]; zc = (r["z"][0] + r["z"][1]) / 2; xc = (r["x"][0] + r["x"][1]) / 2; y = r["y"] + 1.0
            for side in (r["x"][0] - 1.0, r["x"][1] + 1.0):
                if pg.evaluate("([a, b]) => viewerProbe(a, b).t", [[xc, y, zc], [side, y, zc]]) > 1: bad.append("a side wall of the passage did not stop a straight line")
            drag(pg, 330, 420, -40, -60); shot("06-look-up", "dragged to look up at the vault")
            t0 = time.time()
            while state()["inside"] and time.time() - t0 < 120:
                walk("w", 0.5)
            walk("w", 1.5)                            # and on, clear of the rear arch (not just over the floor's edge)
            s2 = shot("07-out-the-back", "walked on through the passage and out the back")
            if s2["inside"] or not s2["z"] < r["z"][0] - 0.5: bad.append("could not walk out through the back of the passage")
        else:
            drag(pg, 330, 420, -300, 30); shot("06-look-round", "dragged to look down the room")
            last = None
            for _ in range(60):                       # walk on until you stop moving
                walk("w", 1.0); now = state()
                if last and abs(now["x"] - last["x"]) + abs(now["z"] - last["z"]) < 0.01: break
                last = now
            s2 = shot("07-wall-stops", "walked on down the room: the far end stops you")
            if not s2["inside"]: bad.append("walked out through a wall")
        if s2["inside"]:
            pg.click("#inside"); s = shot("08-go-outside", "Go outside")
            if s["inside"]: bad.append("Go outside did not go outside")
        pg.click("#inside"); s = shot("09-go-inside", "Go inside (the jump)")
        if not s["inside"]: bad.append("Go inside did not go inside")
        drag(pg, 200, 420, 170, -40); shot("10-inside-look", "looked the other way and up")
        pg.click("#walk"); s = shot("11-outside-again", "Outside view again")
        if s["mode"] != "out": bad.append("Outside view did not come back")
        b.close()
    print("page errors:", errs or "none")
    print("WALK CHECK PASSED" if not bad and not errs else "WALK CHECK FAILED: " + "; ".join(bad + errs[:3]))
    sys.exit(1 if bad or errs else 0)


if __name__ == "__main__":
    main()
