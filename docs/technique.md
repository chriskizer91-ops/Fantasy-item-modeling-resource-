# The technique: from his painted picture to a game model

This is the method used for items 01 to 17 (Dec 7, 2026). The scripts are in `tools/items_01_17/`, and the full report,
with the numbers for every item, is `collections/ritual-items/models/REPORT.md`.

## The five steps

1. **Cut it out.** The black background is removed. Big openings, like the middle of a ring, stay open. Glows (candle
   flames) fade softly instead of leaving a dark ring.
2. **Sculpt it in fine detail.** The item is split into its real parts: blade, guard, grip, leaf, candle, rope. Each part
   gets its true shape: a flat wedge for a blade, a round turned shape for a grip, a curved shell for a leaf, a cord for a
   rope. Widths are read from the picture row by row. Sculpts are 1.2 to 3.7 million triangles.
3. **Paint it from the picture.** Every point the picture can see takes its colour from the picture. Hidden sides copy a
   seen stretch of the same part, blended across the seams. Fine relief (bark, wraps, engraving, leaf veins) is raised
   from the picture's own light and dark.
4. **Make the game model.** Each part is thinned to a small mesh: about 2,500 to 7,600 triangles, 12,000 for a busy altar
   group. The sculpt's colour and fine surface are baked into a 1024 px colour picture and a "normal map" (the surface
   detail picture).
5. **Save and check.** A GLB file, a proof sheet (his picture beside the model from the same angle, then front, side,
   back, top, three-quarter, and end-on for blades) and a one-file phone viewer.

## What was learned

- **Pictures that model best** are side-on, with the whole item in frame. A three-quarter painting gets treated as
  straight-on, so an end face painted at an angle comes out as a bevel. An extra edge-on picture shows the real thickness.
- **The viewing angle of a loop** (ring, bangle, candle top) can be read from the ellipse of its opening, to within
  about 1.5 px.
- **File size:** colour as JPEG quality 85; normal map as JPEG quality 80 at 1024 px for blades, 512 px for small worn
  pieces. That gives 0.4 to 0.9 MB per item. Seventeen items made a 15 MB viewer.
- **Sculpt size test:** sculpts of 2+ million, 300,000 and 100,000 triangles baked onto the same game model. From the
  picture's angle they look almost the same. Close up and lit from the side, 300k is slightly softer and 100k visibly
  loses engraving and leaf veins. Untested idea: bake colour straight from the picture and use the sculpt only for
  surface detail; then 300k would likely match. His rule stays a million or more.
- **Where the time goes:** reading the picture (the parts, the angle, the hidden sides, checking), not computing. Each
  item took 2 to 18 minutes of the helper's work and 8 to 17 seconds of computer time.
- **Weakest of the first 17:** the Eel-Skin Cord's braid, the Hoarfrost Bell's icicles and the Briar Crowns' weave.
  Fine braids, icicles and woven thorns need more care than blades and turned shapes.

## For the Fantasy Weapons

- Blades, spears and axes reuse the knife and scythe scripts: a wedge blade plus turned grips and shaped plates.
- The six Bog Oak Knife variants (B1 to B6) share its exact shape: reuse `item01_bog_oak_knife.py` and repaint from each new picture.
- Glows (magic edges, lantern flames, the eclipse on Sealed Fate) go in a glow map, like the candle flames.
- See-through parts (the Hollow Star's window, the Fifth Gate's keyholes, the Amberwake ring) are holes in the blade's
  outline, the way the ring's middle stays open.
- Long weapons (spears, glaives, the scythe) need their real length set first, against a person about 1.7 m tall.

## For buildings

The first building is the Old Stone House (Dec 8, 2026). The scripts are in `tools/ruins_01/`; its report is
`collections/altar-pieces-and-places/models/REPORT.md`.

- **Which pictures.** A building needs its reference pack: the four straight-on outside views, the four inside walls
  and the empty room. Each flat wall is painted from its own straight-on view, so a plain box of a building is the
  easiest kind. The views are not drawn to one scale; each gets its own ruler, set by the wall ends, the ground and the
  eaves.
- **Size.** Set from the door (about 1.9 m of planks), then everything else is measured against it.
- **Parts.** The GLB keeps five named parts: `house` (walls, chimney, fireplace, floor), `roof`, `door` (its own part,
  with its origin on the hinge), `props` and `ground`. The origin is the middle of the floor plan at ground level, up is
  +Y and the door wall faces +Z.
- **Budget (a proposal).** A sculpt of a million triangles or more, a game model of about 15,000 to 40,000 triangles,
  and 2048 px pictures for colour and surface detail, one set for the outside and one for the inside.
- **Where the outside and inside pictures disagree** (they are made separately), the outside decides the shape and the
  inside wall is painted to fit, and the report says so.
- **Walking is built in.** Every building can be turned from outside and walked through from a camera's point of
  view. The walker bumps into the model's own triangles, so nothing is set up by hand for each building, but the model
  must be made for it: the doorway a real opening, the door its own part, and the floor, the step and the ground real
  surfaces. `walk.py` works out the eye height, the walker's width and a starting spot outside and inside from the
  door and the floor, and saves them in the manifest's `walk` entry for the viewer and for games.
  `shoot_viewer.py` then walks the route at phone size (up the path, through the door, round the room) and must end
  with WALK CHECK PASSED.
- **Soft things you walk through** (bead strings, cloth door flaps): make each its own node and name it in the
  manifest's `walk.pass_through` (a list of node names, given in `make_manifest.py`'s EXTRA). The walker ignores
  those nodes; everything else still stops it.
- **What the first building taught.** The straight-on views can match while the corners don't: the surfaces no picture
  sees (thatch ends, the sides of thin sheets, wall tops, the far side of a barrel) picked up background, pale
  highlights and stretched paint. The first pass needed a second for exactly that. So check a building from its four
  corners and both ends, not only from his pictures' sides, and paint each material only from a copy of the picture
  that holds that material alone (straw from straw, roses from roses).
- **Round buildings** (the Broken Watchtower, Dec 9, 2026; `tools/ruins_01/u1_broken_watchtower.py` and the
  round-wall functions at the end of `bld.py`). Each of the four straight-on views paints the quarter of the wall
  facing it, blended where two quarters meet; the carved bands pin the heights so the stone courses run level all the
  way round. A stair that can be climbed (steps about 0.185 m, treads 1 m wide) rises far more slowly than a painted
  one, so less of it shows through a broken wall than in the picture; say so in the report.
- **Rooms roomier than drawn.** His pictures draw rooms small against the door. From Dec 9 a building keeps the shape
  of his outside pictures but is sized so the room has space for furniture, and the door is made person-sized instead
  of taking the building's size from the door. The size stays a proposal until he confirms it.
- **What the tower's first pass taught.** Check the feature the painting is about first (there, the broken-open
  side), the underside of anything a walker passes under (the stair went black), and the sides of the doorway.
- **Choosing a size by walking it.** A building's size is easier to judge on foot than from a number. The viewer takes
  `?size=1.2` (the building 1.2 times bigger against the same walker) and `?try=1,1.2,1.4` (a row of size buttons);
  `RUINS_TRY_SIZES=1,1.2,1.4 python3 build_artifact.py <folder>` puts those buttons in the artifact. They only scale
  what is shown. Once he picks, rebuild the model at that size.
- **Seeing it in the Claude app.** `tools/ruins_01/build_artifact.py` lays the walking viewer out as files for a
  claude.ai artifact. An artifact does not serve `.glb` files, so the model travels as a script of text beside the page.
