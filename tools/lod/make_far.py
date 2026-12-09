"""Make the DISTANCE VERSION ("far model") of a game model: a much lighter copy that a game swaps in when the object
is small on screen (20 or 30 lanterns in one frame).

Run:  python3 -I -B tools/lod/make_far.py altar-pieces-and-places/props:u1-p3-signal-lantern [more picks ...]
      python3 -I -B tools/lod/make_far.py --out /home/claude/work/lod/test fantasy-weapons:01-faire-cutlers-knife
A pick is "collection/folder:id" (collections/<collection>/models/<folder>/manifest.json) or "collection:id"
(collections/<collection>/models/manifest.json), as for tools/effects/build_objects_viewer.py.
It writes far/<id>.glb inside the model's folder and adds far_file, far_triangles, far_kb and far_texture_px to the
model's manifest entry (under the same lock as tools/props_01/make_manifest.py). With --out <folder> it writes
<folder>/far/<id>.glb and <folder>/<id>.far.json instead and leaves the repo alone. --measure also works out
far_use_below (see measure_far.py) and stores it.

The far model is a drop-in swap: same size, origin and axes, the same root node name and the same named parts
(body, glow, charm, mount, blade, hilt ...) with the same part origins. What it does, in plain words:

1. Parts that move or can be left out (charm, mount) are made on their own; everything else together.
2. Small or thin pieces that lie on another surface (bars in front of glass, ribs on a dome or a paper globe,
   rivets, studs, hinges, wrapped cords) are left out of the shape: they come back as paint. Thin pieces that
   stand free (a carrying ring, a bracket, a blade, a chair leg) stay.
3. What is left is wrapped in one closed skin a little over a millimetre outside it (small gaps closed, so a tassel's
   cords become one solid tassel) and thinned to the triangle budget, never closing a ring's hole, flipping or
   squashing a triangle; thin parts get more triangles than their area alone would give them.
4. Hard edges where the near model has flat faces meeting at an angle, smooth shading on round parts.
5. A new texture layout, then the near model's look is baked in: for each texture pixel, the outermost near
   surface along the far surface's outward direction gives the colour (so bars and ribs are painted onto the
   pane or the dome) and the glow. A little of the near model's surface relief (its normal map) is baked into the
   colour under a soft top-front light, as there is no normal map.
6. One material like the near one (same roughness, glow strength), minus the normal map.
"""
import argparse, fcntl, io, json, os, sys, tempfile, time
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import far_geom as FG

REPO = os.path.dirname(os.path.dirname(HERE))
LOCK = "/home/claude/work/props01/.manifest.lock"     # the lock tools/props_01/make_manifest.py takes

DEFAULTS = dict(
    tris=1200,          # triangle budget for the whole far model
    px=256,             # colour map size (pixels)
    glow_px=256,        # glow map size (pixels), when the near model glows
    grid=220,           # wrap grid: cells along the model's longest side
    close=2.5,          # gaps narrower than about 2 x close grid cells are closed
    thin=0.016,         # a piece thinner than this share of the model's size is "thin"
    small=0.03,         # a piece smaller than this share of the model's size is "small"
    shade=0.6,          # how much of the near model's relief is baked into the colour (0 = none)
    min_part=60,        # fewest triangles for a part made on its own (charm, mount)
    jpeg=85,            # JPEG quality of the maps
)
SETTINGS = {            # optional settings for one model, by id: e.g. "n1-p3-faire-lantern": {"tris": 1400}
}
OWN = ("charm", "mount")          # parts made on their own (they move, or a game may leave them out)
KEEP_SHAPE = ("glow",)            # parts never left out as paint


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- reading and writing GLB files

CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def _trs(nd_):
    M = np.eye(4)
    if nd_.matrix:
        return np.asarray(nd_.matrix, float).reshape(4, 4).T
    if nd_.scale:
        M = np.diag(list(nd_.scale) + [1.0]) @ M
    if nd_.rotation:
        x, y, z, w = nd_.rotation
        R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                      [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                      [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        R4 = np.eye(4); R4[:3, :3] = R; M = R4 @ M
    if nd_.translation:
        T = np.eye(4); T[:3, 3] = nd_.translation; M = T @ M
    return M


def read_glb(path):
    """The model as numpy: its parts (in the model's own frame, metres) and its material and maps."""
    import pygltflib as G
    g = G.GLTF2().load(path); blob = g.binary_blob()

    def acc(i):
        a = g.accessors[i]; bv = g.bufferViews[a.bufferView]; n = NC[a.type]
        off = (bv.byteOffset or 0) + (a.byteOffset or 0)
        arr = np.frombuffer(blob, CT[a.componentType], count=a.count * n, offset=off)
        return arr.reshape(a.count, n) if n > 1 else arr

    def img(ti):
        if ti is None:
            return None
        im = g.images[g.textures[ti.index].source]; bv = g.bufferViews[im.bufferView]
        return np.asarray(Image.open(io.BytesIO(blob[bv.byteOffset:bv.byteOffset + bv.byteLength])).convert("RGB"))

    root_i = g.scenes[g.scene or 0].nodes[0]
    root = g.nodes[root_i]
    R0 = _trs(root)
    parts = []
    order = [root_i] if root.mesh is not None and not root.children else list(root.children or [])
    for ni in order:
        nd_ = g.nodes[ni]
        if nd_.mesh is None:
            continue
        M = _trs(nd_) if ni != root_i else np.eye(4)
        for pr in g.meshes[nd_.mesh].primitives:
            P = acc(pr.attributes.POSITION).astype(np.float64)
            N = acc(pr.attributes.NORMAL).astype(np.float64)
            UV = acc(pr.attributes.TEXCOORD_0).astype(np.float64)
            F = (acc(pr.indices).astype(np.int64) if pr.indices is not None else np.arange(len(P))).reshape(-1, 3)
            Pw = P @ M[:3, :3].T + M[:3, 3]
            Nw = N @ np.linalg.inv(M[:3, :3])
            Nw /= np.maximum(np.linalg.norm(Nw, axis=1), 1e-12)[:, None]
            parts.append(dict(name=nd_.name or "body", M=M, node=nd_, P=Pw, N=Nw, UV=UV, F=F, material=pr.material or 0))
    m = g.materials[parts[0]["material"]] if g.materials else None
    pbr = m.pbrMetallicRoughness if m else None
    mat = dict(name=(m.name if m else None) or (root.name or "far"),
               rough=pbr.roughnessFactor if pbr and pbr.roughnessFactor is not None else 1.0,
               metal=pbr.metallicFactor if pbr and pbr.metallicFactor is not None else 1.0,
               base_factor=pbr.baseColorFactor if pbr else None,
               emissive_factor=m.emissiveFactor if m else None, extensions=dict(m.extensions or {}) if m else {},
               double=bool(m.doubleSided) if m else False)
    tex = dict(color=img(pbr.baseColorTexture if pbr else None), normal=img(m.normalTexture if m else None),
               emissive=img(m.emissiveTexture if m else None))
    single = root.mesh is not None and not root.children
    return dict(gltf=g, root=root, root_M=R0, parts=parts, mat=mat, tex=tex, single=single,
                ext_used=list(g.extensionsUsed or []), sampler=g.samplers[0] if g.samplers else None)


def _jpeg(arr, q):
    b = io.BytesIO(); Image.fromarray(arr).save(b, "JPEG", quality=q, subsampling=0 if q >= 90 else 2, optimize=True)
    return b.getvalue()


def write_glb(path, model, nodes, color, emissive, jpeg_q):
    """nodes: list of (name, M (4x4 node transform), V (model frame), N, UV (glTF: t down), F). Same root name and
    extras as the near model; one material like the near one, without a normal map."""
    import pygltflib as G
    blobs = []

    def add(b):
        off = sum(len(x) for x in blobs); pad = (-len(b)) % 4
        blobs.append(b + b"\0" * pad); return off, len(b)
    views, accs, meshes, gnodes = [], [], [], []

    def acc_for(arr, tgt, typ, ct, mm=False):
        off, ln = add(arr.tobytes())
        views.append(G.BufferView(buffer=0, byteOffset=off, byteLength=ln, target=tgt))
        a = G.Accessor(bufferView=len(views) - 1, componentType=ct, count=len(arr), type=typ)
        if mm:
            a.min = arr.min(0).tolist(); a.max = arr.max(0).tolist()
        accs.append(a); return len(accs) - 1
    near = model["parts"]
    for name, M, V, N, UV, F in nodes:
        Minv = np.linalg.inv(M)
        v = (V @ Minv[:3, :3].T + Minv[:3, 3]).astype(np.float32)
        n = N @ M[:3, :3]
        n = (n / np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]).astype(np.float32)
        a0 = acc_for(np.ascontiguousarray(v), 34962, "VEC3", 5126, mm=True)
        a1 = acc_for(np.ascontiguousarray(n), 34962, "VEC3", 5126)
        a2 = acc_for(np.ascontiguousarray(np.round(np.clip(UV, 0, 1) * 65535).astype(np.uint16)), 34962, "VEC2", 5123)
        accs[a2].normalized = True       # texture places as 16-bit numbers (allowed by glTF without extensions)
        idx = F.astype(np.uint16 if len(v) < 65536 else np.uint32).ravel()
        a3 = acc_for(idx, 34963, "SCALAR", 5123 if len(v) < 65536 else 5125)
        meshes.append(G.Mesh(name=name, primitives=[G.Primitive(attributes=G.Attributes(POSITION=a0, NORMAL=a1, TEXCOORD_0=a2),
                                                               indices=a3, material=0)]))
        src = next(p["node"] for p in near if p["name"] == name)
        gn = G.Node(mesh=len(meshes) - 1, name=name)
        for k in ("translation", "rotation", "scale", "matrix"):
            if getattr(src, k):
                setattr(gn, k, list(getattr(src, k)))
        gnodes.append(gn)
    images, textures = [], []

    def add_img(arr):
        off, ln = add(_jpeg(arr, jpeg_q))
        views.append(G.BufferView(buffer=0, byteOffset=off, byteLength=ln))
        images.append(G.Image(bufferView=len(views) - 1, mimeType="image/jpeg"))
        textures.append(G.Texture(source=len(images) - 1, sampler=0))
        return len(textures) - 1
    mt = model["mat"]
    tc = add_img(color)
    mat = G.Material(name=mt["name"], pbrMetallicRoughness=G.PbrMetallicRoughness(
        baseColorTexture=G.TextureInfo(index=tc), metallicFactor=mt["metal"], roughnessFactor=mt["rough"]),
        doubleSided=mt["double"])
    if emissive is not None:
        mat.emissiveTexture = G.TextureInfo(index=add_img(emissive))
        mat.emissiveFactor = list(mt["emissive_factor"] or [1.0, 1.0, 1.0])
    ext = {k: v for k, v in mt["extensions"].items() if k != "KHR_materials_clearcoat"}   # glow strength and the like carry over
    if ext:
        mat.extensions = ext
    root = model["root"]
    sp = model["sampler"]
    sampler = G.Sampler(magFilter=9729, minFilter=9987, wrapS=(sp.wrapS if sp else 33071) or 33071, wrapT=(sp.wrapT if sp else 33071) or 33071)
    if model["single"]:
        gn = gnodes[0]; gn.name = root.name; gn.extras = dict(root.extras or {})
        for k in ("translation", "rotation", "scale", "matrix"):
            setattr(gn, k, list(getattr(root, k)) if getattr(root, k) else None)
        allnodes = [gn]
    else:
        rn = G.Node(name=root.name, children=list(range(1, len(gnodes) + 1)), extras=dict(root.extras or {}))
        for k in ("translation", "rotation", "scale", "matrix"):
            if getattr(root, k):
                setattr(rn, k, list(getattr(root, k)))
        allnodes = [rn] + gnodes
    gl = G.GLTF2(scene=0, scenes=[G.Scene(nodes=[0])], nodes=allnodes, meshes=meshes, materials=[mat], accessors=accs,
                 bufferViews=views, buffers=[G.Buffer(byteLength=sum(len(x) for x in blobs))], images=images,
                 textures=textures, samplers=[sampler],
                 asset=G.Asset(version="2.0", generator="Fantasy Item Modeling Resource lod (distance version)"))
    used = [e for e in model["ext_used"] if e in ext]
    if used:
        gl.extensionsUsed = used
    gl.set_binary_blob(b"".join(blobs))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    gl.save_binary(path)
    return os.path.getsize(path)


# ---------------------------------------------------------------- the far model

def make_far(src, dst, opt):
    t_start = time.time()
    model = read_glb(src)
    parts = model["parts"]
    allP = np.concatenate([p["P"] for p in parts])
    size = float((allP.max(0) - allP.min(0)).max())
    h = size / opt["grid"]
    names = [p["name"] for p in parts]
    groups = {}
    for i, p in enumerate(parts):
        groups.setdefault(p["name"] if p["name"] in OWN else "main", []).append(i)
    log(f"  {os.path.basename(src)}: {size * 100:.1f} cm, parts {names}, grid {h * 1000:.2f} mm")

    # 1-3: shape of each group: leave the details out, wrap, first thinning
    G = {}
    for gk, idx in groups.items():
        near = FG.weld([parts[i] for i in idx])
        det = FG.details(near, size, h, opt["thin"], opt["small"], KEEP_SHAPE, log=log)
        near["detail"] = det
        V, F = FG.wrap(near["V"], near["F"][~det], h, 0.5 * h, opt["close"] * h)
        V, F = FG.pre_thin(V, F, 12000)
        G[gk] = dict(near=near, V=V, F=F)
        log(f"  {gk}: near {len(near['F'])} triangles, {det.sum()} of them details painted; wrapped and thinned to {len(F)}")
    # 3: thin all groups together (one budget), thin parts weighted up
    Vs, Fs, gid = [], [], []
    off = 0
    keys = list(G)
    for gi, gk in enumerate(keys):
        g = G[gk]
        Vs.append(g["V"]); Fs.append(g["F"] + off); gid.append(np.full(len(g["V"]), gi)); off += len(g["V"])
    V = np.concatenate(Vs); F = np.concatenate(Fs); gid = np.concatenate(gid)
    w = FG.thin_weight(V, F, size)
    floors = {gi: opt["min_part"] for gi, gk in enumerate(keys) if gk != "main"}
    V2, F2, g2 = FG.qem_groups(V, F, gid, opt["tris"], w, floors)
    # 4: parts, hard edges and normals
    faces_node = np.full(len(F2), "", object)
    for gi, gk in enumerate(keys):
        sel = g2 == gi
        nn = G[gk]["near"]
        faces_node[sel] = FG.label_faces(V2, F2[sel], nn, size, h, opt["thin"])
    hard = FG.hard_edges(V2, F2, g2, {gi: G[gk]["near"] for gi, gk in enumerate(keys)}, h)
    # 5: texture layout and bake
    lay = FG.layout(V2, F2, hard, opt["px"])
    near_by_gi = {gi: G[gk]["near"] for gi, gk in enumerate(keys)}
    tex = dict(model["tex"], base_factor=model["mat"]["base_factor"])
    color, emis, info = FG.bake(lay, g2, near_by_gi, tex, opt, size, h)
    if emis is not None and opt["glow_px"] < opt["px"]:
        emis = np.asarray(Image.fromarray(emis).resize((opt["glow_px"], opt["glow_px"]), Image.LANCZOS))
    # 6: write, part by part
    out_nodes, node_tris = [], {}
    for name in dict.fromkeys(names):
        sel = faces_node[lay["src_face"]] == name
        fsel = lay["F"][sel]
        if len(fsel) == 0:
            log(f"  WARNING: part {name} has no triangles in the far model")
            continue
        used = np.unique(fsel); remap = -np.ones(len(lay["V"]), np.int64); remap[used] = np.arange(len(used))
        M = next(p["M"] for p in parts if p["name"] == name)
        out_nodes.append((name, M, lay["V"][used], lay["N"][used], lay["UV"][used], remap[fsel]))
        node_tris[name] = int(len(fsel))
    kb = write_glb(dst, model, out_nodes, color, emis, opt["jpeg"]) / 1024
    px_list = [color.shape[0]] + ([emis.shape[0]] if emis is not None else [])
    mem = sum(p * p * 4 * 1.33 for p in px_list) / 2 ** 20
    near_px = [t.shape[0] for t in model["tex"].values() if t is not None]
    near_mem = sum(p * p * 4 * 1.33 for p in near_px) / 2 ** 20
    stats = dict(far_triangles=int(len(lay["F"])), far_node_triangles=node_tris, far_kb=round(kb),
                 far_texture_px=dict(color=int(color.shape[0]), **({"glow": int(emis.shape[0])} if emis is not None else {})),
                 far_gpu_mb=round(mem, 2), near_triangles=int(sum(len(p["F"]) for p in parts)),
                 near_node_triangles={n: int(sum(len(p["F"]) for p in parts if p["name"] == n)) for n in dict.fromkeys(names)},
                 near_kb=round(os.path.getsize(src) / 1024), near_texture_px=near_px, near_gpu_mb=round(near_mem, 2),
                 seconds=round(time.time() - t_start), bake=info)
    log(f"  far: {stats['far_triangles']} triangles {node_tris}, {stats['far_kb']} KB, maps {px_list} px, "
        f"{mem:.2f} MB of graphics memory (near {near_mem:.1f} MB), {stats['seconds']} s")
    return stats


# ---------------------------------------------------------------- picks, manifest, main

def resolve(pick):
    col, mid = pick.split(":", 1)
    col, _, sub = col.partition("/")
    mdir = os.path.join(REPO, "collections", col, "models", sub) if sub else os.path.join(REPO, "collections", col, "models")
    man = os.path.join(mdir, "manifest.json")
    m = next(x for x in json.load(open(man)) if x["id"] == mid)
    return mdir, man, m


def save_manifest(man, mid, fields):
    lockf = LOCK if os.path.isdir(os.path.dirname(LOCK)) else os.path.join(tempfile.gettempdir(), "lod-manifest.lock")
    with open(lockf, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        items = json.load(open(man))
        for it in items:
            if it["id"] == mid:
                it.update(fields)
        tmp = man + ".tmp"; json.dump(items, open(tmp, "w"), indent=1); os.replace(tmp, man)


def main():
    ap = argparse.ArgumentParser(description="Make the distance version of game models.")
    ap.add_argument("picks", nargs="+")
    ap.add_argument("--out", help="write far/<id>.glb and <id>.far.json here instead of into the repo")
    ap.add_argument("--measure", action="store_true", help="also work out far_use_below (renders; takes a minute)")
    for k, v in DEFAULTS.items():
        ap.add_argument("--" + k.replace("_", "-"), type=type(v), default=None)
    a = ap.parse_args()
    for pick in a.picks:
        mdir, man, m = resolve(pick)
        opt = dict(DEFAULTS); opt.update(SETTINGS.get(m["id"], {}))
        opt.update({k: getattr(a, k) for k in DEFAULTS if getattr(a, k) is not None})
        src = os.path.join(mdir, m["file"])
        root = a.out or mdir
        dst = os.path.join(root, "far", m["id"] + ".glb")
        log(f"{m['id']}:")
        st = make_far(src, dst, opt)
        fields = dict(far_file=f"far/{m['id']}.glb", far_triangles=st["far_triangles"], far_kb=st["far_kb"],
                      far_texture_px=st["far_texture_px"])
        if a.measure:
            import measure_far
            fields["far_use_below"] = measure_far.measure(src, dst, m)
        if a.out:
            json.dump(dict(id=m["id"], **fields, details=st), open(os.path.join(a.out, m["id"] + ".far.json"), "w"), indent=1)
        else:
            save_manifest(man, m["id"], fields)
        log(f"  wrote {dst}")


if __name__ == "__main__":
    main()
