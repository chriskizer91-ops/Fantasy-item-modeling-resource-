"""Pack weapon models, three.js and effects/weapon-effects.js into ONE html file that works offline on a phone.

Run:  python3 -I tools/effects/build_effects_viewer.py out.html collection:id [collection:id ...]
e.g.  python3 -I tools/effects/build_effects_viewer.py effects-viewer.html fantasy-weapons:r1-the-highland-claymore

Each model's blade (blade_base, tip, blade_half_width) comes from its collection's models/manifest.json; older items
without those numbers use the BLADES table below.
Open the file with ?still&i=0&fx=fate&t=2.5 to get one still frame after 2.5 seconds (used for screenshots).
"""
import base64, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
LIB = "/home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-/lib/three/"
BLADES = {  # older models made before blade numbers were recorded (metres, the model's own coordinates)
    "01-bog-oak-knife": {"blade_base": [0.0, 0.075, 0.0], "tip": [0.0279, 0.2264, 0.0], "blade_half_width": 0.02},
}

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#120d18"><title>Weapon effects</title>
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
</style>
<script type="importmap">IMPORTMAP</script></head>
<body>
<canvas id="c" aria-label="Weapon model. Drag to turn it, pinch to zoom."></canvas>
<header><h1 id="name">&nbsp;</h1><p id="nums"></p></header>
<nav>
  <div class="chips" id="fx"><button data-fx="none">Plain</button><button data-fx="shadow">Shadow</button><button data-fx="fate">Fate</button></div>
  <div class="row"><button id="prev" aria-label="Previous weapon">‹</button><span id="count"></span><button id="next" aria-label="Next weapon">›</button></div>
</nav>
<script>const ITEMS=ITEMS_JSON;const MODELS=MODELS_JSON;</script>
<script type="module">
import * as THREE from 'three';
import { GLTFLoader } from 'gltf';
import { OrbitControls } from 'orbit';
import { WeaponEffects } from 'fx';
const q = new URLSearchParams(location.search), still = q.has('still');
const cv = document.getElementById('c');
const r = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: still });
r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(); scene.background = new THREE.Color('#120d18');
scene.add(new THREE.HemisphereLight('#fff3e0', '#2a1f36', 1.5));
const key = new THREE.DirectionalLight('#ffe2b0', 2.2); key.position.set(1.5, 2, 2.5); scene.add(key);
const rim = new THREE.DirectionalLight('#b59fff', 1.2); rim.position.set(-2, 1, -2); scene.add(rim);
const cam = new THREE.PerspectiveCamera(32, 1, 0.01, 50); cam.position.set(0, 0.2, 3);
const ctl = new OrbitControls(cam, cv); ctl.enableDamping = true; ctl.enablePan = false;
ctl.autoRotate = !still; ctl.autoRotateSpeed = 1.2;
let idx = +(q.get('i') || 0), fxName = q.get('fx') || 'shadow', cur = null, fx = null;
const loader = new GLTFLoader(), cache = new Map();
function size() {
  const w = innerWidth, h = innerHeight; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
  const half = Math.tan(THREE.MathUtils.degToRad(cam.fov / 2));
  const fw = cur ? cur.fitW : 0.7, fh = cur ? cur.fitH : 0.85;   // fit this weapon's own box, so a 2 m spear fills the height
  const d = Math.max(fw / (half * cam.aspect), fh / half);
  ctl.target.set(0, -0.05 * d * half, 0);   // look a little low, so the weapon sits between the title and the buttons
  cam.position.sub(ctl.target).setLength(d).add(ctl.target); ctl.maxDistance = d * 2;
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
    let charm = null; g.traverse(o => { if (o.name === 'charm') charm = o; });
    if (charm && m.charm_rest) {   // painted lying flat: let the chain and lantern hang straight down
      const pw = new THREE.Quaternion(); charm.parent.getWorldQuaternion(pw);
      const gw = new THREE.Quaternion(); g.getWorldQuaternion(gw);
      const turn = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(...m.charm_rest).normalize(), new THREE.Vector3(0, -1, 0));
      const world = gw.clone().multiply(turn).multiply(gw.clone().invert()).multiply(pw.clone().multiply(charm.quaternion));
      charm.quaternion.copy(pw.clone().invert().multiply(world)); charm.userData.rest = charm.quaternion.clone();
    }
    const fxo = new WeaponEffects(THREE, g, { base: m.blade_base, tip: m.tip, halfWidth: m.blade_half_width, length: m.length });
    // half the weapon's width as it turns, plus room for the effects; its height with room for the title and buttons
    holder.updateMatrixWorld(true);
    const hb = new THREE.Box3().setFromObject(holder);   // measured with the charm hanging
    const hx = Math.max(-hb.min.x, hb.max.x), hz = Math.max(-hb.min.z, hb.max.z), hy = Math.max(-hb.min.y, hb.max.y);
    e = { holder, fx: fxo, charm, fitW: Math.hypot(hx, hz) + 0.1, fitH: hy / 0.68 }; cache.set(m.key, e);
  }
  if (cur) scene.remove(cur.holder);
  cur = e; scene.add(cur.holder); fx = cur.fx; size(); fx.set(fxName); chips();
  cur.holder.rotation.set(0, (m.yaw || 0) + (still ? +(q.get('yaw') || 0) : 0), 0);   // open on his painted side
  if (still) {   // run the effect for t seconds at 60 frames a second, then draw one frame
    const T = +(q.get('t') || 2); for (let s = 0; s < T * 60; s++) fx.update(1 / 60);
    r.render(scene, cam); document.body.dataset.ready = '1';
  }
}
document.getElementById('fx').addEventListener('click', ev => { const b = ev.target.closest('button'); if (!b) return; fxName = b.dataset.fx; fx.set(fxName); chips(); });
document.getElementById('prev').onclick = () => { idx--; show(); };
document.getElementById('next').onclick = () => { idx++; show(); };
size(); await show();
if (!still) { const clock = new THREE.Clock(); r.setAnimationLoop(() => { const dt = clock.getDelta(); ctl.update(); fx.update(dt);
  if (cur.charm && cur.charm.userData.rest) {   // the lantern sways a little
    const sw = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), 0.12 * Math.sin(clock.elapsedTime * 1.8));
    cur.charm.quaternion.copy(cur.charm.userData.rest).multiply(sw);
  }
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
    imap = {"imports": {"three": du(three), "bgu": du(bgu), "gltf": du(gl), "orbit": du(oc), "fx": du(fx)}}
    items, models = items_for(picks), {}
    for it in items:
        models[it["key"]] = base64.b64encode(open(it.pop("path"), "rb").read()).decode(); it.pop("file")
    h = (PAGE.replace("IMPORTMAP", json.dumps(imap)).replace("ITEMS_JSON", json.dumps(items))
         .replace("MODELS_JSON", json.dumps(models)))
    open(out, "w").write(h)
    print(out, round(os.path.getsize(out) / 1e6, 1), "MB,", len(items), "weapons")


if __name__ == "__main__":
    main()
