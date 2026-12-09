"""Pack weapon models, three.js, effects/weapon-effects.js and effects/dangle.js into ONE html file that works offline
on a phone.

Run:  python3 -I tools/effects/build_effects_viewer.py out.html collection:id [collection:id ...]
e.g.  python3 -I tools/effects/build_effects_viewer.py effects-viewer.html fantasy-weapons:r1-the-highland-claymore

Each model's blade (blade_base, tip, blade_half_width) comes from its collection's models/manifest.json; older items
without those numbers use the BLADES table below.
Open the file with ?still&i=0&fx=fate&t=2.5 to get one still frame after 2.5 seconds (used for screenshots).
For the hanging parts add &pose=up|level|down (how the weapon is held; the charm settles for 2.5 seconds, or &settle=s)
and &swing=0.5 (then that many seconds into one swing). The physics is stepped at 60 frames a second, so stills repeat.
The page has Turn (point up, level, point down) and Swing buttons, so the hanging parts can be seen to hang and swing.
Hanging parts (the node "charm") dangle by effects/dangle.js using the manifest's charm_pivot and charm_rest_direction;
DANGLE below holds per-model settings (a manifest's charm_dangle, when there is one, wins over it).
"""
import base64, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
LIB = "/home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-/lib/three/"
BLADES = {  # older models made before blade numbers were recorded (metres, the model's own coordinates)
    "01-bog-oak-knife": {"blade_base": [0.0, 0.075, 0.0], "tip": [0.0279, 0.2264, 0.0], "blade_half_width": 0.02},
}
DANGLE = {  # per-model settings for the hanging part, for where the automatic rule is not right (see effects/README.md)
    "18-the-heron-queens-spear": {"stiffness": 6, "clamp": 3},   # stiff feathers bound round the shaft
    "04-owl-hush-knife": {"flat": 0.35},              # its flat parts are feathers, stiffer than the cords
}

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#120d18"><title>Weapon effects</title>
<style>
:root{--bg:#120d18;--card:#241c2e;--ink:#f3e8d6;--soft:#b9a9c4;--gold:#e7b96a;--line:#3e3150;--pill:rgba(18,13,24,.6);--ongold:#241a10}
:root[data-bg=black]{--bg:#000;--card:#17131c;--line:#3a3340;--pill:rgba(0,0,0,.6)}
:root[data-bg=white]{--bg:#fff;--card:#f1ecf5;--ink:#241a2e;--soft:#5d5068;--gold:#855510;--line:#cdc2d6;--pill:rgba(255,255,255,.75);--ongold:#fff}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;height:100%;background:var(--bg);color:var(--ink);font:16px/1.4 Georgia,serif;overflow:hidden}
#c{position:fixed;inset:0;width:100%;height:100%;display:block;touch-action:none}
header{position:fixed;left:0;right:0;top:0;padding:calc(14px + env(safe-area-inset-top,0px)) 16px 0;text-align:center;pointer-events:none}
#name{font-size:26px;margin:0} #nums{margin:4px 0 0;color:var(--soft);font:14px system-ui,sans-serif}
nav{position:fixed;left:0;right:0;bottom:0;padding:10px 10px calc(12px + env(safe-area-inset-bottom,0px));display:flex;flex-direction:column;gap:10px;align-items:center}
.chips{display:flex;gap:8px}
.chips button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);font:15px system-ui,sans-serif}
.chips button[aria-pressed=true]{background:var(--gold);border-color:var(--gold);color:var(--ongold)}
.row{display:flex;gap:10px;align-items:center;width:min(520px,100%)}
.row button{flex:1;min-height:52px;border-radius:16px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 22px system-ui,sans-serif}
#count{min-width:64px;text-align:center;color:var(--soft);font:14px system-ui,sans-serif}
.acts{display:flex;gap:6px}
.acts button{min-height:44px;padding:0 12px;border-radius:999px;border:1px solid var(--gold);background:var(--pill);color:var(--gold);font:14px system-ui,sans-serif;white-space:nowrap}
.acts button:active{background:var(--gold);color:var(--ongold)}
</style>
<script type="importmap">IMPORTMAP</script></head>
<body>
<canvas id="c" aria-label="Weapon model. Drag to turn it, pinch to zoom."></canvas>
<header><h1 id="name">&nbsp;</h1><p id="nums"></p></header>
<nav>
  <div class="acts"><button id="turn" aria-label="Turn the weapon: point up, level, point down">Turn ↻</button><button id="swing" aria-label="Swing the weapon once">Swing</button><button id="bg" aria-label="Change the background: dark, black, white">Background</button><button id="light" aria-label="Make the light on the weapon brighter: 1, 2, 3">Light 1</button></div>
  <div class="chips" id="fx"><button data-fx="none">Plain</button><button data-fx="shadow">Shadow</button><button data-fx="fate">Fate</button></div>
  <div class="row"><button id="prev" aria-label="Previous weapon">‹</button><span id="count"></span><button id="next" aria-label="Next weapon">›</button></div>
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
const hemi = new THREE.HemisphereLight('#fff3e0', '#2a1f36', 1.5); scene.add(hemi);
const key = new THREE.DirectionalLight('#ffe2b0', 2.2); key.position.set(1.5, 2, 2.5); scene.add(key);
const rim = new THREE.DirectionalLight('#b59fff', 1.2); rim.position.set(-2, 1, -2); scene.add(rim);
// his two view choices: the background (dark plum, solid black, white) and how bright the light on the weapon is.
// The page remembers them; a still picture takes them from the address (?bg=white&light=3) and remembers nothing.
const loader = new GLTFLoader(), cache = new Map();
const BGS = { dark: '#120d18', black: '#000000', white: '#ffffff' }, LIGHTS = [1, 1.7, 2.8];
function saved(k) { try { return still ? null : localStorage.getItem(k); } catch (e) { return null; } }
let bgName = q.get('bg') || saved('fw-bg'); if (!BGS[bgName]) bgName = 'dark';
let lightI = q.has('light') ? +q.get('light') - 1 : +(saved('fw-light') || 0); if (!LIGHTS[lightI]) lightI = 0;
function look() {
  document.documentElement.dataset.bg = bgName; scene.background.set(BGS[bgName]);
  document.querySelector('meta[name=theme-color]').content = BGS[bgName];
  const k = LIGHTS[lightI]; hemi.intensity = 1.5 * k; key.intensity = 2.2 * k; rim.intensity = 1.2 * k;
  document.getElementById('light').textContent = 'Light ' + (lightI + 1);
  for (const e of cache.values()) e.fx.setBackdrop(bgName === 'white');
  if (!still) try { localStorage.setItem('fw-bg', bgName); localStorage.setItem('fw-light', lightI); } catch (e) {}
}
look();
const cam = new THREE.PerspectiveCamera(32, 1, 0.01, 50); cam.position.set(0, 0.2, 3);
const ctl = new OrbitControls(cam, cv); ctl.enableDamping = true; ctl.enablePan = false;
ctl.autoRotate = !still; ctl.autoRotateSpeed = 1.2;
let idx = +(q.get('i') || 0), fxName = q.get('fx') || 'shadow', cur = null, fx = null;
// how the weapon is held: it turns about the screen's depth axis (up, level, down) and can play one swing
const held = new THREE.Group(); scene.add(held);
const POSES = ['up', 'level', 'down'];
let poseI = Math.max(0, POSES.indexOf(q.get('pose'))), ang = -poseI * Math.PI / 2, turnFrom = ang, turnTo = ang, turnK = 1, turnDur = 0.5;
const SWING = 1.2; let swingT = -1, amp = 1;   // amp: a knife is swung wider than a 2 m spear
function ease(u) { return u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u); }
function swingAt(t) {   // one swing: a short wind-up, a fast cut, then back; [turn, sideways move]
  const a = t < 0.3 ? 0.45 * ease(t / 0.3) : t < 0.55 ? 0.45 - 1.35 * ease((t - 0.3) / 0.25) : -0.9 * (1 - ease((t - 0.55) / 0.65));
  return [a * amp, -0.15 * a];
}
function holdNow() {
  const [sa, sx] = swingT >= 0 ? swingAt(swingT) : [0, 0];
  held.rotation.set(0, 0, ang + sa); held.position.set(sx, 0, 0); held.updateMatrixWorld(true);
}
// the camera distance that keeps the weapon in frame when turned by any angle in [a0, a1] (and the charm hanging)
function fitD(a0, a1, swing) {
  const e = cur, half = Math.tan(THREE.MathUtils.degToRad(cam.fov / 2));
  if (!e) return 0.85 / half;
  let d = 0;
  for (let k = 0; k <= 12; k++) {
    const a = a0 + (a1 - a0) * k / 12, c = Math.cos(a), s = Math.sin(a), sx = swing ? 0.15 * 0.9 : 0;
    let w = Math.abs(c) * e.rw + Math.abs(s) * e.hy + sx, hh = Math.abs(s) * e.rw + Math.abs(c) * e.hy;
    if (e.lc) {   // the charm hangs straight down from its pivot, and flies out sideways in a swing
      const px = e.piv.x * c - e.piv.y * s, py = e.piv.x * s + e.piv.y * c;
      hh = Math.max(hh, Math.abs(py - e.lc)); w = Math.max(w, Math.abs(px) + sx + (swing ? e.lc : 0.25 * e.lc));
    }
    d = Math.max(d, (w + 0.1) / (half * cam.aspect), hh / 0.66 / half);
  }
  return d;
}
function poseFit() {
  if (swingT >= 0) return fitD(ang - 0.9 * amp, ang + 0.45 * amp, true);
  return turnK < 1 ? fitD(turnFrom, turnTo, false) : fitD(ang, ang, false);
}
let zoomFrom = 0, zoomTo = 0, zoomK = 1;
function setD(d) {
  const half = Math.tan(THREE.MathUtils.degToRad(cam.fov / 2));
  ctl.target.set(0, -0.11 * d * half, 0);   // look a little low, so the weapon sits between the title and the buttons
  cam.position.sub(ctl.target).setLength(d).add(ctl.target); cam.lookAt(ctl.target);   // (stills too, like the live page)
  ctl.maxDistance = Math.max(ctl.maxDistance, d * 2);
}
function zoom() {   // glide to the distance the new pose needs (only when it changes, so pinching still works)
  const d = poseFit();
  if (still) { setD(d); return; }
  zoomFrom = cam.position.distanceTo(ctl.target); zoomTo = d; zoomK = 0;
}
function size() {
  const w = innerWidth, h = innerHeight; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
  ctl.maxDistance = 0; setD(poseFit()); zoomK = 1;
  if (fx) fx.setViewport(h * r.getPixelRatio(), cam.fov);
}
addEventListener('resize', size);
function chips() { for (const b of document.querySelectorAll('#fx button')) b.setAttribute('aria-pressed', b.dataset.fx === fxName); }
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
    holder.updateMatrixWorld(true);   // the effects ride inside the weapon, in its own metres
    let dangle = null, piv = null, lc = 0;
    if (m.charm_pivot) {   // the hanging part swings and hangs under gravity (effects/dangle.js)
      dangle = new Dangle(THREE, g, { pivot: m.charm_pivot, restDirection: m.charm_rest, ...(m.dangle || {}) });
      if (dangle.ok) { piv = new THREE.Vector3(...m.charm_pivot).applyMatrix4(g.matrixWorld); lc = dangle.len * k; } else dangle = null;
    }
    const fxo = new WeaponEffects(THREE, g, { base: m.blade_base, tip: m.tip, halfWidth: m.blade_half_width, length: m.length });
    fxo.setBackdrop(bgName === 'white');
    // the weapon's half width as it turns and its half height; the charm's pivot and length for the other poses
    holder.updateMatrixWorld(true);
    const hb = new THREE.Box3().setFromObject(holder, true);   // measured with the charm hanging
    const hx = Math.max(-hb.min.x, hb.max.x), hz = Math.max(-hb.min.z, hb.max.z), hy = Math.max(-hb.min.y, hb.max.y);
    e = { holder, fx: fxo, dangle, rw: Math.hypot(hx, hz), hy, piv, lc }; cache.set(m.key, e);
  }
  if (cur) held.remove(cur.holder);
  cur = e; held.add(cur.holder); fx = cur.fx; amp = Math.min(1.4, Math.max(0.7, Math.sqrt(90 / m.size_cm))); size(); fx.set(fxName); chips();
  cur.holder.rotation.set(0, (m.yaw || 0) + (still ? +(q.get('yaw') || 0) : 0), 0);   // open on his painted side
  holdNow(); if (cur.dangle) cur.dangle.reset();
  if (still) {   // run the effect for t seconds at 60 frames a second, then draw one frame
    const T = +(q.get('t') || 2); for (let s = 0; s < T * 60; s++) fx.update(1 / 60);
    const S = q.has('settle') ? +q.get('settle') : 2.5;   // the charm settles in the pose, then maybe one swing
    for (let s = 0; s < S * 60; s++) if (cur.dangle) cur.dangle.update(1 / 60);
    if (q.has('swing')) {
      const W = +q.get('swing') || 0; swingT = 0; setD(poseFit());
      for (let s = 1; s <= Math.round(W * 60); s++) { swingT = s / 60; holdNow(); if (cur.dangle) cur.dangle.update(1 / 60); }
      holdNow();
    }
    r.render(scene, cam);
    const ch = cur.holder.getObjectByName('charm');   // where the hanging part is on screen (dangle_frames.py crops to it)
    if (ch) { const bb = new THREE.Box3().setFromObject(ch, true), v = new THREE.Vector3(), R = r.domElement.getBoundingClientRect(); let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (let c = 0; c < 8; c++) { v.set(c & 1 ? bb.max.x : bb.min.x, c & 2 ? bb.max.y : bb.min.y, c & 4 ? bb.max.z : bb.min.z).project(cam);
        const sx = R.left + (v.x + 1) / 2 * R.width, sy = R.top + (1 - v.y) / 2 * R.height; x0 = Math.min(x0, sx); x1 = Math.max(x1, sx); y0 = Math.min(y0, sy); y1 = Math.max(y1, sy); }
      document.body.dataset.charm = [x0, y0, x1, y1].map(a => a.toFixed(1)).join(','); }
    document.body.dataset.ready = '1';
  }
}
document.getElementById('fx').addEventListener('click', ev => { const b = ev.target.closest('button'); if (!b) return; fxName = b.dataset.fx; fx.set(fxName); chips(); });
document.getElementById('turn').onclick = () => {
  if (turnK < 1) return;
  poseI = (poseI + 1) % 3; turnFrom = ang; turnTo = poseI ? -poseI * Math.PI / 2 : -2 * Math.PI;
  turnDur = poseI ? 0.5 : 0.8; turnK = 0; zoom();
};
document.getElementById('swing').onclick = () => { if (swingT < 0) { swingT = 0; zoom(); } };
document.getElementById('bg').onclick = () => { const n = Object.keys(BGS); bgName = n[(n.indexOf(bgName) + 1) % n.length]; look(); };
document.getElementById('light').onclick = () => { lightI = (lightI + 1) % LIGHTS.length; look(); };
document.getElementById('prev').onclick = () => { idx--; show(); };
document.getElementById('next').onclick = () => { idx++; show(); };
size(); await show();
if (!still) { const clock = new THREE.Clock(); r.setAnimationLoop(() => { const dt = Math.min(clock.getDelta(), 0.1);
  if (turnK < 1) {   // turning to the next pose
    turnK = Math.min(1, turnK + dt / turnDur); ang = turnFrom + (turnTo - turnFrom) * ease(turnK);
    if (turnK >= 1) { if (poseI === 0) ang = 0; zoom(); }
  }
  if (swingT >= 0) { swingT += dt; if (swingT >= SWING) { swingT = -1; zoom(); } }
  if (zoomK < 1) { zoomK = Math.min(1, zoomK + dt / 0.5); setD(zoomFrom + (zoomTo - zoomFrom) * ease(zoomK)); }
  holdNow(); ctl.update(); fx.update(dt); if (cur.dangle) cur.dangle.update(dt);
  r.render(scene, cam); }); }
