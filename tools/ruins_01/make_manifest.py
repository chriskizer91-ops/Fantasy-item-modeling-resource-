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
    "u1-the-broken-watchtower": dict(
        catalog_ids=["U1-out", "U1-in"], kind="ruin (tower)", group="ruins",
        origin="middle of the round floor plan at outside ground level in front of the door (0,0,0); +Y up; the "
               "door faces +Z; the breach (the fallen part of the wall) is toward -X/+Z, to the left of the door "
               "when you face it",
        size_note="Set by the room, not the door (Christopher, Dec 9 2026: rooms should feel bigger from now on). "
                  "The tower keeps the shape and proportions of his outside pictures and is scaled so the round "
                  "ground-floor room is 5.0 m across inside, with the wall 0.7 m thick at door height: 6.4 m across "
                  "outside there, 6.9 m at the foot, 5.6 m at the top, and 16.1 m to the highest stub of the broken "
                  "top (the pictures give 16 m at this width, not the 21 to 23 m first guessed). The floor inside is "
                  "0.6 m above the outside ground, up three steps. The door is made person-sized rather than as "
                  "big as it would come out at this scale: an opening 1.2 m wide and 2.56 m to the top of its "
                  "arch, two leaves 2.15 m tall at the hinges. The stair: treads 1.1 m wide at the foot and 1.0 m "
                  "at its broken end (the wall leans in as it rises), 0.185 m risers, 46 treads up to a broken end "
                  "9.1 m above the ground. The whole model (with the mound and the trees) is size_m.",
        # the outside starting spot stands back on the path (5 m from the door wall, not 1.8 m) so the door's arch
        # and columns frame the door in the walking view; it looks a little up at the door
        walk=dict(start_outside=dict(position_m=[0.0, 0.0, 6.8], look_at_m=[0.0, 2.3, 3.2])),
    ),
    "u4-the-castle-gatehouse": dict(
        catalog_ids=["U4-out"], kind="ruin (gatehouse)", group="ruins",
        origin="the middle of the gate passage's floor plan at ground level (0,0,0); +Y up; the front (the crest and the "
               "banner) faces +Z; the banner tower is toward -X, on your left as you face the front from outside",
        size_note="Set by the gate passage (Christopher, Dec 9 2026: rooms roomier than drawn, doorways person-sized): "
                  "the passage is 4.0 m wide between its walls, a gate a cart could use, and that sets the scale of his "
                  "FRONT and REAR views (the front arch's clear opening, 4.0 m above its capitals). Everything else keeps "
                  "his drawn shape at that scale: the banner tower 4.1 m across (4.7 m over its top ring) with merlons "
                  "about 10.2 m up, the broken tower 3.7 m across (4.3 m) with its highest stub 10.3 m up; the front arch "
                  "springs at 2.85 m and its crown is 5.62 m up; the clustered columns at its foot leave 3.2 m to walk "
                  "through; the rear arch is 3.0 m wide and 4.75 m high. The gate block sits between the towers and is "
                  "no deeper than they are, as his pictures draw it: the passage is 3.8 m long from the front face to "
                  "the rear face (the banner tower's round front stands 0.15 m forward of the arch's face, the broken "
                  "tower's is level with it, and both flared bases stand out further). The portcullis is stuck where "
                  "his picture has it, its spike tips 2.86 m above the paving. The pictures make the towers smaller and "
                  "lower than first guessed (5 to 6 m across, 11 m tall). The built part with the two wall stubs is "
                  "walls_m.length wide; the whole model (with the grassy base and the road) is size_m.",
        # the outside starting spot stands on the road 6 m in front of the arch (not 4 to 5 m): from there the whole
        # arch, the portcullis and the crest are in view on a phone held upright (the towers' feet show when it is
        # held sideways; upright, no spot on the road shows both feet and the crest at once); inside, the middle
        # of the passage looking down it toward the rear arch. No door, so the note says so.
        walk=dict(start_outside=dict(position_m=[0.0, 0.0, 7.9], look_at_m=[0.0, 3.4, 1.9]),
                  start_inside=dict(position_m=[0.0, 0.0, 0.0], look_at_m=[0.0, 1.9, -6.0]),
                  note="Feet positions and look-at points in the model's metres. The walker collides with the model's "
                       "own triangles. There is no door: walk along the road, in under the portcullis (its spikes are "
                       "2.86 m up), through the passage and out of the rear arch onto the ground behind."),
    ),
    "n3-the-herders-round-tent": dict(
        catalog_ids=["N3-out", "N3-in"], kind="tent (round)", group="tents",
        origin="middle of the round floor plan at the outside ground (0,0,0); +Y up; the door faces +Z; the door leaf is "
               "hinged on the -X side (on your left as you face the door from outside) and swings into the room",
        size_note="Set by the room, not the door (Christopher, Dec 9 2026: rooms roomier than drawn, doorways person-sized). "
                  "The tent keeps the shape of his FRONT view, scaled so the round room is 6.0 m across inside at the floor "
                  "(84.5 pixels a metre). The felt wall and roof are 0.14 m thick; the wall leans in a little as he draws "
                  "it, so the room is 5.3 m across at the wall's top, 2.49 m up. Outside the felt is 6.3 m across at its "
                  "foot (6.5 m over the bottom roll). The domed roof rises to the brass collar of the crown ring at 3.81 m; "
                  "the stove pipe's pointed cap is 4.70 m up. At this scale his door opening is 1.47 m wide and 2.15 m "
                  "tall. The plank floor is 0.10 m above the ground, the threshold 0.12 m. Eleven guy ropes run from brass "
                  "rings 2.12 m up to pegs 3.95 m from the middle, none within 30 degrees of the door. The ground patch is "
                  "12 m across (size_m).",
        # the outside starting spot stands on the ground patch 2.5 m in front of the door, past the mat (not 1.8 m),
        # so the whole door, its frame and the ram's horns are in view on a phone held upright
        walk=dict(start_outside=dict(position_m=[0.0, 0.0, 5.6], look_at_m=[0.0, 1.8, 3.0])),
    ),
    "n2-the-fortune-tent": dict(
        catalog_ids=["N2-out", "N2-in"], kind="tent (round, pointed)", group="tents",
        origin="middle of the round floor plan at ground level (0,0,0); +Y up; the doorway faces +Z. There is no door "
               "leaf: the doorway is an open gap between tied-back curtains, with strings of glass beads and little bells "
               "hanging in it (their own node, 'beads', which the walker goes through and a game can sway)",
        size_note="Set by the room, not the door (Christopher, Dec 9 2026: rooms roomier than drawn, doorways person-sized). "
                  "The tent keeps the shape of his four outside views, scaled so the round room is 6.0 m across inside at "
                  "the floor (87.7 pixels a metre). The cloth wall and the roof are 0.08 m thick. The wall leans outward "
                  "toward the ground as he draws it: 6.2 m across at its foot outside, 4.9 m across inside where it meets "
                  "the ceiling, 2.48 m up. The valance hangs from the eaves at 2.52 m. The cone roof rises to the gold cap "
                  "at 3.84 m; the moth's wing tips are 4.7 m up. Inside, the ceiling rises to the brass crown ring at "
                  "3.67 m. The doorway is 1.96 m wide at the floor and 2.24 m tall under its rod; the curtains are tied "
                  "back so at least 1.04 m is clear from the floor up to 2.0 m. The stone floor is 0.05 m above the "
                  "ground. The round fringed carpet the tent stands on is 8.0 m across (8.25 m over its fringe); nine "
                  "guy ropes run from the post tops to brass pegs on the carpet 3.75 m from the middle, none within 60 "
                  "degrees of the door. The plain ground round the carpet (17 m across) is there so the walker has "
                  "ground under its feet on the way in.",
        # the outside starting spot stands 4.5 m in front of the doorway, on the plain ground past the carpet's fringe,
        # so the whole doorway, both crook lanterns and the valance over the door are in view on a phone held upright
        walk=dict(pass_through=["beads"],
                  start_outside=dict(position_m=[0.0, 0.0, 7.6], look_at_m=[0.0, 1.75, 3.0]),
                  start_inside=dict(position_m=[0.3, 0.05, -0.4], look_at_m=[0.0, 1.35, -3.0]),
                  note="Feet positions and look-at points in the model's metres. The walker collides with the model's "
                       "own triangles. There is no door: walk across the carpet, between the crook lanterns and through "
                       "the bead strings into the room."),
    ),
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
        if "door" in d["nodes"]:                                            # an open gateway has no door node
            d["nodes"]["door"]["origin_m"] = d["door"]["hinge_point_m"]
        for k, o in d.pop("node_origins_m", {}).items():                    # other moving parts' own origins
            if k in d["nodes"]:                                             # (the gatehouse's portcullis and banner)
                d["nodes"][k]["origin_m"] = o
        if "door_2" in d["nodes"] and "second_leaf" in d["door"]:          # a double door: the second leaf's hinge
            d["nodes"]["door_2"]["origin_m"] = d["door"]["second_leaf"]["hinge_point_m"]
        d.pop("node_triangles", None)
        d["walk"] = walk_block(d, EXTRA.get(d["id"], {}).get("walk"))     # so the building can be walked through
        items.append(d)
    json.dump(items, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(items), "building(s) in manifest")


if __name__ == "__main__":
    main()
