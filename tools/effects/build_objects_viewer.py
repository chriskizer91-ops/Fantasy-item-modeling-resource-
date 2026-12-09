"""Pack OBJECT models (lanterns, candles, books, charms, props) into ONE html file that works offline on a phone.
It is the partner of build_effects_viewer.py (the weapons page): same look, same three looks (Plain, Shadow, Fate,
from effects/weapon-effects.js), same hanging parts (effects/dangle.js). What is different for an object:

  Light   an object that glows (a lantern) is lit: its glow map flickers like a flame and a soft halo of its own
          colour sits round the light. The Light button turns it off and on.
  Sway    an object that hangs (its origin is its hang point) can be pushed: it swings from that point and settles,
          and its hanging part (the node "charm", a tassel) trails behind.

Run:  python3 -I tools/effects/build_objects_viewer.py out.html collection/folder:id [collection/folder:id ...]
e.g.  python3 -I tools/effects/build_objects_viewer.py objects-viewer.html altar-pieces-and-places/props:u1-p3-signal-lantern
("collection/folder" is collections/<collection>/models/<folder>/, which holds manifest.json; "collection" alone is
collections/<collection>/models/.)

From each model's manifest entry it uses: base_point and top_point (the effects run between them), hang_point,
glow_center, glow_radius_m, glow_color, charm_pivot, charm_rest_direction, charm_dangle.
Stills for checking: ?still&i=0&fx=none|shadow|fate&t=2.5&light=1|0&sway=0.4&yaw=0  (sway = seconds into one push).
"""
import base64, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_effects_viewer as W

