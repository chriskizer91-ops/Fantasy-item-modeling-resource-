"""Walking: what every building needs so a camera can walk through it.

Christopher's rule (Dec 8, 2026): a building made here can be walked through like a camera's point of view:
turn it from outside, then go in and look round. This file is where that is built in.

walk_block(entry) reads a building's manifest entry (its door, its inside floor, its bounds) and returns the
"walk" entry that make_manifest.py saves with it:
    eye_height_m, body_radius_m     how tall the camera stands and how wide the walker is
    step_up_m                       the tallest step it climbs without stopping
    speed_m_s                       walking pace
    start_outside, start_inside     two spots to stand: feet position and a point to look at
    pass_through                    (optional, given in EXTRA) node names the walker goes straight through:
                                    bead strings, cloth door flaps. Make such a thing its own node.
The viewer (viewer_template.html) and any game can use the same numbers. Walls are not listed here: the walker
bumps into the model's own triangles, so the doorway must be a real opening and the floor, the step and the
ground real surfaces. These follow the building conventions: the door wall faces +Z, the door is its own node
"door" with its origin on the hinge, and the manifest has door.opening_m and inside.floor_rect_m.

Every number is a PROPOSAL for Christopher to confirm. A building can override any of them by giving its own
"walk" values in make_manifest.py's EXTRA.
"""

EYE, RADIUS, STEP_UP, SPEED = 1.6, 0.25, 0.45, 1.4


def walk_block(d, override=None):
    door, ins, b = d["door"], d["inside"], d["bounds_m"]
    ox = door["opening_m"]["x"]; cx = (ox[0] + ox[1]) / 2          # the middle of the doorway
    front = d["walls_m"]["depth"] / 2                              # the door wall's outside face (it faces +Z)
    r = ins["floor_rect_m"]; fy = r["y"]
    out_z = min(front + 1.8, b[1][2] - 0.8)                        # a couple of steps back on the path, on the ground patch
    # inside: the middle of the room, moved off the line of the doorway so the open door is not in your face
    mid_x, mid_z = (r["x"][0] + r["x"][1]) / 2, (r["z"][0] + r["z"][1]) / 2
    in_x = mid_x - 0.3 if cx >= mid_x else mid_x + 0.3
    far_x = r["x"][1] if (r["x"][1] - in_x) >= (in_x - r["x"][0]) else r["x"][0]     # look down the longer stretch of the room
    w = dict(
        eye_height_m=EYE, body_radius_m=RADIUS, step_up_m=STEP_UP, speed_m_s=SPEED,
        start_outside=dict(position_m=[round(cx, 3), 0.0, round(out_z, 3)], look_at_m=[round(cx, 3), 1.3, round(front, 3)]),
        start_inside=dict(position_m=[round(in_x, 3), fy, round(mid_z, 3)], look_at_m=[round(far_x, 3), fy + 1.0, round(mid_z, 3)]),
        note="Feet positions and look-at points in the model's metres. The walker collides with the model's own "
             "triangles (the door in its own turning frame); walking into the shut door pushes it open.")
    for k, v in (override or {}).items():
        w[k] = v
    return w
