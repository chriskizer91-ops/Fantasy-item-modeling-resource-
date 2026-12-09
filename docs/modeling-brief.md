# Brief for the modeling helper

Copy this, fill in the parts in angle brackets, and give it to a helper running Opus 5.5 at high or extra-high effort.
This is the brief that made the R1 Highland Claymore and the 02 Peat-Cutter's Hook Knife. Batch 2 (spear, glaive, axe,
staff) used it with one helper per weapon working at the same time; the extra rules for that are at the end.

---

You are the modeling helper for Christopher's open-source repo at /home/claude/fantasy-item-modeling-resource-. He
doesn't code. Turn <N> of his painted pictures into 3D game models with the method this repo already uses. Do NOT git
commit or push; the coordinator reviews and commits. Do not write to any other repo (the clone of
the-cast-of-five-on-thariea- is read-only; use only its lib/three for rendering).

READ FIRST: CLAUDE.md, docs/technique.md, tools/fantasy_weapons_02/README.md and its item scripts (and those in
tools/fantasy_weapons_01/),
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

FOR LIVE EFFECTS: in each GLB keep the blade as its own node "blade" (the striking part: a spear's head, an axe's head,
a staff's crown), everything else "hilt", a hanging charm "charm" with its origin where it hangs. Origin at the middle of the grip; blade up +Y; flat of the blade facing +Z; cutting edge
toward +X. In the manifest record blade_base, tip, blade_length_m, blade_half_width_base_m and grip_point, and for a
curved blade blade_curve_m and blade_curve_length_m.

WHERE THINGS GO: scripts in tools/<batch>/ (copy tools/fantasy_weapons_04 and change the paths at the top of kit.py,
cutout.py, make_manifest.py, make_sheet.py, phone_picture.py and check.py), one script per item saying in plain words
how its picture was read. Output to collections/<collection>/models/: the GLBs, manifest.json (every size marked
proposal), cutouts/, a proof sheet (his picture beside the model from the same angle, then front, side, back, end-on,
three-quarter, with the numbers). Scratch and sculpts in /home/claude/work/<batch>/ only. Write the REPORT.md text (what
was made, a numbers table, how each picture was read, an honest "what still doesn't match" list, timing) into your final
message, because helpers can't write that file.

CHECK YOUR WORK: look at the sheet at full size yourself; each model must plainly read as his picture from his angle and
from the other sides; see-through parts open; GLBs load in three.js with the named parts; sculpts 1 to 3 million
triangles.

CHECK THE THREE LOOKS (Plain, Shadow, Fate): after make_manifest.py, build a viewer with only your item in your scratch
folder (tools/effects/build_effects_viewer.py), shoot Plain at 1 s, Shadow at 2.5 s, Fate at 2.5 s (charging) and at
2.9 s (release) with tools/effects/shoot.py, and read the four pictures. No page errors; the whole weapon in frame on a
phone, opening on his painted side; the smoke, arcs, sparks and ring on the "blade" part only; a charm hanging straight
down and clear of the weapon. Fix your blade points, charm pivot and parts if not. Don't edit the effects code or the
viewer builder: describe any change they need.

FINAL MESSAGE: the paths made; per item sculpt and game triangles, KB, size, blade points; the three weakest points;
anything you couldn't do; then the REPORT.md text.

---

## Extra rules when several helpers work at once (one weapon each)

The coordinator sets up the batch folder first (a copy of `tools/fantasy_weapons_04/`, whose manifest step adds to the
manifest under a lock) and gives each helper these rules:

- Write exactly one new file in the batch folder: your item script. Don't edit the shared files (`kit.py`, `lib17.py`,
  `cutout.py`, `render.py`, `make_manifest.py`, `make_sheet.py`, `check.py`, `montage.py`, `phone_picture.py`). A new or
  changed function goes inside your item script. If a shared file has a real bug, work round it and report it.
- Your scratch folder is `/home/claude/work/<batch>/<your id>/`; your proof sheet and effects strip go there.
- Into `collections/<collection>/models/` write only `<id>.glb` and `cutouts/<id>.png`; you may run
  `make_manifest.py`. The coordinator writes the shared sheet, `REPORT.md`, the effects viewer, the catalog and the docs.
