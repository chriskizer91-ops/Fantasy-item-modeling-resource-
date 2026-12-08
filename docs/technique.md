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
