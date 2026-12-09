# The Old Stone House (U3): the model

The first building made with the item method. Christopher's pictures: `art/u3-out-the-old-stone-house.png` (the main painting) and `art/u3-in-the-old-stone-house.png`, plus the reference pack in `art/refs/u3-the-old-stone-house/`. The scripts are in `tools/ruins_01/`.

![His pictures beside the model](models-sheet.jpg)

## What was made

- `u3-the-old-stone-house.glb`: one game model in real metres, with five named parts:
  - **house**: the walls, chimney, fireplace, floor, and the roses round the door.
  - **roof**: the timbers and the thatch that's left.
  - **door**: its own part, turning on its hinge; the doorway is a real opening.
  - **props**: the barrel, the downpipe, the garden wall and its fallen stones.
  - **ground**: the grass patch, the step and the flagstones.
- Two texture sets: "outside" and "inside". The window is the only thing that glows.
- `models-sheet.jpg`, for a phone:
  - his main painting beside the model at about the same angle;
  - the model from its four corners (the angles a player sees it from);
  - each of his straight-on pictures beside the model from the same side;
  - the model from above, and the numbers.
- `ruins-viewer.html`: one file that works offline on his phone, with an outside view and a walk view (see "Walking through it").
- `manifest.json`: the numbers below, and the points a game needs (door hinge, inside floor, window light, and the `walk` entry).

Every size, origin and point is a **proposal** for Christopher to confirm.

## Numbers

| | |
| --- | --- |
| Sculpt | 2,420,754 triangles |
| Game model | 16,752 triangles: house 5,167 · roof 7,088 · door 258 · props 2,928 · ground 1,311 |
| File | 5.3 MB GLB; viewer 8.5 MB |
| Textures | outside: 2048 px colour, 2048 px normal map, 2048 px glow (window only); inside: 2048 px colour, 2048 px normal map |
| House (proposal) | walls 5.8 m × 3.25 m, 0.45 m thick; eaves 2.43 m; ridge 3.88 m at the ends, 3.76 m in the middle; chimney top 4.3 m |
| Whole model | 8.99 m × 4.47 m × 6.87 m with the garden wall and ground patch |
| Origin | middle of the floor plan at outside ground level; door wall faces +Z; chimney end toward +X |
| Door | 1.9 m planks; hinge on its left (seen from outside) at x 0.44, z 1.31 m; opens inward up to 95° |
| Inside | floor 4.9 m × 2.35 m, 0.30 m above the outside ground; 2.13 m to the tops of the walls; the roof is open |
| Window light | at x −1.15, y 1.72, z 1.55 m |
| Walking (proposal) | eye height 1.6 m; walker 0.5 m wide; climbs steps up to 0.45 m; pace 1.4 m a second; starts on the path 1.8 m in front of the door |

## Walking through it

His rule (Dec 8, 2026): a building can be walked through like a camera's point of view. The viewer has two views:

- **Outside view:** one finger turns the building, a pinch comes closer.
- **Walk:** a camera at eye height. A ring under the left thumb walks, a drag anywhere else looks round. Walking into the shut door pushes it open, and you go in through the real doorway. "Go inside" and "Go outside" jump between the room and the path; "Open door" works the door by hand.

The walker bumps into the model's own triangles, so the walls, the barrel and the garden wall stop it, the step is climbed, and the edge of the ground patch is the edge of the world. Nothing is set up by hand for this building: `tools/ruins_01/walk.py` works the numbers out from the door and the floor, and any later building gets the same.