</script></body></html>"""


def du(s):
    return "data:text/javascript;base64," + base64.b64encode(s.encode()).decode()


def items_for(picks):
    """One entry per weapon ("collection:id"): its name, size, triangles and blade numbers, plus its file and path."""
    items = []
    for pick in picks:
        col, mid = pick.split(":", 1)
        mdir = os.path.join(REPO, "collections", col, "models")
        m = next(x for x in json.load(open(os.path.join(mdir, "manifest.json"))) if x["id"] == mid)
        b = {**BLADES.get(mid, {}), **{k: m[k] for k in ("blade_base", "tip", "blade_half_width") if k in m}}
        if "blade_half_width_base_m" in m:
            b["blade_half_width"] = m["blade_half_width_base_m"]
        if "blade_curve_length_m" in m:
            b["length"] = m["blade_curve_length_m"]
        if "charm_rest_direction" in m:
            b["charm_rest"] = m["charm_rest_direction"]
        if "charm_pivot" in m:
            b["charm_pivot"] = m["charm_pivot"]
        dg = {**DANGLE.get(mid, {}), **(m.get("charm_dangle") or {})}
        if dg:
            b["dangle"] = dg
        b["yaw"] = 3.14159 if (m.get("pic_view") or {}).get("back") else 0
        items.append({"key": f"{col}/{m['file']}", "file": m["file"], "path": os.path.join(mdir, m["file"]),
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
    print(out, round(os.path.getsize(out) / 1e6, 1), "MB,", len(items), "weapons")


if __name__ == "__main__":
    main()