- Four cores and 15 GB are shared: one build at a time, nothing left running in the background. With more than four
  helpers, every run of an item script goes through a lock, so only one sculpt is in memory at a time:
  `flock /home/claude/work/<batch>/build.lock python3 item<...>.py` (six helpers built the knives this way).

For the knives (`tools/fantasy_weapons_04/`) the known traps were written
into the brief (colours before relief, check a thinned blade, paint round parts from inside the outline, thick shapes
cut from the outline, the `.jpg` cutout traps). The list is in `docs/technique.md`; give it to every helper. In the
brief, describe each part as you read it, but say that the picture wins where your reading is wrong: in the knives
round the helpers corrected the coordinator's reading on four of six knives.

## Extra rules for a faceted (low-poly style) picture

Add these to the brief for his faceted designs (batch 5, `tools/fantasy_weapons_05/`).

- Read `docs/technique.md`, "What the faceted weapons taught", and the batch 5 item scripts: the hammer for blocks and
  cut stones, the sickle for traced crystal facets, the cleaver for a faceted blade, the greatsword for parts raised
  from an outline.
- Facets are real shape, not paint: flat planes, crisp edges, from every side and in more than one light. Decide the
  faces first; make the game model and the sculpt from the same faces; split the game model's corners along the
  facet edges. The sculpt is still 1 to 3 million triangles.
- Use every view in the picture. Never edit his file: cut the views out of a copy. Save the one view the model is
  matched to, background painted black, as `/home/claude/work/<batch>/<id>/sheet-picture.png`.
- Make your own mask when the background isn't black.
- `blade` is the business end the effects run along (a hammer's whole head, a sickle's crescent).
- Glow only where the picture shows a part lit from inside, and keep it modest.
- Report every depth the picture doesn't show as a proposal, and the grip's width and depth at the proposed size.

## Extra rules for an object that is not flat (lanterns and other props)

Add these to the brief for a prop (`tools/props_01/`). The full brief the three lantern helpers had is the model.

- Read `docs/technique.md`, "What the lanterns taught", and the three lantern scripts: the Faire Lantern for a round
  body and for packing the texture, the Foxfire Lantern for a many-sided body, linked rings and a bracket.
- Work out the real shape first and write it at the top of the script: how many sides (counted from the panes), the
  angle the picture looks from at each level, the radius at each height. The coordinator's reading is a guess; the
  picture wins, and the hand-back says where they differ.
- Build it all the way round. Paint hidden sides from seen sides turned round the middle by whole panels. All lit
  panes copy the front pane.
- Nodes: `body`, `glow` (lit glass or paper, with the glow map), `charm` (only what hangs loose), `mount` (only a
  fixed bracket). Up is +Y, his side faces +Z. Origin: the middle of the base for a thing that stands, the hang point
  for a thing that hangs.
- Save in the numbers: `catalog_id`, `kind`, `group_label: "Props"`, `origin`, `size_note`, `base_point`, `top_point`,
  `hang_point`, `glow_center`, `glow_radius_m`, `glow_color`, `glow_note`, `sides`, `view_elevation_deg`, `pic_view`.
- Game model 8,000 to 15,000 triangles, GLB under about 1.3 MB (up to about 1.6 MB if a 2048 px colour map is what
  keeps the paint sharp). Paint at one texture pixel per picture pixel or better.
- Check every pane face-on, the back, above and below, and once with the glow dimmed in a side light.
- Run the tools with `python3 -I -B`, and item scripts through the batch's lock.

## For the coordinator: describing a picture

Say what each part is and how thick it should be, but let the helper choose how to build it. In batch 2 the brief told
the staff's helper to build the crown from round tubes; that was wrong for a thick ring and cost a second round. When a
model comes back, put his picture and the model side by side at the same angle and send it back with what differs.

## For the coordinator: a weapon described in words (no picture)

The brief for a described weapon is the usual one with three changes: the source is the item's section of
`descriptions.md`; shapes come from its numbers and colours from its colour codes by rules, on every side; the check
is a line-by-line list of the description's numbers against the measured model. Ask the helper to list every place
the description could not be built as written and every choice it had to make, then rewrite the description to match
what was built. Before sending a description, run the checks in `docs/technique.md` ("What the words-only experiment
taught"). Ask for the surface finish as carefully as for the shape, or the model comes back correct and plain.
