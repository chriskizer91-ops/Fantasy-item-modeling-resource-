"""Pack the ruins viewer, the 3D engine and the building models into ONE html file that works
offline (open it straight from a phone's Downloads).

Run:  python3 build_viewer.py out.html [id ...]      (no ids = every building in the manifest;
      group:ruins or group:tents in place of ids = every building of that group: the ruins and the tents each
      have their own page, because all of them in one page would pass 100 MB)
three.js is read from his Cast of Five repo (read only), the same copy his other viewers use.
Each page must stay under 100 MB to go into his Hyperdot Arcade; one house is about 9 MB.
The page has an outside view and a walk view for every building; the walking numbers come from walk.py.
"""
import base64, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from walk import walk_block
REPO = os.path.dirname(os.path.dirname(HERE))
LIB = "/home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-/lib/three/"
MODELS_DIR = os.environ.get("RUINS_MODELS") or os.path.join(REPO, "collections", "altar-pieces-and-places", "models")


def du(s):
    return "data:text/javascript;base64," + base64.b64encode(s.encode()).decode()


def main():
    out = sys.argv[1]; ids = sys.argv[2:]
    three = open(LIB + "three.module.min.js").read()
    bgu = open(LIB + "jsm/utils/BufferGeometryUtils.js").read()
    gl = open(LIB + "jsm/loaders/GLTFLoader.js").read().replace("'../utils/BufferGeometryUtils.js'", "'bgu'")
    oc = open(LIB + "jsm/controls/OrbitControls.js").read()
    imap = {"imports": {"three": du(three), "bgu": du(bgu), "gltf": du(gl), "orbit": du(oc)}}
    man = json.load(open(os.path.join(MODELS_DIR, "manifest.json")))
    if ids:
        groups = [i[6:] for i in ids if i.startswith("group:")]
        man = [m for m in man if m["id"] in ids or m.get("group") in groups]
    if not man:
        sys.exit("no building in the manifest matches " + " ".join(ids))
    tents = all(m.get("group") == "tents" for m in man)
    keep = ["id", "name", "file", "triangles", "kb", "walls_m", "size_label", "door", "inside", "bounds_m", "walk"]
    for m in man:
        if "walk" not in m:                      # an older manifest: work the walking numbers out now
            m["walk"] = walk_block(m)
    man = [{k: m[k] for k in keep if k in m} for m in man]
    models = {m["file"]: base64.b64encode(open(os.path.join(MODELS_DIR, m["file"]), "rb").read()).decode() for m in man}
    h = open(os.path.join(HERE, "viewer_template.html")).read()
    swaps = [
        ('<script type="importmap">{"imports":{"three":"./lib/three/three.module.min.js"}}</script>',
         '<script type="importmap">' + json.dumps(imap) + '</script>'),
        ("import { GLTFLoader } from './lib/three/jsm/loaders/GLTFLoader.js';", "import { GLTFLoader } from 'gltf';"),
        ("import { OrbitControls } from './lib/three/jsm/controls/OrbitControls.js';", "import { OrbitControls } from 'orbit';"),
        ("const g = (await new GLTFLoader().loadAsync('collections/altar-pieces-and-places/models/' + man.file)).scene;",
         "const bin = atob(MODELS[man.file]), u = new Uint8Array(bin.length); for (let k = 0; k < bin.length; k++) u[k] = bin.charCodeAt(k);\n"
         "  const g = (await new GLTFLoader().parseAsync(u.buffer, '')).scene;"),
        ("try { list = await (await fetch('collections/altar-pieces-and-places/models/manifest.json')).json(); }",
         "try { list = MANIFEST; }"),
        ('<script type="module">', '<script>const MANIFEST=' + json.dumps(man) + ';const MODELS=' + json.dumps(models)
         + ';</script>\n<script type="module">'),
    ]
    for a, b in swaps:
        assert a in h, a[:60]
        h = h.replace(a, b)
    if tents:                                    # the page's name in the browser tab
        assert "Ruins viewer" in h
        h = h.replace("Ruins viewer", "Tents viewer")
    open(out, "w").write(h)
    print(out, round(os.path.getsize(out) / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
