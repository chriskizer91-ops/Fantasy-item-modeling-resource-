# Brief for the modeling helper

Copy this, fill in the parts in angle brackets, and give it to a helper running Opus 5.5 at high or extra-high effort.
This is the brief that made the R1 Highland Claymore and the 02 Peat-Cutter's Hook Knife.

---

You are the modeling helper for Christopher's open-source repo at /home/claude/fantasy-item-modeling-resource-. He
doesn't code. Turn <N> of his painted pictures into 3D game models with the method this repo already uses. Do NOT git
commit or push; the coordinator reviews and commits. Do not write to any other repo (the clone of
the-cast-of-five-on-thariea- is read-only; use only its lib/three for rendering).

READ FIRST: CLAUDE.md, docs/technique.md, tools/fantasy_weapons_01/README.md and its item scripts,
collections/fantasy-weapons/models/REPORT.md and collections/ritual-items/models/REPORT.md (especially the "what still
doesn't match" lists).

THE ITEMS (his pictures; never edit them, work on copies):
<For each: id and name, the art path and its pixel size, a plain description of every part as painted (blade shape and
edges, guard, grip, pommel, anything hanging or see-through that must stay open, anything that glows), and the proposed
size, marked as a proposal.>

HIS STANDING RULES: every model starts as a highly detailed sculpt of 1 to 3 million triangles, baked onto a much
lighter game model (about 5,000 to 9,000 triangles for a blade). Paint from his picture (hidden sides copy a seen stretch
of the same part, blended). Raise fine relief from the picture's own light and dark. Colour 1024 px JPEG q85, normal map
1024 px JPEG q80, a glow map only where something glows. Real-world metres.

FOR LIVE EFFECTS: in each GLB keep the blade as its own node "blade", everything else "hilt", a hanging charm "charm"
with its origin where it hangs. Origin at the middle of the grip; blade up +Y; flat of the blade facing +Z; cutting edge
toward +X. In the manifest record blade_base, tip, blade_length_m, blade_half_width_base_m and grip_point, and for a
curved blade blade_curve_m and blade_curve_length_m.

WHERE THINGS GO: scripts in tools/<batch>/ (copy tools/fantasy_weapons_01 and change the paths at the top of kit.py,
cutout.py, make_manifest.py, make_sheet.py, phone_picture.py and check.py), one script per item saying in plain words
how its picture was read. Output to collections/<collection>/models/: the GLBs, manifest.json (every size marked
proposal), cutouts/, a proof sheet (his picture beside the model from the same angle, then front, side, back, end-on,
three-quarter, with the numbers). Scratch and sculpts in /home/claude/work/<batch>/ only. Write the REPORT.md text (what
was made, a numbers table, how each picture was read, an honest "what still doesn't match" list, timing) into your final
message, because helpers can't write that file.

CHECK YOUR WORK: look at the sheet at full size yourself; each model must plainly read as his picture from his angle and
from the other sides; see-through parts open; GLBs load in three.js with the named parts; sculpts 1 to 3 million
triangles.

FINAL MESSAGE: the paths made; per item sculpt and game triangles, KB, size, blade points; the three weakest points;
anything you couldn't do; then the REPORT.md text.

---

## When the item is a building

Start from `tools/ruins_01/` instead of the weapons folder, and read "For buildings" in `docs/technique.md`. Add to the
brief:

- The pictures: the main outside painting, the reference pack in `art/refs/<building>/` (four outside views, four
  inside walls, the empty room), and that the background is dark purple, not black.
- The parts: named nodes `house`, `roof`, `door` (origin on the hinge, the doorway a real opening), `props`, `ground`;
  origin at the middle of the floor plan at ground level, the door wall facing +Z.
- It must be walkable: floor, step and ground as real surfaces, nothing standing in the door opening, and
  `shoot_viewer.py` ending with WALK CHECK PASSED.
- The check: the helper renders the model from the four corners and both ends as well as straight-on, and looks for
  smeared or wrong-coloured paint on the surfaces no picture sees (thatch ends, wall tops, the sides of thin sheets).
  The first building needed a second pass for exactly that.
