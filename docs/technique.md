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

## What weapons batch 2 taught (spear, glaive, axe, staff)

- **A thick woven shape is cut from the picture's outline, not traced as tubes.** The staff's crown was first built as
  round tubes along hand-traced paths: it came out thin, with the wrong opening and blotchy paint. Rebuilt as one
  rounded piece cut straight from his outline (as thick at each point as a round strand of that width), painted by his
  picture projected straight on, with thinner twigs as a second layer set behind, it reads as his picture. Tubes suit
  single cords and wires only.
- **Take the colours before raising the relief.** Raised cords and grooves otherwise lose their colour in the bake and
  come out dark.
- **Check a thinned blade is still there.** Thinning a million-triangle head to a few thousand can swallow a thin blade;
  build the game mesh for a thin wide part from a coarse copy of the same outline.
- **Paint round parts from a few pixels inside the outline,** so his rim light is not smeared round the hidden side.
- **Share the texture by interest:** on a 2 m polearm the head, clock, collar and feathers get more texture per
  centimetre and the long plain shaft less.
- **What hangs is its own part** (`charm`) with its origin where it hangs: feathers, ribbon, key, lantern. Check that it
  clears the shaft when it swings to hang.
- **For effects, the "blade" is the striking part:** a spear's head, an axe's head (its points follow the cutting
  edge), a staff's crown.
- **One helper per weapon, at the same time,** works if each writes only its own item script and the manifest step adds
  rather than rewrites. Four weapons took about 25 to 60 minutes each, side by side.

## What the words-only experiment taught (falchion and war hammer, no picture)

Christopher asked for an experiment: describe a weapon in words, in enough detail that a helper can model it with no
picture. Two were made (`collections/fantasy-weapons/descriptions.md`, scripts in `tools/fantasy_weapons_03/`).

- **It works.** With numbers for every part, the helper builds the shape from formulas instead of tracing, and paints
  it by rules from colour codes. Every stated size came back exact, and the back is as real as the front (a picture
  only ever shows one side).
- **The shape comes easily; the surface does not.** A picture carries thousands of small decisions about wear, shine
  and grain that words leave out. The first falchion looked like a technical drawing: right, and plain. The
  description has to ask for the finish in as much detail as the shape: how the metal is worked, where it is worn
  bright, where dirt sits, how a crystal's faces differ from each other.
- **Words can describe things that cannot be built.** Each first description had five such places: a collar too small
  to go round its spike, a cup smaller than its crystal, turns of a strap that could not overlap. A picture cannot
  make that mistake. Before sending a description, check it like a drawing:
    - give each part's start and end along the length, and see that they add up to the whole;
    - whatever wraps, holds or surrounds another part must be bigger than it, in both directions;
    - turns times showing width must equal the wrapped length;
    - say how parts join (what sits in what, how deep, what is level with what);
    - give a curve as a radius or an end angle, not "like a quarter circle";
    - give ornament as a count and a shape, not "a band of waves".
- **Corrections go back into the description.** After the build, the description is rewritten to what was built
  (version 2), with the helper's own choices written in, so words and model agree.
- **Limits that words do not lift:** the game model's one material cannot make metal shine or a crystal look deep, and
  the viewer's warm light still turns cool steel and bronze tan and orange.

## What the knives batch taught (six knives, three of them realistic `.jpg` pictures)

- **A `.jpg` picture's cutout needs checking by eye.** The background is nearly black, not black, and very dark parts
  of the knife (an iron cap in shadow) fall below the cut and vanish. Add such a part back from its own rounded
  outline. Small dark marks inside a part (the lantern struck into the brass) can be cut out as holes: raise
  `hole_max` in `cutout.make_mask` (5000 worked).