REPO, LIB, du = W.REPO, W.LIB, W.du
TITLE = "Fantasy objects"
LIVE_TITLE = "Fantasy 3D Resources: Ritual Items"
SEARCH = ("A phone-friendly 3D viewer of fantasy object game models: lanterns first, then candles, charms, books and "
          "other props. Drag to turn an object, pinch to zoom, step through the objects with the arrows, turn a "
          "lantern's light on and off, push a hanging lantern to see it sway, and switch between three looks: Plain, "
          "Shadow (dark purple smoke) and Fate (purple energy charging up). A button under the title lists the models "
          "being worked on now. Dark plum background with gold buttons. The partner of Fantasy Weapons: 3D models.")

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#120d18"><title>Fantasy objects</title>
<style>
:root{--bg:#120d18;--card:#241c2e;--ink:#f3e8d6;--soft:#b9a9c4;--gold:#e7b96a;--line:#3e3150}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;height:100%;background:var(--bg);color:var(--ink);font:16px/1.4 Georgia,serif;overflow:hidden}
#c{position:fixed;inset:0;width:100%;height:100%;display:block;touch-action:none}
header{position:fixed;left:0;right:0;top:0;padding:calc(14px + env(safe-area-inset-top,0px)) 16px 0;text-align:center;pointer-events:none}
#name{font-size:26px;margin:0} #nums{margin:4px 0 0;color:var(--soft);font:14px system-ui,sans-serif}
nav{position:fixed;left:0;right:0;bottom:0;padding:10px 10px calc(12px + env(safe-area-inset-bottom,0px));display:flex;flex-direction:column;gap:10px;align-items:center}
.chips{display:flex;gap:8px}
.chips button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);font:15px system-ui,sans-serif}
.chips button[aria-pressed=true]{background:var(--gold);border-color:var(--gold);color:#241a10}
.row{display:flex;gap:10px;align-items:center;width:min(520px,100%)}
.row button{flex:1;min-height:52px;border-radius:16px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 22px system-ui,sans-serif}
#count{min-width:64px;text-align:center;color:var(--soft);font:14px system-ui,sans-serif}
.acts{display:flex;gap:8px;min-height:44px}
.acts button{min-height:44px;min-width:92px;padding:0 16px;border-radius:999px;border:1px solid var(--gold);background:rgba(18,13,24,.6);color:var(--gold);font:15px system-ui,sans-serif}
.acts button:active,.acts button[aria-pressed=true]{background:var(--gold);color:#241a10}
.acts button[hidden]{display:none}
</style>
<script type="importmap">IMPORTMAP</script></head>
<body>
<canvas id="c" aria-label="Object model. Drag to turn it, pinch to zoom."></canvas>
<header><h1 id="name">&nbsp;</h1><p id="nums"></p></header>
<nav>
  <div class="acts"><button id="light" aria-label="Turn the light on or off">Light</button><button id="sway" aria-label="Push the hanging object so it sways">Sway</button></div>
  <div class="chips" id="fx"><button data-fx="none">Plain</button><button data-fx="shadow">Shadow</button><button data-fx="fate">Fate</button></div>
  <div class="row"><button id="prev" aria-label="Previous object">‹</button><span id="count"></span><button id="next" aria-label="Next object">›</button></div>
</nav>
<script>const ITEMS=ITEMS_JSON;const MODELS=MODELS_JSON;</script>
<script type="module">
import * as THREE from 'three';
import { GLTFLoader } from 'gltf';
import { OrbitControls } from 'orbit';
import { WeaponEffects } from 'fx';
import { Dangle } from 'dangle';
const q = new URLSearchParams(location.search), still = q.has('still');
const cv = document.getElementById('c');
const r = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: still });
r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(); scene.background = new THREE.Color('#120d18');
scene.add(new THREE.HemisphereLight('#fff3e0', '#2a1f36', 1.5));
const key = new THREE.DirectionalLight('#ffe2b0', 2.2); key.position.set(1.5, 2, 2.5); scene.add(key);
const rim = new THREE.DirectionalLight('#b59fff', 1.2); rim.position.set(-2, 1, -2); scene.add(rim);
const cam = new THREE.PerspectiveCamera(32, 1, 0.01, 50); cam.position.set(0, 0.35, 3);
const ctl = new OrbitControls(cam, cv); ctl.enableDamping = true; ctl.enablePan = false;
ctl.autoRotate = !still; ctl.autoRotateSpeed = 1.2;
let idx = +(q.get('i') || 0), fxName = q.get('fx') || 'none', cur = null, fx = null;
let lit = q.get('light') !== '0', clockT = 0;
const loader = new GLTFLoader(), cache = new Map();
// a hanging object swings from its hang point: one push, then it settles (a damped pendulum)
const held = new THREE.Group(); scene.add(held);
const SWAY = 6.0; let swayT = -1;
function swayAt(t) { return 0.42 * Math.exp(-t / 1.7) * Math.sin(t * 4.4); }
function holdNow() {
  const a = swayT >= 0 && cur && cur.hang ? swayAt(swayT) : 0;
  if (cur && cur.hang) {   // turn about the hang point, not about the middle
    const p = cur.hang, c = Math.cos(a), s = Math.sin(a);
    held.rotation.set(0, 0, a); held.position.set(p.x - (p.x * c - p.y * s), p.y - (p.x * s + p.y * c), 0);
  } else { held.rotation.set(0, 0, 0); held.position.set(0, 0, 0); }
  held.updateMatrixWorld(true);
}
// the soft halo round a light: a round sprite that fades to nothing at its edge
function haloTexture() {
  const n = 128, cvs = document.createElement('canvas'); cvs.width = cvs.height = n;
  const g = cvs.getContext('2d'), gr = g.createRadialGradient(n / 2, n / 2, 0, n / 2, n / 2, n / 2);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.25, 'rgba(255,255,255,.45)');
  gr.addColorStop(0.6, 'rgba(255,255,255,.1)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, n, n); return new THREE.CanvasTexture(cvs);
}
const HALO = haloTexture();
function flicker(t) {   // a flame's unsteady brightness, about 0.8 to 1.15
  return 0.97 + 0.09 * Math.sin(t * 6.1) + 0.05 * Math.sin(t * 14.3 + 1.3) + 0.04 * Math.sin(t * 27.7 + 0.4);
}
function lightNow() {
  if (!cur || !cur.mats.length) return;
  const f = lit ? flicker(clockT) : 0;
  for (const m of cur.mats) m.emissiveIntensity = f * 1.15;
  if (cur.halo) { cur.halo.visible = lit; cur.halo.material.opacity = 0.30 * f; }
}
function fitD() {
  const e = cur, half = Math.tan(THREE.MathUtils.degToRad(cam.fov / 2));
  if (!e) return 0.85 / half;
  const sw = e.hang ? 0.42 * (e.hy + Math.abs(e.hang.y)) * 0.6 : 0;   // room to sway
  return Math.max((e.rw + sw + 0.1) / (half * cam.aspect), e.hy / 0.62 / half);
}
function setD(d) {
  const half = Math.tan(THREE.MathUtils.degToRad(cam.fov / 2));
  ctl.target.set(0, -0.11 * d * half, 0);   // look a little low, so the object sits between the title and the buttons
  cam.position.sub(ctl.target).setLength(d).add(ctl.target); cam.lookAt(ctl.target);
  ctl.maxDistance = Math.max(ctl.maxDistance, d * 2);
}
function size() {
  const w = innerWidth, h = innerHeight; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
  ctl.maxDistance = 0; setD(fitD());
  if (fx) fx.setViewport(h * r.getPixelRatio(), cam.fov);
}
addEventListener('resize', size);
function chips() {
  for (const b of document.querySelectorAll('#fx button')) b.setAttribute('aria-pressed', b.dataset.fx === fxName);
  const lb = document.getElementById('light'), sb = document.getElementById('sway');
  lb.hidden = !(cur && cur.mats.length); lb.setAttribute('aria-pressed', lit); lb.textContent = lit ? 'Light on' : 'Light off';
  sb.hidden = !(cur && cur.hang);
}
async function show() {
  idx = (idx + ITEMS.length) % ITEMS.length; const m = ITEMS[idx];
  document.getElementById('name').textContent = m.name;
  document.getElementById('nums').textContent = `${Math.round(m.size_cm)} cm · ${m.triangles.toLocaleString()} triangles`;
  document.getElementById('count').textContent = `${idx + 1} of ${ITEMS.length}`;
  let e = cache.get(m.key);
  if (!e) {
    const b = atob(MODELS[m.key]), u = new Uint8Array(b.length); for (let k = 0; k < b.length; k++) u[k] = b.charCodeAt(k);
    const g = (await loader.parseAsync(u.buffer, '')).scene;
    const box = new THREE.Box3().setFromObject(g), c = box.getCenter(new THREE.Vector3()), sz = box.getSize(new THREE.Vector3());
    const k = 1.25 / Math.max(sz.x, sz.y, sz.z);
    const holder = new THREE.Group(); g.position.sub(c); holder.add(g); holder.scale.setScalar(k);
    holder.updateMatrixWorld(true);   // the effects ride inside the object, in its own metres
    const mats = [];                  // the materials that glow (those with a glow map)
    g.traverse(o => { if (o.isMesh && o.material && o.material.emissiveMap && !mats.includes(o.material)) mats.push(o.material); });
    let halo = null;
    if (mats.length && m.glow_center) {
      halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: HALO, color: m.glow_color || '#ffd9a0', transparent: true,
        opacity: 0.3, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: false }));
      halo.position.set(...m.glow_center); halo.scale.setScalar((m.glow_radius || 0.08) * 5.5); halo.renderOrder = 5;
      let host = g;   // the halo rides with the part that glows
      g.traverse(o => { if (o.name === 'glow' && host === g) host = o; });
      host.updateMatrixWorld(true); host.worldToLocal(g.localToWorld(halo.position)); host.add(halo);
    }
    let dangle = null;
    if (m.charm_pivot) {   // the hanging part swings and hangs under gravity (effects/dangle.js)
      dangle = new Dangle(THREE, g, { pivot: m.charm_pivot, restDirection: m.charm_rest, ...(m.dangle || {}) });
      if (!dangle.ok) dangle = null;
    }
    const fxo = new WeaponEffects(THREE, g, { base: m.base, tip: m.top, halfWidth: m.half_width });
    holder.updateMatrixWorld(true);
    const hb = new THREE.Box3().setFromObject(holder, true);
    const hx = Math.max(-hb.min.x, hb.max.x), hz = Math.max(-hb.min.z, hb.max.z), hy = Math.max(-hb.min.y, hb.max.y);
    const hang = m.hangs ? new THREE.Vector3(...m.hang_point).sub(c).multiplyScalar(k) : null;
    e = { holder, fx: fxo, dangle, mats, halo, hang, rw: Math.hypot(hx, hz), hy }; cache.set(m.key, e);
  }
  if (cur) held.remove(cur.holder);
  cur = e; held.add(cur.holder); fx = cur.fx; swayT = -1; size(); fx.set(fxName); chips(); lightNow();
  cur.holder.rotation.set(0, (still ? +(q.get('yaw') || 0) : 0), 0);   // open on his painted side
  holdNow(); if (cur.dangle) cur.dangle.reset();
  if (still) {   // run the effect for t seconds at 60 frames a second, then draw one frame
    const T = +(q.get('t') || 2); for (let s = 0; s < T * 60; s++) fx.update(1 / 60);
    for (let s = 0; s < 150; s++) if (cur.dangle) cur.dangle.update(1 / 60);
    if (q.has('sway') && cur.hang) {
      const W = +q.get('sway') || 0;
      for (let s = 1; s <= Math.round(W * 60); s++) { swayT = s / 60; holdNow(); if (cur.dangle) cur.dangle.update(1 / 60); }
    }
    clockT = 0.4; lightNow(); r.render(scene, cam);
    document.body.dataset.ready = '1';
  }
}
document.getElementById('fx').addEventListener('click', ev => { const b = ev.target.closest('button'); if (!b) return; fxName = b.dataset.fx; fx.set(fxName); chips(); });
document.getElementById('light').onclick = () => { lit = !lit; chips(); lightNow(); };
document.getElementById('sway').onclick = () => { swayT = 0; };
document.getElementById('prev').onclick = () => { idx--; show(); };
document.getElementById('next').onclick = () => { idx++; show(); };
size(); await show();
if (!still) { const clock = new THREE.Clock(); r.setAnimationLoop(() => { const dt = Math.min(clock.getDelta(), 0.1);
  clockT += dt;
  if (swayT >= 0) { swayT += dt; if (swayT >= SWAY) swayT = -1; }
  holdNow(); ctl.update(); fx.update(dt); if (cur.dangle) cur.dangle.update(dt); lightNow();
  r.render(scene, cam); }); }
