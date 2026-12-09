"""Write collections/altar-pieces-and-places/models/manifest.json from the numbers each building
script saved (in /home/claude/work/ruins01/<id>.json).

Run after the building scripts:  python3 make_manifest.py
Every size, origin and point here is a PROPOSAL for Christopher to confirm.

Fields (one entry per building):
  id, catalog_ids, name, file          which pictures it was made from and the GLB's file name
  sculpt_triangles, triangles, kb      the detailed sculpt, the game model, the GLB's size
  nodes                                the named parts (house, roof, door, props, ground): triangles, and
                                       the door's own origin (its hinge)
  size_m, bounds_m                     the whole model (house, garden wall and ground patch), in metres
  walls_m                              the house itself: length, depth, wall thickness, eaves, ridge, chimney
  origin                               in words
  door                                 hinge point and swing axis, which way it opens, the opening
  inside                               floor rectangle (at the floor's height) and the clear height
  window_glow_point_m                  where a light for the glowing window could go
  walk                                 what a camera needs to walk through it: eye height, the walker's width,
                                       the tallest step it climbs, and a spot to stand outside and inside (walk.py)
  textures, seconds
"""
import json, os, glob, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from walk import walk_block

REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, "collections", "altar-pieces-and-places", "models")
STATS = "/home/claude/work/ruins01"

EXTRA = {
    "u3-the-old-stone-house": dict(
        catalog_ids=["U3-out", "U3-in"], kind="ruin (house)", group="ruins",
        origin="centre of the house's floor plan at outside ground level (0,0,0); +Y up; the door wall faces +Z; "
               "the chimney gable is toward +X; the open timber gable toward -X",
        size_note="Set by the door: the door's planks are 1.9 m tall. Walls 5.8 m long, 3.25 m deep, 0.45 m thick; "
                  "eaves 2.43 m; ridge 3.88 m at the ends sagging to 3.76 m; chimney top 4.3 m; the floor inside "
                  "0.30 m above the outside ground. The whole model (with the garden wall and the ground patch) is "
                  "size_m."),
}


def glb_positions(path):
    """Every vertex of every primitive of each named node, in the model's frame (node offsets added)."""
    import pygltflib
    g = pygltflib.GLTF2().load(path); blob = g.binary_blob(); out = {}
    for nd_ in g.nodes:
        if nd_.mesh is None:
            continue
        Ps = []
        for pr in g.meshes[nd_.mesh].primitives:
            acc = g.accessors[pr.attributes.POSITION]; bv = g.bufferViews[acc.bufferView]
            off = bv.byteOffset + (acc.byteOffset or 0)
            Ps.append(np.frombuffer(blob[off:off + acc.count * 12], np.float32).reshape(-1, 3).astype(np.float64))
        out[nd_.name] = np.concatenate(Ps) + np.asarray(nd_.translation or [0, 0, 0], float)
    return out


def main():
    items = []
    for f in sorted(glob.glob(os.path.join(STATS, "*.json"))):
        d = json.load(open(f))
        if "id" not in d or "walls_m" not in d:
            continue
        d.update(EXTRA.get(d["id"], {}))
        d["proposal"] = True
        d.pop("cam34", None)
        nodes = glb_positions(os.path.join(OUT, d["file"]))
        V = np.concatenate(list(nodes.values()))
        d["bounds_m"] = [[round(float(x), 3) for x in V.min(0)], [round(float(x), 3) for x in V.max(0)]]
        d["size_m"] = [round(float(b - a), 3) for a, b in zip(*d["bounds_m"])]
        d["nodes"] = {k: dict(triangles=d.get("node_triangles", {}).get(k)) for k in nodes}
        d["nodes"]["door"]["origin_m"] = d["door"]["hinge_point_m"]
        d.pop("node_triangles", None)
        d["walk"] = walk_block(d, EXTRA.get(d["id"], {}).get("walk"))     # so the building can be walked through
        items.append(d)
    json.dump(items, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(items), "building(s) in manifest")


if __name__ == "__main__":
    main()