- **Smooth the outline of a thin edge.** The cutout works in whole pixels and a JPEG wobbles by a few, so a thin dark
  edge against black comes out lumpy. Smooth the outline, keeping the real corners (the point, a notch, the break in a
  seax's back).
- **Many pictures are not straight-on.** The realistic ones look along the knife a little, from close by, so rings
  and rims are painted as curves. Build the knife straight, but paint each round part from where the tilted view
  really shows it. Say in the report that the rims then run straight where his curve.
- **A grip is as wide as he painted it, but its depth is not in the picture.** At the proposed lengths several grips
  came out 4 to 5.6 cm across when built round, and one under 2 cm. He let the coordinator adjust them (second
  round): build every grip oval, as wide as painted and about three quarters as deep, with the wide sides facing the
  flats of the blade; if it is still too big for a hand, make the whole knife smaller with his proportions kept. Never
  reshape an outline he painted. A grip can be painted while round and flattened afterwards, so the paint doesn't
  smear; pins and studs are moved, not squashed. Say in the report that the depth is a choice.
- **A thin blade's game mesh can be built straight from its outline:** points round the outline, along the bevel line
  (so the bright bevel meets the flat at a real fold) and either side of a notch, joined into triangles. Thinning the
  million-triangle blade gave long slivers from the edge.
- **Don't choose a part's paint area by colour** ("everything not bright"): the paint then copies its nearest pixels
  in streaks. Choose by outline; use a colour test only at a joint.
- **A turned part's flat end closes as a fan of long triangles and bakes as streaks.** Give the end its own ring of
  points.
- **What hangs has its origin where it is tied:** the ribbon's knot, not the hole it is threaded through. Build it
  where he painted it, as one connected piece from the tie to its ends. (In the first round the owl's feathers were
  set back behind the knife so a stiff turn would clear the head. The viewer now lets hanging parts dangle and keeps
  them off the weapon, so they went back beside the head as painted. See `effects/README.md`.)
- **Six helpers on one machine** works with a build lock (one sculpt in memory at a time). Six knives took about 35 to
  75 minutes each, side by side.
- **A live page while the work goes on:** `tools/effects/build_live_page.py` writes the effects viewer as a small
  folder (page, three.js, one file per model) that can be published as a private page and updated as each model
  passes its check.

## What the knives' second round taught (three more knives, five changes)

- **His picture wins over the brief.** The coordinator's description of a picture is a reading, and three helpers
  found it wrong in places: the messer's nail lies along the guard (not square to the flat), the rondel's guard is
  5 mm thick (not 1 cm), the main-gauche has nine notches, a 3.7 cm ring and one sharp edge. Build what is painted,
  and say in the hand-back where it differs from the brief, so he can be asked.
- **A thin blade's edge bakes as bright fuzz** when each texture dot may take its direction from either face
  (`lib17.bake`). Bake the front faces from the sculpt's front half only, and the back from the back half.
- **A very long blade needs its texture laid out by hand** as long strips (the messer: two strips per face, about half
  the picture). The automatic layout shrinks everything else to fit one 74 cm piece.
- **A thin block cut from a top-down outline** (`lib17.slab`, `kit.plate`) gets side walls of stretched triangles and
  black stripes in the normal map. Build collars, bands and small blocks from rings of points instead.
- **A plate that curls** (the main-gauche's shell) is read row by row from the lines he painted: the near rim, the
  outline and the far rim. Keep the open space between it and the grip real.
- **A mark that goes on both sides** is struck again on the back so it reads the right way round from behind, not as a
  see-through mirror image.
- **A helper can change its own model** if it is resumed with its notes still in mind: all five changes were accepted
  at the first hand-back.

## What the faceted weapons taught (four of his low-poly designs: greatsword, hammer, cleaver, sickle)

A faceted picture is crystal and metal cut into flat planes that meet at crisp edges. The planes must be real shape,
not paint, and that turns the usual order round.

- **Decide the flat faces first.** Then make the game model from those faces, and make the million-triangle sculpt by
  finely dividing the same faces. Never thin a sculpt down for a faceted part: thinning rounds every edge and decides
  for itself where the edges go.
- **Four ways to get the faces,** each right for a different kind of part:
    - **Solid blocks and cut stones** (the hammer): each block, crystal, spike and band is the hull of a few points
      measured off the views. Stars, X marks and gems are fans from a raised centre, so every point is a real ridge.
    - **Traced facets on a crystal** (the sickle): find his painted facet lines by where the colour changes, take the
      points where three facets meet, join them into triangles, then solve for the heights so every facet is exactly
      flat. Keep facets bigger than about 140 pixels of his picture.
    - **Straight-edged planes on a blade** (the cleaver): trace each painted line as a straight run between named
      corner points (curved lines force two planes to be one), and tilt each plane by how light or dark he painted
      it. Solve all the planes together, softly, so neighbours meet without cracks.
    - **A roof raised from an outline** (the greatsword's guard, pommel and gold): points round the outline and along
      its middle line, each face sloping up to a ridge, so arms become pyramids and straps become ridges. A piece laid
      on another adds its height; a piece another runs into takes the higher of the two.
- **Split the game model's corners along every facet edge,** so each flat face keeps its own direction. `lib17` gives
  each corner one rounded direction, which melts the edge. Faces within about 3 degrees of each other count as one.
- **Let the normal map carry only the fine detail and a sub-millimetre soft edge.** Take each facet's average out of
  the picture's light and dark before raising relief, and fade the relief near each crease. A facet painted lighter
  is a plane facing the light, not a bump.
- **Paint each face from the view that sees it most squarely.** Seams then fall on facet edges. Fill a face no view
  shows by turning a seen face of the same part onto it, keeping clear of raised marks or ghost stars appear.
- **Use every view he gives.** A turnaround sheet gives depths from its side view and the back's own paint from its
  back view; a two-view picture gives real depths (measure the turned view's real angle: it was 40 degrees where the
  coordinator said 30). Where views disagree, the front wins for the outline; say what differed. Text, frames, rulers
  and guide lines are not the weapon.
- **A background that isn't black needs its own mask** (colour distance from the background). A glow round a crystal
  is peeled back to his dark outline. For the sheet, the item script saves the one matched view with its background
  painted black (`sheet-picture.png`).
- **Finding parts by colour fails on gold and gems** (their highlights are white or pink). Measure their corners by
  hand and draw them back over his picture to check.
- **Look under a raking side light early.** The viewer's usual light hides whether a face is flat or curved.
- **The effects take their points from the `blade` part's corners,** so a head made of a few big faces gives off
  smoke only at its corners. Divide its flat faces into triangles of a few centimetres.
- **File size follows the number of split corners.** About 6,500 triangles came to 1.1 MB; keep small gold pieces
  coarse. A mirrored back can share the front's texture.
- **What it doesn't solve:** his finest facets stay paint on bigger real planes; faint lines in dark areas are a
  best guess; crystal doesn't look deep, because the models have one plain material.

## What the lanterns taught (three props: a standing iron lantern, a bracket lantern, a paper globe)

A weapon is a nearly flat shape seen side-on. A lantern is round or many-sided, seen from the front, and the picture
shows about a third of it. The five steps are the same; the reading of the picture is what changes.

- **Count the sides before anything else, and count them from the panes.** If the front pane shows at full width and
  the two beside it at about half, there are six sides; at about 0.7 there are eight. Two of the three first readings
  were wrong (eight for six; five hoops for seven), so the helper counts again and the picture wins.
- **Find where the picture looks from, level by level.** Rims and bands are ellipses. If they arch up in the middle
  the lantern is seen from below, if they dip it is seen from above, and a close view changes angle from top to
  bottom (the paper globe: 10 degrees at the ring, 3 at the bottom). Paint each height through its own small tilt.
- **Build every side as real shape,** then paint the hidden sides by turning a seen stretch round the middle by a
  whole number of panels, so posts, ribs, studs and rivets line up all the way round.
- **Every pane copies the front pane.** The side panes he painted are squeezed to half width and soft; turned to face
  the viewer they are muddy. Copying the front pane's glass onto all of them keeps each crisp. The price: from his own
  angle the side panes are brighter and sharper than he painted. Say so in the report.
- **Keep the paint as sharp as his picture.** A lantern has many small parts, and the usual layout spreads them thin
  (0.6 texture pixels for each pixel of his picture looked blurred). Unroll each part and pack the pieces, let sides
  that carry the same paint share one piece of the texture, and aim for one texture pixel per picture pixel or better.
- **Light in the air is not lantern.** A painted halo round the globe is left out of the cut-out; the page adds its
  own soft halo when the light is on.
- **Lit glass and paper are solid paint with a glow map,** brightest where he painted it brightest and black on the
  metal. Small pierced work (vent slots, dome holes, linked bands) is painted dark and pressed in. Rings are real
  holes, and two linked rings must be turned so one truly hangs in the other.
- **Name the parts for what a game does with them:** `body`, `glow`, `charm` for what hangs loose (a tassel), `mount`
  for a wall bracket that stays still. A hanging lantern's origin is its hang point, so it swings about the origin.
- **Check it turned.** His angle beside the model is not enough for a round thing: look at every pane face-on, at the
  back, from above and below, and once with the glow dimmed in a side light to see that the metalwork is real shape.
- **`python3 -I` still writes `__pycache__`.** Use `python3 -I -B`.
