"""Draw a building's game model from set views with headless Chrome + three.js (the viewer's engine).

Run:  python3 -I render.py out_prefix model.glb [view ...]
Views: front, rear, left, right, top, three (three-quarter from the front-right), inside (standing
just inside the front wall, looking at the back wall, the fireplace on the right), or name=az,el (an orthographic view turned az degrees from
the front toward +X and el degrees from above).
Options: --door=<deg> opens the door that far (it swings inward; a second leaf "door_2", if there is one,
turns the other way unless --door2=<deg> is given); --size=<px> the long side; --raking
lights the relief from the side; --unlit shows the bare colours.
Writes out_prefix_<view>.png.

Also importable: render(prefix, glb, specs, **opt) where each spec is a dict:
  dict(name=..., az=deg, el=deg, w=px, h=px, center=[x,y,z], half=metres (half the picture height))
  dict(name=..., persp=True, pos=[x,y,z], look=[x,y,z], fov=deg (vertical), w=px, h=px)
Lighting is the ruins viewer's: sky light, a key light from the viewer's side and a cool rim light.
"""
import base64, os, sys
from playwright.sync_api import sync_playwright

LIB = "/home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-/lib/three/"
PAGE = r"""<!DOCTYPE html><html><body style="margin:0;background:#1d1626">
<canvas id=c></canvas>
<script type="importmap">{"imports":{"three":"/lib/three.module.min.js"}}</script>
<script type="module">
import * as THREE from 'three';
import { GLTFLoader } from '/lib/jsm/loaders/GLTFLoader.js';
const r = new THREE.WebGLRenderer({canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true});
r.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(); scene.background = new THREE.Color('#1d1626');
// a little less warm than the item viewers' lights, so the stone keeps the lavender grey of his pictures
const hemi = new THREE.HemisphereLight('#f4efff', '#3a2a4a', 1.7); scene.add(hemi);
const key = new THREE.DirectionalLight('#fff0dc', 2.0); scene.add(key);
const rim = new THREE.DirectionalLight('#a9bbff', 0.9); scene.add(rim);
window.go = async (url, specs, opt) => {
  const g = (await new GLTFLoader().loadAsync(url)).scene;
  if (opt.unlit) g.traverse(o => { if (o.isMesh) { o.material = new THREE.MeshBasicMaterial({map: o.material.map}); } });
  // sharp textures on surfaces seen at a slant (walls seen nearly edge-on), as any game engine sets it
  const an = opt.noaniso ? 1 : r.capabilities.getMaxAnisotropy();
  g.traverse(o => { if (o.isMesh) for (const k of ['map', 'normalMap', 'emissiveMap']) if (o.material[k]) { o.material[k].anisotropy = an; o.material[k].needsUpdate = true; } });
  window.aniso = an;
  scene.add(g);
  const names = []; g.traverse(o => { if (o.name) names.push(o.name); });
  const door = g.getObjectByName('door');
  const base = door ? door.quaternion.clone() : null;
  const door2 = g.getObjectByName('door_2');                     // a second leaf (double doors), if the model has one
  const base2 = door2 ? door2.quaternion.clone() : null;
  const box = new THREE.Box3().setFromObject(g);
  const out = {names};
  for (const s of specs) {
    r.setSize(s.w, s.h, false);
    if (door) { door.quaternion.copy(base); door.rotateY((s.door ?? opt.door ?? 0) * Math.PI / 180); }
    if (door2) { door2.quaternion.copy(base2); door2.rotateY((s.door2 ?? opt.door2 ?? -(s.door ?? opt.door ?? 0)) * Math.PI / 180); }
    g.traverse(o => { if (o.name && s.hide && s.hide.includes(o.name)) o.visible = false; else if (o.name) o.visible = true; });
    let cam, dir;
    if (s.persp) {
      cam = new THREE.PerspectiveCamera(s.fov || 60, s.w / s.h, 0.05, 100);
      cam.position.set(...s.pos); cam.lookAt(new THREE.Vector3(...s.look));
      dir = new THREE.Vector3(...s.pos).sub(new THREE.Vector3(...s.look)).normalize();
    } else {
      const a = (s.az || 0) * Math.PI / 180, e = (s.el || 0) * Math.PI / 180;
      dir = new THREE.Vector3(Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e));
      const c = s.center ? new THREE.Vector3(...s.center) : box.getCenter(new THREE.Vector3());
      const half = s.half || box.getSize(new THREE.Vector3()).length() / 2;
      const hw = half * s.w / s.h;
      cam = new THREE.OrthographicCamera(-hw, hw, half, -half, 0.1, 200);
      cam.position.copy(c).addScaledVector(dir, 60);
      cam.up.set(0, 1, 0); if (Math.abs(s.el) > 89) cam.up.set(0, 0, -1);
      cam.lookAt(c);
      if (s.roll) cam.rotateZ(s.roll * Math.PI / 180);
    }
    cam.updateProjectionMatrix();
    // lights on the viewer's side: the key from above-right of the view, the rim from behind
    const side = new THREE.Vector3(dir.z, 0, -dir.x).normalize();
    key.position.copy(dir).multiplyScalar(2.5).addScaledVector(side, 1.5).add(new THREE.Vector3(0, 2, 0));
    rim.position.copy(dir).multiplyScalar(-2).addScaledVector(side, -2).add(new THREE.Vector3(0, 1, 0));
    hemi.intensity = 1.7; rim.intensity = 0.9; key.intensity = 2.0;
    if (opt.raking) {
      hemi.intensity = 0.35; rim.intensity = 0.0; key.intensity = 3.2;
      key.position.copy(side).multiplyScalar(-1).addScaledVector(dir, 0.3).add(new THREE.Vector3(0, 0.3, 0));
    }
    r.render(scene, cam);
    out[s.name] = r.domElement.toDataURL('image/png');
  }
  return out;
};
window.ready = true;
</script></body></html>"""

