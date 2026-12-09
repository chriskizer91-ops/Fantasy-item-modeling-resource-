"""A short run of frames through one swing and its settling, close on the hanging part, to watch how it moves.

Run:  python3 -I tools/effects/dangle_frames.py viewer.html out_folder id [frames]
(id: the weapon's id; the viewer must have been built with that weapon, as for dangle_strip.py). The weapon points
up and its charm has settled; then it is swung once (the page's Swing button: 1.2 seconds) and left to settle. The
frames are spread over 2 seconds (12 by default, so one every 1/6 second) and saved as out_folder/<id>-frame-01.jpg
... (540 x 960, phone-shaped, a close window that stays on the charm as it moves, with the time written in the corner)
and out_folder/<id>-swing.gif (the same frames at 360 x 640, playing at their real speed, over and over). Page errors
are reported. One headless Chrome, one frame at a time (each frame is the
page run from the start to that moment, so every frame is exactly what the page shows at that time).
"""
import os, sys, tempfile
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

html, out, wid = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
n = int(sys.argv[4]) if len(sys.argv) > 4 else 12
SPAN = 2.0
times = [round(SPAN * k / n, 3) for k in range(n)]
os.makedirs(out, exist_ok=True)
tmp = tempfile.mkdtemp()
W, H, S = 412, 915, 3      # the phone's screen, drawn at 3 pixels a point for sharp close-ups
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                          args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=S)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    # which weapon in the page is this one
    pg.goto(f"file://{html}?still&i=0&fx=none&t=0&settle=0")
    pg.wait_for_function("document.body.dataset.ready === '1'", timeout=180000)
    files = [k.split("/")[-1] for k in pg.evaluate("() => ITEMS.map(m => m.key)")]
    idx = next((i for i, f in enumerate(files) if os.path.splitext(f)[0] == wid or f == wid), None)
    if idx is None:
        sys.exit(f"{wid} is not in {html}")
    shots, boxes = [], []
    for k, t in enumerate(times):
        pg.goto(f"file://{html}?still&i={idx}&fx=none&t=0&yaw=0&pose=up&swing={t}")
        pg.wait_for_function("document.body.dataset.ready === '1'", timeout=180000)
        box = pg.evaluate("() => document.body.dataset.charm || ''")
        f = os.path.join(tmp, f"{k:02d}.png"); pg.screenshot(path=f); shots.append(f)
        if not box: sys.exit(f"{wid} has no hanging part")
        boxes.append([float(a) for a in box.split(",")])
    b.close()
# a phone-shaped (9:16) window the same size in every frame, big enough for the charm at its widest, kept on the
# charm as it moves (so the weapon swings past behind it)
bh = max(bx[3] - bx[1] for bx in boxes); bw = max(bx[2] - bx[0] for bx in boxes)
h = min(max(bh * 1.5, bw * 1.5 * 16 / 9, 160), H); w = h * 9 / 16
def crop_for(bx):
    cx = min(max((bx[0] + bx[2]) / 2, w / 2), W - w / 2); cy = min(max((bx[1] + bx[3]) / 2, h / 2), H - h / 2)
    return [round(S * (cx - w / 2)), round(S * (cy - h / 2)), round(S * (cx + w / 2)), round(S * (cy + h / 2))]
frames = []
for k, (f, t) in enumerate(zip(shots, times)):
    im = Image.open(f).convert("RGB").crop(crop_for(boxes[k])).resize((540, 960), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    label = f"{t:.2f} s" + ("  swing" if t < 1.2 else "  settling")
    d.rectangle([0, 0, 150, 26], fill=(18, 13, 24)); d.text((10, 7), label, fill=(231, 185, 106))
    fj = os.path.join(out, f"{wid}-frame-{k + 1:02d}.jpg"); im.save(fj, quality=85); frames.append(im)
    print(fj)
small = [im.resize((360, 640), Image.LANCZOS).quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for im in frames]
fg = os.path.join(out, f"{wid}-swing.gif")
small[0].save(fg, save_all=True, append_images=small[1:], duration=int(1000 * SPAN / n), loop=0, optimize=True)
print(fg, f"{os.path.getsize(fg) / 1e6:.1f} MB")
print("page errors:", errs or "none")