The check (`shoot_viewer.py`, at his phone's size of 412 × 915): turned the building, pressed Walk, pushed the stick forward until the door swung open, walked on until the doorway was behind, looked down the room, walked until the fireplace end stopped the walker, then Go outside, Go inside and Outside view. No page errors; it ended with WALK CHECK PASSED.

## How each picture was read

- **Size:** set by the door: its planks are 1.9 m tall. Each straight-on view gets its own "ruler" from metres to pixels, set by the wall ends, the ground and the eaves, because the views are not drawn to one scale.
- **Front and rear** (`exterior-four-views.png`, top row):
  - The long walls, door, window, shutters, roof timbers, roses and thatch.
  - The stones are raised from his own light and dark.
  - The thatch is cut to the straw-coloured parts of these two views. It is painted only with straw: a copy of the views in which every pixel that isn't clearly straw (pale tips, lavender-lit straw, timber, moss, stone, background) is replaced by the straw beside it.
  - The roses are a cushion hugging the wall, painted from a copy that holds only blooms and leaves.
  - The chimney stack tapers as these pictures draw it: its outer face leans in 18 cm, then rises straight to a wider cap.
- **Left and right** (`side-views-left-and-right.png`):
  - **The left gable:** stone up to the eaves, then open timber framing with the end rafters crossing at the top.
  - **The right gable:** the chimney breast and stack, the barrel on its blocks, and the copper downpipe with its elbows.
  - **The rakes:** both views draw straw all along both rakes. The model has a band there that bends down over each gable end and hangs in tufts, painted from the straw these views draw.
  - **The barrel:** what the right view sees of it is wrapped all the way round, so the hoops are unbroken.
- **Main painting:**
  - It is drawn from the front-right (the chimney end).
  - It was un-perspectived onto a plan of the ground. That gives the grass in front of the house, the six flagstones, the loose stones, and where the garden wall runs.
  - The ground it can't see (behind the house, the wall and the barrel, and the patch's rim) is copied from three clean stretches of its grass and blended.
- **Inside walls** (`interior-four-walls.png`):
  - Each inside wall straight-on, including the fireplace, the mantel, the hood and the small niche.
  - The back window is drawn at the other end in both inside pictures, so the back wall's inside is painted flipped to put it where the outside views have it.
