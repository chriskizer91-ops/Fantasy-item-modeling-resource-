"""Build the effects page as a FOLDER (index.html + lib/ + models/) for publishing as a live page on claude.ai.

The single-file page (build_effects_viewer.py) packs everything into one HTML file for a phone. A published page may
load its own files instead, so here three.js, the effects code (lib/weapon-effects.js, lib/dangle.js) and each
model are separate files: republishing after a new model only sends that model and the small index.html. The page
host does not serve .glb files, so each model is wrapped as models/<id>.json ({"glb": the GLB file as base64 text})
and unwrapped in the page.

Run:  python3 -I tools/effects/build_live_page.py out_folder status.json collection:id [collection:id ...]
status.json describes the round being worked on, shown behind a small button under the title:
  {"title": "Knives", "updated": "Dec 8, 15:40",
   "rows": [{"name": "Faire Cutler's Knife", "state": "ready", "id": "01-faire-cutlers-knife"},
            {"name": "Owl-Hush Knife", "state": "being built"}]}
Rows with an id that is on the page jump to that model when tapped, whatever their state. Pass "-" for no status.

For the OBJECTS page (lanterns, candles, books, props; the partner of the weapons page) add --objects: the page is
then build_objects_viewer.py's, and the picks are "collection/folder:id":
  python3 -I tools/effects/build_live_page.py --objects out_folder status.json altar-pieces-and-places/props:<id> ...
"""
import base64, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_effects_viewer as V

STYLE = """
#round{pointer-events:auto;margin:8px auto 0;display:none;min-height:36px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:rgba(36,28,46,.85);color:var(--gold);font:14px system-ui,sans-serif}
#sheet{position:fixed;inset:0;background:rgba(8,5,12,.72);display:none;align-items:flex-end;justify-content:center;z-index:5}
#sheet.open{display:flex}
#panel{width:min(520px,100%);max-height:80%;overflow:auto;background:var(--card);border:1px solid var(--line);border-radius:20px 20px 0 0;padding:18px 16px calc(18px + env(safe-area-inset-bottom,0px))}
#panel h2{margin:0 0 2px;font-size:20px} #panel p{margin:0 0 12px;color:var(--soft);font:13px system-ui,sans-serif}
#panel ul{list-style:none;margin:0;padding:0}
#panel li{display:flex;justify-content:space-between;gap:12px;align-items:center;min-height:48px;padding:6px 4px;border-top:1px solid var(--line);font:15px system-ui,sans-serif}
#panel li span:last-child{color:var(--soft);font-size:13px;white-space:nowrap}
#panel li.ready{cursor:pointer} #panel li.ready span:last-child{color:var(--gold)}
#close{margin-top:14px;width:100%;min-height:48px;border-radius:14px;border:1px solid var(--line);background:transparent;color:var(--ink);font:16px system-ui,sans-serif}
"""
SEARCH = ("A phone-friendly 3D viewer of fantasy weapon game models: knives, swords, a spear, a glaive, an axe, a staff "
          "and a war hammer. Drag to turn a weapon, pinch to zoom, step through the weapons with the arrows, and switch "
          "between three looks: Plain, Shadow (dark purple smoke) and Fate (purple energy charging up). A button under "
          "the title lists the models being worked on now. Dark plum background with gold buttons.")


