"""Make the folder of files for a claude.ai artifact of the ruins viewer, so he can open a building in the
Claude app without downloading anything.

Run:  python3 build_artifact.py out_folder [id ...]    (no ids = every building in the manifest; the name at the
      top of the page becomes a picker when there is more than one)
Then publish out_folder's files as an artifact (index.html is the page; the rest sit beside it).

It is the same page as ruins-viewer.html (outside view and walk view), but an artifact page may not carry its
3D engine inside itself the way the one-file viewer does, so the engine, the loader and the model are separate
files beside the page (the model as a script of text, because an artifact does not serve .glb files). The one change to the engine's loader: pictures inside the model are opened as plain
images, which an artifact page allows.
"""
import base64, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from walk import walk_block
REPO = os.path.dirname(os.path.dirname(HERE))
LIB = "/home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-/lib/three/"
MODELS_DIR = os.environ.get("RUINS_MODELS") or os.path.join(REPO, "collections", "altar-pieces-and-places", "models")
# RUINS_TRY_SIZES=1,1.2,1.4 adds a row of size buttons, so he can choose a building's size by walking it
TRY = "window.TRY_SIZES=[%s];" % os.environ["RUINS_TRY_SIZES"] if os.environ.get("RUINS_TRY_SIZES") else ""
SEARCH = ("A 3D model of a ruined stone cottage with a broken thatched roof that you can turn with one finger and "
          "walk through from a first-person camera. Buttons switch between the outside view and walking, jump "
          "inside the room, and open the door. Dark plum background with gold buttons, made for a phone. "
          "A building viewer, walk-through, 3D tour.")
SEARCH_MANY = ("3D models of ruined fantasy buildings (a stone cottage, a broken round watchtower) that you can turn "
               "with one finger and walk through from a first-person camera. Pick a building at the top; buttons "
               "switch between the outside view and walking, jump inside, and open the door. Dark plum background "
               "with gold buttons, made for a phone. A building viewer, walk-through, 3D tour.")


def main():
    out = sys.argv[1]; want = sys.argv[2:]
    os.makedirs(out, exist_ok=True)
    man = json.load(open(os.path.join(MODELS_DIR, "manifest.json")))
    groups = [w[6:] for w in want if w.startswith("group:")]       # group:ruins or group:tents, as build_viewer.py
    man = [m for m in man if m["id"] in want or m.get("group") in groups] or man
    kind = "Tents" if all(m.get("group") == "tents" for m in man) else "Ruins"
    keep = ["id", "name", "file", "pieces", "triangles", "kb", "walls_m", "size_label", "door", "inside", "bounds_m", "walk"]
    for m in man:
        m.setdefault("walk", walk_block(m))
    # an artifact serves pages, scripts and pictures but not .glb files, so each model travels as a script
    # holding the same bytes written out as text; the page turns it back into the model when it is picked
    for k, m in enumerate(man):
        glb = (k == 0 and os.environ.get("RUINS_GLB")) or os.path.join(MODELS_DIR, m["file"])
        raw = open(glb, "rb").read(); PIECE = 15_000_000        # a piece of 15 MB of model is a 20 MB script
        pieces = [raw[i:i + PIECE] for i in range(0, len(raw), PIECE)]
        m["pieces"] = len(pieces)                               # an artifact file may not be over 32 MB
        for n, piece in enumerate(pieces):
            name = m["file"].replace(".glb", ".model.js" if n == 0 else f".model.{n + 1}.js")
            open(os.path.join(out, name), "w").write('export default "' + base64.b64encode(piece).decode() + '";\n')
    man = [{k: m[k] for k in keep if k in m} for m in man]
    title = man[0]["name"] if len(man) == 1 else kind
    search = SEARCH if len(man) == 1 else SEARCH_MANY
    shutil.copy(LIB + "three.module.min.js", os.path.join(out, "three.module.min.js"))
    shutil.copy(LIB + "jsm/controls/OrbitControls.js", os.path.join(out, "OrbitControls.js"))
    shutil.copy(LIB + "jsm/utils/BufferGeometryUtils.js", os.path.join(out, "BufferGeometryUtils.js"))
    gl = open(LIB + "jsm/loaders/GLTFLoader.js").read()
    a = "'../utils/BufferGeometryUtils.js'"; assert a in gl; gl = gl.replace(a, "'./BufferGeometryUtils.js'")
    a = "this.textureLoader = new ImageBitmapLoader( this.options.manager );"
    assert a in gl; gl = gl.replace(a, "this.textureLoader = new TextureLoader( this.options.manager );")
    open(os.path.join(out, "GLTFLoader.js"), "w").write(gl)
    h = open(os.path.join(HERE, "viewer_template.html")).read()
    swaps = [
        ('<script type="importmap">{"imports":{"three":"./lib/three/three.module.min.js"}}</script>',
         '<script type="importmap">{"imports":{"three":"./three.module.min.js"}}</script>'),
        ("<title>Ruins viewer</title>", "<title>" + title + " · walk-through</title>\n"
         '<meta name="claude:search" content="' + search + '">'),
        ("import { GLTFLoader } from './lib/three/jsm/loaders/GLTFLoader.js';", "import { GLTFLoader } from './GLTFLoader.js';"),
        ("import { OrbitControls } from './lib/three/jsm/controls/OrbitControls.js';", "import { OrbitControls } from './OrbitControls.js';"),
        ("const g = (await new GLTFLoader().loadAsync('collections/altar-pieces-and-places/models/' + man.file)).scene;",
         "const parts = [];\n"
         "    for (let n = 0; n < (man.pieces || 1); n++) {\n"
         "      const bin = atob((await import('./' + man.file.replace('.glb', n ? '.model.' + (n + 1) + '.js' : '.model.js'))).default), p = new Uint8Array(bin.length);\n"
         "      for (let k = 0; k < bin.length; k++) p[k] = bin.charCodeAt(k);\n"
         "      parts.push(p);\n"
         "    }\n"
         "    const u = new Uint8Array(parts.reduce((s, p) => s + p.length, 0)); let at = 0; for (const p of parts) { u.set(p, at); at += p.length; }\n"
         "    const g = (await new GLTFLoader().parseAsync(u.buffer, '')).scene;"),
        ("try { list = await (await fetch('collections/altar-pieces-and-places/models/manifest.json')).json(); }", "try { list = MANIFEST; }"),
        ("document.title = 'Ruins viewer · ' + man.name; ", "" if len(man) == 1 else "document.title = man.name + ' · walk-through'; "),
        ('<script type="module">', '<script>const MANIFEST=' + json.dumps(man) + ';' + TRY + '</script>\n<script type="module">'),
    ]
    for a, b in swaps:
        assert a in h, a[:60]
        h = h.replace(a, b)
    open(os.path.join(out, "index.html"), "w").write(h)
    for f in sorted(os.listdir(out)):
        print(f"{f:<32}{os.path.getsize(os.path.join(out, f)) / 1e6:6.2f} MB")


if __name__ == "__main__":
    main()
