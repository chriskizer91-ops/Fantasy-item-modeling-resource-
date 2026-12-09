"""Write collections/altar-pieces-and-places/models/props/manifest.json from the numbers each item script saved.

Run after the item scripts:  python3 make_manifest.py
Batch 4 adds its items to the manifest and leaves the earlier batches' entries alone.
An item that glows saves glow_note (what glows) in its numbers.
Every size and origin is a PROPOSAL for Christopher to confirm.

Fields are those of the ritual-items manifest, plus, for the live effects:
  nodes                    the named parts in the GLB ("blade", "hilt", "charm") with their triangles
  blade_base, tip          points in metres: where the bare blade starts and its point
  blade_length_m           straight distance from blade_base to tip
  blade_half_width_base_m  half the blade's width at blade_base
  grip_point               the middle of the grip (always 0,0,0)
  blade_curve_m            (hook knife) 16 points along the middle of the curved blade, base to tip
  charm_pivot, charm_rest_direction   (hook knife) where the charm hangs from, and which way it hangs as painted
"""
import json, os, glob, sys, fcntl
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib17 as L

REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, "collections", "altar-pieces-and-places", "models", "props")
STATS = "/home/claude/work/props01"

EXTRA = {}   # batch 4: each item script passes catalog_id, owner, kind, group_label, origin and size_note in extra=


def main():
    path = os.path.join(OUT, "manifest.json")
    lock = open(os.path.join(STATS, ".manifest.lock"), "w"); fcntl.flock(lock, fcntl.LOCK_EX)   # helpers may run this at the same time
    items = json.load(open(path)) if os.path.exists(path) else []     # keep the models of earlier batches
    new = []
    for f in sorted(glob.glob(os.path.join(STATS, "*.json"))):
        d = json.load(open(f))
        if "id" not in d:
            continue
        d.update(EXTRA.get(d["id"], {}))
        d["proposal"] = True
        d.pop("seconds", None)
        nodes = L.glb_world_positions(os.path.join(OUT, d["file"]))
        V = np.concatenate(list(nodes.values()))
        d["bounds_m"] = [[round(float(x), 4) for x in V.min(0)], [round(float(x), 4) for x in V.max(0)]]
        d["nodes"] = {k: dict(triangles=d.get("node_triangles", {}).get(k)) for k in nodes}
        if "pivots_m" in d:
            for k, p in d["pivots_m"].items():
                d["nodes"][k]["origin_m"] = p
        d.pop("node_triangles", None); d.pop("pivots_m", None)
        d["textures"] = dict(color="1024 px JPEG q85", normal="1024 px JPEG q80",
                             emissive=("1024 px JPEG q85 (" + d["glow_note"] + ")") if d.get("glow_note") else None)
        new.append(d)
    ids = {d["id"] for d in new}
    items = [m for m in items if m["id"] not in ids] + new
    tmp = path + ".tmp"; json.dump(items, open(tmp, "w"), indent=1); os.replace(tmp, path)
    print(len(items), "items in manifest")


if __name__ == "__main__":
    main()
