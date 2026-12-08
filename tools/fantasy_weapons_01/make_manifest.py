"""Write collections/fantasy-weapons/models/manifest.json from the numbers each item script saved.

Run after the item scripts:  python3 make_manifest.py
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
import json, os, glob, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib17 as L

REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, "collections", "fantasy-weapons", "models")
STATS = "/home/claude/work/fw01"

EXTRA = {
    "r1-the-highland-claymore": dict(
        catalog_id="R1", owner=None, kind="two-hand sword (claymore)", group_label="Blades",
        origin="middle of the grip, between the hands (the grip point, 0,0,0); blade points up (+Y); the flat of the "
               "blade faces +Z (his painted side); the two edges face +X and -X",
        size_note="140 cm from the point to the pommel (proposal): a 97 cm blade, a 24 cm grip, quillons 42 cm across. "
                  "blade_base is the top of the leather rain guard; the langets run 8 cm further up the blade."),
    "02-peat-cutters-hook-knife": dict(
        catalog_id="02", owner="Io", kind="hook knife", group_label="Blades",
        origin="middle of the grip (the grip point, 0,0,0); blade points up (+Y); the flat of the blade faces +Z/-Z; "
               "the hook curls over toward +X, so its cutting edge (inside of the curve) faces +X. His painted side "
               "faces -Z: seen from behind (looking toward +Z) it is his picture.",
        size_note="26 cm from the top of the blade's curve to the end of the pommel cap, without the charm (proposal). "
                  "The chain and lantern reach 8 cm from where they hang. The charm node's own origin is the top of the "
                  "chain (charm_pivot), so it can swing; as painted it hangs out sideways (charm_rest_direction), "
                  "because the picture shows the knife lying flat."),
}


def main():
    items = []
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
                             emissive="1024 px JPEG q85 (lantern flame and glass)" if "charm" in nodes else None)
        items.append(d)
    json.dump(items, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(items), "items in manifest")


if __name__ == "__main__":
    main()