- **Empty room** (`empty-interior.png`): the flagstone floor, un-perspectived from its four corners.
- **Surfaces his pictures never show** (wall tops, opening sides, the garden wall's top and ends, the chimney cap's top, the fallen stones' hidden sides) are painted from the nearest stretch of the same material that one of his pictures does show, folded round the corner at full size.
- **Sharp paint:** every texel of the flat faces is painted straight from his picture, and their normal maps come from the same raised stones.

## What still doesn't match (honest list)

- **The main painting's angle:** its walls are drawn almost straight-on while its ground is seen from about 25° above. No single camera matches it, so the "same angle" picture on the sheet is close but not exact.
- **Sizes where his pictures disagree:**
  - The chimney is 3.9 m in the side views and 4.5–4.7 m in the front and rear; it is 4.3 m here.
  - The floor is 0.30 m up with a step (as the front view draws it); the main painting has the paving level with the door.
- **Chimney taper:** it is built, but most of it is hidden in the thatch. Above the roof the stack reads mostly straight, with its wider cap. The cap's thin sides keep the pale highlight his pictures draw on it.
- **Thatch at the gable ends:** straw-coloured, with a ragged hanging edge. Seen straight from the end it is still a fairly even band, shorter and neater than his long shaggy straw.
- **Roses from behind:** the top of the rose mass shows as a thin red line over the ridge.
- **The barrel:** placed as the right view shows it, so it sticks out past the gable in the rear view, where his rear view shows nothing.
- **The empty-room picture:**
  - It draws the room much deeper than the outside allows.
  - It hangs the door from the other side. The outside pictures decided: hinge on the left as seen from outside.
- **Roses on the left side:** the left view has roses and a post at the front-left corner; the front view doesn't. The model follows the front view.
- **Close up:**
  - The roses look like crumpled leaves.
  - The thatch's straw strands are only painted and raised slightly.
  - A few tiny dark triangles show at tuft tips.
  - The garden wall's short leg looks rough seen end-on.
- **Ground:** the grass away from the door is copied, soft and slightly streaked front-to-back.
- **Moonlight:** the inside keeps the blue moonlight of the inside pictures. Through the open roof you glimpse blue-grey stone inside the chimney gable, and the floor has light patches.
- **The window** is not see-through.

## Second pass (after the coordinator's first check)

The first pass matched the straight-on views but failed the check from the corners and ends. Fixed in the second pass:

- **Gable-end thatch:** no longer a thick patchwork roll curling into a hook. It tapers, bends down and hangs in tufts, and is straw-coloured everywhere.
- **Pale and white leaks:** none on the thatch, pipe or chimney cap.
- **Chimney:** stone cap top; the taper is added.
- **Roses:** a cushion hugging the wall, with no shards standing out and nothing in the doorway.
- **Garden wall:** the top, the steps in the top and the ends are painted as stones; the short leg keeps real stone relief; the fallen stones are rounded, painted all round, and sit on the ground.
- **Barrel and pipe:** the barrel is wrapped evenly; the downpipe is a round copper tube with elbows.
- **Ground rim:** no streaks.
- **Wall corner behind the barrel:** clean stones, no striped panel.

The game model went from 15,350 to 16,752 triangles.

## Timing

- The helper (Opus 5.5, extra-high effort): about 66 minutes for the first pass and about an hour more for the second.
- Computer time: the model rebuilds in about 60 seconds. `tools/ruins_01/run_all.sh` rebuilds the model, manifest, sheet and viewer and walks the viewer in about 4 minutes (the walk is slow in the checking browser, which has no graphics card).

## Coordinator's check (Dec 9, 2026)

I rendered the second pass myself from the four corners, both ends and above at 1,100 px, read the proof sheet at full size, and ran the walk check.

- **It reads as his house** from his painting's angle, from every corner, from each straight-on side and from inside. The roof and the left gable are open, the door swings on its hinge with a real doorway behind it, and the window glows. None of the first pass's wrong-coloured paint is left.
- **The walk check passed** on this model (see "Walking through it").
- **What I would add to the helper's list**, comparing with his pictures:
  - His thatch is paler, longer and shaggier; the model's is a darker copper and lies in shorter tufts.
  - His chimney is broad, with shoulders that step in; the model's stack is narrower and plainer, and from the front it stands a little shorter above the roof.
  - Seen straight from the front, his roof timbers are drawn slanting up to the ridge; a true straight-on view of the model shows them as an upright grid. From the corners they match.
  - His walls are lighter and pinker than the model looks under the viewer's lamp.
- **In the artifact check** the page started and loaded its 3D engine, but that check cannot draw 3D, so the 3D view in the Claude app was confirmed only by the same files passing the walk check on this machine.

---

# The Broken Watchtower (U1): the model

![His pictures beside the model](u1-the-broken-watchtower-sheet.jpg)

The second building and the first round one. It took two passes: the first read as his tower and could be walked,
and the coordinator's check sent it back for the eight points listed under "Second pass" below.

## What was made

A game model of his broken tower, made by Opus 5.5 at extra-high effort.

- It started as a detailed sculpt of 2.31 million triangles (stone blocks, carved bands, door planks and ironwork,
  stair treads, fallen blocks, tree trunks and blossom).
- That sculpt was baked onto a 41,598-triangle game model, painted from his pictures.
- You can walk it: up the path, through the double door (push it open), round the round room, and up the stair to
  where it breaks off 9.1 m up.
- Proof sheet: `u1-the-broken-watchtower-sheet.jpg`. His pictures sit beside the model: the main painting and the four
  outside views; the four inside walls and the empty room; then four corners, from above, up the shaft, the breach
  from his angle and from the left, down from the stair's broken end, walking up to the door, and the room from the
  doorway.

## Numbers (every size is a proposal for him to confirm)

| | |
|---|---|
| Room inside | 5.0 m across (he asked for bigger rooms) |
| Tower | 6.4 m across at the door, 6.9 m at the foot, 16.1 m tall |
| Wall | 0.71 m thick at the door, 0.43 m at the top |
| Door | opening 1.2 m wide, 2.56 m high; two leaves, both open inward |
| Floor | 0.6 m up, three steps |
| Stair | 46 steps of 0.185 m; 1.1 m wide at the foot, 1.0 m at the top; breaks off 9.1 m up |
| Sculpt | 2,310,267 triangles |
| Game model | 41,598 triangles (tower 13,192 · trees, blocks and slab 26,364 · mound and steps 1,666 · door leaves 140 each · fallen beams 96) |
| File | 20.3 MB GLB; six texture sets (four 4096 px, two 2048 px), glow for the slit windows, the violet flame, the blossom and a little on the stair's underside |
| Detail | 250 to 320 texture pixels a metre where you walk (door, floor, stair treads, walls up to 5 m); less higher up |

Parts: `house` (the tower: walls, stair, floor, shelves), `roof` (the two fallen beams), `door` and `door_2` (the two
leaves, each with its origin on its hinge), `props` (trees, blocks, the leaning slab), `ground`.

## How each picture was read

- **FRONT, REAR, LEFT, RIGHT** are drawn to one scale. One ruler, 56.25 pixels a metre, fits them all.
  - The three carved bands line up in all four, so they are pinned to the same heights and the stone courses run level
    all the way round.
  - Each view paints the quarter of the tower facing it, blended where two quarters meet.
  - These views also give the slit windows (12, each a real opening through the wall), the niche with its flame, the
    broken top, the breach, and each tree's trunk line and crown.
- **The main painting** gives the fallen blocks, the leaning slab, the blossom, the bark, and the ground (ivy, moss
  and earth), and the angle for the "same angle" check.
- **The four inside walls** paint the inside of the round wall: the door and its columns from FRONT·ENTRY, the big
  arched recess with two shelves and a stone table from RIGHT, the hanging ivy from the edges of the pictures.
- **The empty room** paints the stone floor with its chalk moon circle, and the stair's treads and risers. Its two
  fallen beams are modelled across the top of the shaft.
- **The furnished room** is not modelled.
- Each material is painted only from a copy of a picture that holds that material alone: stone from stone, blossom
  from blossom, bark from bark, wood from wood, ivy and moss from ivy and moss.

## Where his pictures disagree, and what was done (the outside decides the shape)

- **Size.** Sized from the door as drawn, the room would be under 3 m across. Following his wish for roomier rooms
  (Dec 9), the tower keeps its drawn shape but is sized so the room is 5.0 m across, and the door is made
  person-sized. His views draw the tower 2.5 times as tall as it is wide, so it is 16.1 m tall.
- The inside pictures show the wall ending in sky about 5 m up, with windows lower down. The model keeps the outside
  height, and the inside windows go where the outside slits are.
- The main painting draws no door, so the door comes from the FRONT view.
- The breach is where the FRONT view and the main painting put it (front-left). The LEFT and REAR views draw it
  further round toward the back.
- The FRONT view draws the stair far too steep to climb, and the inside LEFT picture ends it about 3.5 m up. The
  model's stair climbs gently round the wall and breaks off 9.1 m up, just inside the breach.
- The recess is moved round a little so it doesn't cut through a slit window.

## What still doesn't match (honest list, after the second pass)

- **The stair through the breach.** In his painting the inner stair climbs steeply and shows all the way up the
  breach. Here the stair is made to be walked (0.185 m steps, 1 m wide treads), so it climbs much more slowly. From his
  painting's angle only its lowest turn shows through the bottom of the breach. From the left side the treads show
  clearly across the far inside wall.
- **The breach's far edge.** It steps down block by block, but against the sky it still reads as a fairly straight
  upright edge, from the front and from behind. His is more broken, with blocks sticking out.
- **The inside wall seen through the breach.** It is painted from his warm inner-wall paint, block by block. Some
  neighbouring blocks are noticeably lighter or darker than others, so it looks a little patchy beside his smooth
  warm glow.
- **The blossom trees.** They have twisted trunks, curving branches and round, bright crowns, and the top tree grows
  out of the broken wall top on the left as in his pictures. Up close the blossom is made of small chunky clusters,
  not the fine, lacy sprays he painted.
- **The stair's underside.** It is painted as stone with a slight glow so it never goes black. From the doorway it
  still reads darker than in his inside picture, where it catches warm light.
- **The height.** The tower is 16.1 m tall at its highest point (the front-right stubs), with the room 5.0 m across
  inside. His inside pictures show the wall ending in sky much lower than this; the outside pictures decided the shape.
- **The door.** It is person-sized (1.2 m wide, arch springing at 2.56 m), so it is smaller against the tower than in
  his painting. The stone round it is painted from his wall stone.
- **Sky and landscape.** The night sky, the moon and the far landscape seen through the windows and over the broken
  top in his inside pictures are not part of the model. Window openings glow warm or stay dark. The pillars framing
  each inside picture are the picture's frame, not part of the room.
- **Uncovered faces.** Surfaces none of his pictures show are painted by copying his stone of the same kind, block by
  block: the tops of the broken wall, the broken faces, the underside of the stair, the tread tops and the tops of the
  rubble. They are his colours, but their pattern is made up.
- **The walk's starting spot** is 1.8 m out from the foot of the steps, not 1.8 m from the wall, so the whole door and
  its arch are in view when the walk begins.

## Second pass (after the coordinator's first check)

The first pass (32,149 triangles, 16.3 MB) was sent back for eight points:

1. **The breach: mostly done.** It is now a real ragged hole about a quarter of the way round the tower, from about
   4.4 m to 11 m up, stepping block by block, with the broken wall thickness painted as stone and the inner wall
   painted from his warm inner-wall paint with an amber glow round each slit.
2. **The stair's underside and open side: done.** Painted from his stone, no longer black.
3. **The doorway's sides: done.** Stone blocks; the smeared ivy paint is gone. The walk now starts far enough back to
   see the arch, the columns and the door together.
4. **The slit windows: done.** All 13 heights were read again from the four views; the front's middle pair are two
   separate slits.
5. **The trees: partly done.** Brighter, rounder crowns on twisted trunks; the top one grows out of the broken wall.
   Up close the blossom is still chunky.
6. **The mound: done.** A heap of stone and moss against the wall foot, 1.4 m high under the breach, with 26 big
   fallen blocks, 22 small ones and the leaning slab; the path stays clear.
7. **The broken top: done.** Block-by-block stubs of different heights, highest at the front right.
8. **The inside wall's relief: done.** Squared blocks in level courses.

## Walking through it

`shoot_viewer.py` with the tower's id ends with **WALK CHECK PASSED**: up the path, the double door pushed open, in
through the doorway, round the room, stopped by the wall, the jump buttons. The helper also tested the model's own
triangles with straight lines: the path, the doorway, the room and the whole stair are clear for a walker 0.5 m wide
with 1.75 m of headroom, and the stair ends in a drop the walker stops at.

## Timing

A full rebuild takes about 3 minutes. Rebuild, sheet, viewer and walk check together: about 4 minutes
(`sh run_all.sh u1`). The helper's run was stopped twice by a usage limit and resumed.

## Coordinator's check (Dec 9, 2026)

I read both passes' proof sheets at full size and ran the walk check on both buildings myself after each pass, in the
repo's viewer and in the artifact's files (all passed; the house's manifest entry is unchanged).

- **It reads as his tower** from his painting's angle and from every corner: the three carved bands, the niche with
  its violet flame, the arched door between its columns, the glowing slits, the ivy, the pink trees, the heap of
  fallen blocks, and now the broken-open side with warm light and the stair inside.
- **The second pass fixed what I sent it back for** (the list is under "Second pass" above). The walk start now
  frames the whole door.
- **What I would add to the helper's list**, comparing with his pictures:
  - His breach is wider and shows more of the stair; the model's is narrower, because a stair that can be climbed
    sits lower than the one he painted.
  - His stone is greyer and more varied; the model's walls are a warmer, more even brown-plum.
  - From the doorway the stair's underside still crosses the view as a dark band.
- **In the artifact check** the same limit as before applies: the 3D view inside the Claude app cannot be drawn by
  the check here, so it was confirmed by the artifact's files passing the walk check on this machine.