VIEWS = {
    "front": dict(az=0, el=0), "rear": dict(az=180, el=0), "left": dict(az=-90, el=0), "right": dict(az=90, el=0),
    "top": dict(az=0, el=90), "three": dict(az=25, el=25),
    "inside": dict(persp=True, pos=[-0.25, 1.6, 1.08], look=[0.55, 1.25, -1.17], fov=80),
}


def render(prefix, glb, specs, **opt):
    assert os.path.isfile(glb), glb
    W = max(s.get("w", 800) for s in specs); Hh = max(s.get("h", 800) for s in specs)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                              args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        try:
            pg = b.new_page(viewport={"width": W, "height": Hh})
            pg.set_default_timeout(180000)
            def route(rt):  # noqa
                u = rt.request.url.split("http://x", 1)[1]
                if u == "/":
                    rt.fulfill(body=PAGE, content_type="text/html")
                elif u.startswith("/lib/"):
                    rt.fulfill(path=LIB + u[5:], content_type="text/javascript")
                elif u.startswith("/model.glb"):
                    rt.fulfill(path=glb, content_type="model/gltf-binary")
                else:
                    rt.fulfill(status=404, body="")
            pg.route("http://x/**", route)
            pg.goto("http://x/")
            pg.wait_for_function("window.ready === true")
            out = pg.evaluate("([v,o]) => window.go('/model.glb', v, o)", [specs, opt])
        finally:
            b.close()
    files = []
    for k, d in out.items():
        if k == "names":
            continue
        f = f"{prefix}_{k}.png"
        open(f, "wb").write(base64.b64decode(d.split(",", 1)[1])); files.append(f)
    return files, out["names"]


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = {}
    for x in sys.argv[1:]:
        if x.startswith("--"):
            k, _, v = x[2:].partition("=")
            opt[k] = float(v) if v else True
    size = int(opt.pop("size", 900))
    specs = []
    for v in a[2:] or ["three", "front", "rear", "left", "right", "top", "inside"]:
        if "=" in v:
            nm, _, ae = v.partition("="); az, el = (float(t) for t in ae.split(","))
            s = dict(name=nm, az=az, el=el)
        else:
            s = dict(name=v, **VIEWS[v])
        s.setdefault("w", size); s.setdefault("h", size * 9 // 16 if v == "inside" else size)
        if not s.get("persp"):
            s.setdefault("half", 4.6)
            s.setdefault("center", [0.0, 1.6, 0.6])
        specs.append(s)
    files, names = render(a[0], a[1], specs, **opt)
    print(files); print("nodes:", names)