</script></body></html>"""


def items_for(picks):
    """One entry per object ("collection/folder:id"): its name, size, triangles and the points the page uses."""
    items = []
    for pick in picks:
        col, mid = pick.split(":", 1)
        col, _, sub = col.partition("/")
        mdir = os.path.join(REPO, "collections", col, "models", sub) if sub else os.path.join(REPO, "collections", col, "models")
        m = next(x for x in json.load(open(os.path.join(mdir, "manifest.json"))) if x["id"] == mid)
        lo, hi = m["bounds_m"]
        b = {"base": m.get("base_point") or [0, lo[1], 0], "top": m.get("top_point") or [0, hi[1], 0],
             "half_width": round(max(hi[0] - lo[0], hi[2] - lo[2]) / 2, 4)}
        hp = m.get("hang_point")
        if hp:
            b["hang_point"] = hp
            b["hangs"] = max(abs(x) for x in hp) < 0.01      # its origin is where it hangs from
        for k_in, k_out in (("glow_center", "glow_center"), ("glow_radius_m", "glow_radius"), ("glow_color", "glow_color"),
                            ("charm_pivot", "charm_pivot"), ("charm_rest_direction", "charm_rest")):
            if m.get(k_in) is not None:
                b[k_out] = m[k_in]
        if m.get("charm_dangle"):
            b["dangle"] = m["charm_dangle"]
        key = f"{col}/{sub + '/' if sub else ''}{m['file']}"
        items.append({"key": key, "file": os.path.basename(m["file"]), "path": os.path.join(mdir, m["file"]),
                      "name": m["name"], "triangles": m["triangles"], "size_cm": round(max(m["size_m"]) * 100), **b})
    return items


def main():
    out, picks = sys.argv[1], sys.argv[2:]
    three = open(LIB + "three.module.min.js").read()
    bgu = open(LIB + "jsm/utils/BufferGeometryUtils.js").read()
    gl = open(LIB + "jsm/loaders/GLTFLoader.js").read().replace("'../utils/BufferGeometryUtils.js'", "'bgu'")
    oc = open(LIB + "jsm/controls/OrbitControls.js").read()
    fx = open(os.path.join(REPO, "effects", "weapon-effects.js")).read()
    dg = open(os.path.join(REPO, "effects", "dangle.js")).read()
    imap = {"imports": {"three": du(three), "bgu": du(bgu), "gltf": du(gl), "orbit": du(oc), "fx": du(fx),
                        "dangle": du(dg)}}
    items, models = items_for(picks), {}
    for it in items:
        models[it["key"]] = base64.b64encode(open(it.pop("path"), "rb").read()).decode(); it.pop("file")
    h = (PAGE.replace("IMPORTMAP", json.dumps(imap)).replace("ITEMS_JSON", json.dumps(items))
         .replace("MODELS_JSON", json.dumps(models)))
    open(out, "w").write(h)
    print(out, round(os.path.getsize(out) / 1e6, 1), "MB,", len(items), "objects")


if __name__ == "__main__":
    main()