def main():
    global V
    objects = "--objects" in sys.argv; argv = [a for a in sys.argv[1:] if a != "--objects"]
    if objects:
        import build_objects_viewer as V
    page_title = V.TITLE if objects else "Weapon effects"
    live_title = V.LIVE_TITLE if objects else "Fantasy Weapons: 3D models"
    search = V.SEARCH if objects else SEARCH
    out, status, picks = argv[0], argv[1], argv[2:]
    os.makedirs(os.path.join(out, "lib"), exist_ok=True); os.makedirs(os.path.join(out, "models"), exist_ok=True)
    L = V.LIB
    shutil.copy(L + "three.module.min.js", os.path.join(out, "lib", "three.module.min.js"))
    shutil.copy(L + "jsm/utils/BufferGeometryUtils.js", os.path.join(out, "lib", "BufferGeometryUtils.js"))
    shutil.copy(L + "jsm/controls/OrbitControls.js", os.path.join(out, "lib", "OrbitControls.js"))
    gl = open(L + "jsm/loaders/GLTFLoader.js").read().replace("'../utils/BufferGeometryUtils.js'", "'bgu'")
    open(os.path.join(out, "lib", "GLTFLoader.js"), "w").write(gl)
    shutil.copy(os.path.join(V.REPO, "effects", "weapon-effects.js"), os.path.join(out, "lib", "weapon-effects.js"))
    shutil.copy(os.path.join(V.REPO, "effects", "dangle.js"), os.path.join(out, "lib", "dangle.js"))
    imap = {"imports": {"three": "./lib/three.module.min.js", "bgu": "./lib/BufferGeometryUtils.js",
                        "gltf": "./lib/GLTFLoader.js", "orbit": "./lib/OrbitControls.js", "fx": "./lib/weapon-effects.js",
                        "dangle": "./lib/dangle.js"}}
    items = V.items_for(picks)
    files = []
    for it in items:
        it["id"] = it.pop("file")[:-4]
        glb = base64.b64encode(open(it.pop("path"), "rb").read()).decode()
        json.dump({"glb": glb}, open(os.path.join(out, "models", it["id"] + ".json"), "w")); files.append(f"models/{it['id']}.json")
    rnd = json.load(open(status)) if status != "-" else None
    h = V.PAGE

    def rep(a, b):
        nonlocal h
        assert h.count(a) == 1, a[:60]; h = h.replace(a, b)
    rep(f"<title>{page_title}</title>", f"<title>{live_title}</title>\n"
        f'<meta name="claude:search" content="{search}">')
    rep("</style>", STYLE + "</style>")
    rep('<p id="nums"></p></header>', '<p id="nums"></p><button id="round"></button></header>\n'
        '<div id="sheet"><div id="panel" role="dialog" aria-modal="true" aria-labelledby="rt"><h2 id="rt"></h2><p id="ru"></p>'
        '<ul id="rl"></ul><button id="close">Close</button></div></div>')
    rep("const MODELS=MODELS_JSON;", "const ROUND=" + json.dumps(rnd) + ";")
    rep("    const b = atob(MODELS[m.key]), u = new Uint8Array(b.length); for (let k = 0; k < b.length; k++) u[k] = b.charCodeAt(k);\n",
        "    document.getElementById('nums').textContent = 'Loading…';\n"
        "    const b = atob((await (await fetch('models/' + m.id + '.json')).json()).glb), u = new Uint8Array(b.length);\n"
        "    for (let k = 0; k < b.length; k++) u[k] = b.charCodeAt(k);\n"
        "    document.getElementById('nums').textContent = `${Math.round(m.size_cm)} cm · ${m.triangles.toLocaleString()} triangles`;\n")
    rep("document.getElementById('prev').onclick",
        "if (ROUND) {\n"
        "  const rb = document.getElementById('round'), sh = document.getElementById('sheet');\n"
        "  const done = ROUND.rows.filter(x => x.state === 'ready').length;\n"
        "  rb.textContent = `${ROUND.title}: ${done} of ${ROUND.rows.length} ready`; rb.style.display = 'inline-block';\n"
        "  document.getElementById('rt').textContent = ROUND.title;\n"
        "  document.getElementById('ru').textContent = 'Updated ' + ROUND.updated;\n"
        "  const ul = document.getElementById('rl');\n"
        "  for (const row of ROUND.rows) {\n"
        "    const li = document.createElement('li'), a = document.createElement('span'), b = document.createElement('span');\n"
        "    a.textContent = row.name; const at = ITEMS.findIndex(x => x.id === row.id);\n"
        "    b.textContent = at >= 0 ? `${row.state} · view ›` : row.state; li.append(a, b);\n"
        "    if (at >= 0) { li.className = 'ready'; li.onclick = () => { sh.classList.remove('open'); idx = at; show(); }; }\n"
        "    ul.append(li);\n"
        "  }\n"
        "  rb.onclick = () => sh.classList.add('open');\n"
        "  document.getElementById('close').onclick = () => sh.classList.remove('open');\n"
        "  sh.onclick = ev => { if (ev.target === sh) sh.classList.remove('open'); };\n"
        "}\n"
        "document.getElementById('prev').onclick")
    h = h.replace("IMPORTMAP", json.dumps(imap)).replace("ITEMS_JSON", json.dumps(items))
    open(os.path.join(out, "index.html"), "w").write(h)
    print(out, len(items), "objects;" if objects else "weapons;", "files:", "index.html lib/*.js", " ".join(files))


if __name__ == "__main__":
    main()
