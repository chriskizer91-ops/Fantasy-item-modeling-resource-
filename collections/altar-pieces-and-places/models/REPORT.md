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

# The Castle Gatehouse (U4): the model

![His pictures beside the model](u4-the-castle-gatehouse-sheet.jpg)

The third building: two round towers, a gate block between them with a vaulted passage you walk straight through, a
portcullis stuck part-way down, a banner, a gold crest, and two stubs of ruined curtain wall. It has no door, just an
open gateway. He chose it: "Let's do the gatehouse. I think that's the most complicated one."

## What was made

A game model of his gatehouse, made by Opus 5.5 at extra-high effort, in three passes.

- It started as a detailed sculpt of 2.64 million triangles. That sculpt has:
  - every stone course and block, the moulded arch orders and clustered columns with their capitals;
  - the corbels and the vault's ribs and bosses;
  - the battlements as separate chunky blocks, and the broken tower's jagged top;
  - the portcullis bars, rivets and spikes;
  - the crest's scrollwork, crescent and heart;
  - the banner's folds and tattered edge;
  - the paving stones, the fallen blocks, the foxgloves and the grass's relief.
- It was baked onto a 51,962-triangle game model, painted from his pictures.
- You can walk it: along the road, in under the portcullis, through the passage and out of the rear arch onto the
  ground behind, and round the outside of both towers and both wall stubs.
- The towers cannot be entered (his pictures draw no doors into them):
  - the banner tower has a flat stone roof behind its battlements, 8.2 m up;
  - the broken tower is open and hollow at its top, with a rubble floor 7.5 m up.
- Proof sheet: `u4-the-castle-gatehouse-sheet.jpg`. His pictures sit beside the model: the main painting, the four
  outside views, the four passage walls and the passage in perspective; then the corners, from above, behind each
  wall stub, the tower tops, the walk's start (eye 1.6 m on the road), the vault from below, the crest and the banner.

Parts:

- `house`: towers, gate block, arches, passage, vault, wall stubs, crest, rear brackets.
- `portcullis`: its own part, with its origin at the top middle of the lattice, so a game can slide it up and down.
- `banner`: the cloth, with its origin on the pole, so it can sway.
- `props`: the pole and its brackets, loose blocks.
- `ground`: the grassy base, the paved road, rubble, foxgloves.

Origin: the middle of the passage floor at ground level. The front (crest and banner) faces +Z, and the banner tower
is toward -X, on your left as you face the front.

## Numbers (every size is a proposal for him to confirm)

| | |
|---|---|
| Passage | 4.0 m wide, 3.8 m long (2.45 m of it vaulted), 5.9 m up to the vault's crown: a gate a cart could use |
| Front arch | 4.0 m wide above its capitals (2.85 m up), 3.2 m between the column feet, 5.62 m to the crown |
| Rear arch | 3.0 m wide, 4.75 m to the crown |
| Portcullis | spike tips 2.86 m above the paving; stuck where his picture has it |
| Banner tower | 4.1 m across (4.7 m over its top ring), 10.2 m to its merlons |
| Broken tower | 3.7 m across (4.3 m), 10.3 m at its highest stub |
| Gate block | 5.55 m wide, 3.8 m deep, walkway 6.8 m up, merlons 8.15 m |
| Whole front | 18.1 m wide with the wall stubs; the grassy base is 25.9 x 23.4 m |
| Wall stubs | 0.8 m thick; left 6.0 m long, up to 5.05 m tall; right 5.8 m long, up to 4.35 m tall; each with a real window opening |
| Banner | 1.76 m wide, hanging from 7.3 m down to 1.9 m |
| Sculpt | 2,635,807 triangles |
| Game model | 51,962 triangles (house 36,228 · portcullis 880 · banner 3,200 · props 2,166 · ground 9,488) |
| File | 22.3 MB GLB; six texture sets (four 4096 px, two 2048 px); glow for the warm slit windows and the passage's warm light |
| Detail | about 300 texture pixels a metre in the passage; about 245 to 265 on the arches, portcullis, tower feet and stubs' outer faces; about 120 to 160 on the grass, the stubs' back faces and the towers above 4.5 m |

How the size was set: the passage is 4.0 m wide (his wish for roomier insides and person-sized doorways), and that
sets the scale of his FRONT and REAR views at 50 pixels a metre. Everything else keeps his drawn shape at that scale.
So the towers are smaller than a real castle's: about 4 m across and 10 m tall.

## How each picture was read

- **FRONT** (`exterior-four-views.png`, top left). The arch's clear opening is the passage's 4.0 m. It gives the
  towers' outlines and heights (base ledge 1.1 m, string course 5.05 m, corbels and top ring about 7.6 to 9.15 m,
  merlons 10.2 m), the front arch with its three moulded orders on clustered columns, the portcullis (8 bars, spike
  tips 2.86 m up), the crest, the banner and its pole, the front parapet, the slit windows, and the paint of the front
  half of each tower and of the gate block's front.
- **REAR** (top right). The rear arch, the two bronze brackets beside it, the small arrow loops, the corbel table and
  parapet, the stubs' back faces and the rear half of each tower.
- **LEFT and RIGHT SIDE** (`side-views-left-and-right.png`). They paint each tower's side and give the wall stubs:
  each stub's broken top edge was traced column by column, and its window is the largest hole enclosed in it. On each
  tower all four views are pinned to the same heights, so the stone courses run level all the way round.
- **The main painting**: the "same angle" check; the ground (his grass, moss, dark soil and fallen petals at the foot
  of the left tower); the loose blocks and the foxgloves.
- **The four passage walls**: LEFT and RIGHT paint the side walls with their corbels, ribs and slit windows;
  FRONT·ENTRY and BACK give the end arches on their clustered columns, and the columns' stone.
- **The empty passage** (perspective): the paving, un-perspectived from the near stretch where his slabs are big
  enough to read; the vault (ribs on corbels and a ridge rib with bosses).
- **Not modelled:** the great hall pictures and the interior painting (a separate building with no outside
  pictures); the night sky, moon, courtyard and far castle seen out of the BACK view (a model has no sky).
- **Materials:** each is painted only from a copy of a picture holding that material alone. Stone from stone (the
  crest, banner, brackets and slits taken out and replaced by the stone next to them); ivy and wisteria as relief
  within the wall paint; gold from the crest; cloth from the banner; iron, rivets and spikes from the lattice;
  bronze from the pole and brackets; grass, soil, foxglove bells and leaves and fallen blocks each from their own copy.

## Where his pictures disagree, and what was done (the outside decides the shape)

- **The base ledge.** His side views draw it at 1.8 m and the FRONT and REAR views at 1.1 m. The FRONT view decides,
  so the courses line up all round.
- **The wall stubs.** They reach much further back in the side views than in the FRONT view. Each is one straight
  wall turned back (about 52 degrees on the left, 60 on the right) so it reaches about as far as both views draw it.
- **The rear opening** is narrower (3.0 m) than the passage (4.0 m), so the rear wall closes the passage's corners.
- **The passage pictures** are drawn at their own scale and as a longer room than the outside can hold. They were
  fitted to the passage the outside views make (3.8 m long), with one slit window in each side wall.
- **One slit window on the banner tower** was moved a few degrees round so it sits beside the banner, not behind it.

## What still doesn't match (honest list, after the third pass)

- **The wall stubs run back** at a steep angle. In his main painting they run out more sideways.
- **The passage is short** (3.8 m) because the gate block is no deeper than his towers. His passage pictures show a
  longer vaulted room.
- **The crest** reads as a gold crescent over a plum heart in scrollwork. Up close the scroll edges are a little
  jagged and speckled, and the crescent is thinner than his.
- **The portcullis** is now a see-through iron grid with a rivet at every crossing and spikes below. Its bars are
  thinner than his, and from the road the vault's ribs still show through it.
- **The arch columns** are his plum stone with drum joints and moulded capitals. Close up their paint repeats a small
  mottled pattern, and they are plainer than his.
- **The foxgloves** are pale lilac spikes, not his full spires of bells. Close up they look like pale cones.
- **The right wall stub's faces** differ in tone: one face reads darker and bluer than the stone next to it.
- **Ivy and wisteria** are painted relief on the walls. His hanging wisteria does not hang free when seen from the side.
- **The battlements** are now separate thick blocks, but squarer and more regular than his worn, rounded ones.
- **The vault from directly below** reads as a plain ribbed barrel. His ribs and bosses stand out more.
- **His warm light pool** on the passage floor is evened out, because the paving repeats. In the straight FRONT view
  the passage shows dark where his shows a lit floor.
- **Ground detail.** The grass is a blend of one band of his ground: from above a faint diagonal grain repeats, and
  up close it is soft. The road repeats the near stretch of his paving, which shows as a regular pattern from above.
- **The towers above 4.5 m** have half the detail of the parts below. Fine from the ground, softer up close.
- **Surfaces no picture shows** copy his stone of the same kind, so their pattern is made up: the stubs' caps, the
  banner tower's roof, the broken tower's inside and rubble floor, the walkway, the banner's back.
- **The portcullis** can be raised only 0.6 m before its top comes up through the walkway; no slot is modelled above.
- **Sky, moon, courtyard and far castle** seen out of his BACK view are not part of the model.

## Second pass (the helper's own check of its first sheet)

The first full build read as his gatehouse and passed the walk check. The helper's look at its sheet found six
problems, all fixed: mirrored X marks in the grass; the grassy base a hard rectangle; the road and passage floor
smeared; the portcullis paint missing the shadowed parts of its bars; the comparison view too close; and the detail
rebalanced (the road and grass sharper, the towers' upper halves lighter).

## Third pass (after the coordinator's check)

The coordinator's own pictures of the second build found faults the sheet had not shown. Seven points went back:

1. **The wall stubs were not solid**: paper-thin from behind and invisible from above (their caps faced down).
   Fixed: each is a real wall 0.8 m thick, drawn from every side, with a stepped broken top.
2. **The battlements were flat plates.** Fixed: every merlon and parapet is a block about 0.45 m thick.
3. **The gate block stood a metre proud of the towers**, because the coordinator had asked for a 6 m passage. Fixed:
   the block sits between the towers as his pictures draw it, and the passage is 3.8 m long.
4. **The portcullis read as a timber wall.** Fixed: square iron bars both ways with a bright rivet at each crossing.
5. **The arch columns were smeared orange with flat brown capitals.** Fixed: his plum stone, with moulded capitals.
6. **The towers' slits showed pale panels from behind**, and the banner tower had a patch of mismatched stone.
   Fixed: each slit is a dark recess with a warm glow at its foot.
7. **Foxgloves and the walkway's paving.** Partly: the foxgloves are fuller but still read as pale spikes; the
   walkway is paved like the road.

The usage limit stopped the helper while it was reading its last sheet, so the coordinator finished the check. One
more small fix was made by the coordinator: the capital blocks' flat tops were pale striped (they repeated a single
highlight row of his picture) and now use the middle of his capital, a little darker.

## Walking through it

- `shoot_viewer.py` with the gatehouse's id ends with **WALK CHECK PASSED**: onto the road, up to the gateway and in
  under the portcullis, a look up at the vault, on through the passage and out of the back, then the jump inside and
  the outside view again. A straight line into each side wall is stopped.
- The helper also tested the model's own triangles with straight lines: the road, the passage and the ground behind
  are clear for a walker 0.5 m wide; nothing hangs below 2.0 m over the passage's middle; the portcullis's lowest
  point is 2.86 m; loops round each tower and each stub end are clear.

## Timing

- A full rebuild takes about 4.5 minutes; the sheet about 20 seconds; the viewer build and the walk check about
  2 minutes. `sh run_all.sh u4` takes about 7 minutes.
- The helper made four full builds over three passes and was stopped by the usage limit twice.

## Coordinator's check (Dec 9, 2026)

- Read the helper's second sheet at full size and took separate pictures from above, from behind each wall stub, of
  the tower tops and from the road at phone size. That is what found points 1 to 6 above; the stubs' fault could not
  be seen on the helper's sheet, because none of its views looked at a stub from behind or from above.
- Checked the third build the same way: the stubs show from above and behind, the battlements are blocks, the gate
  block sits between the towers, the portcullis reads as a grid, the columns are stone. Measured in the GLB: each
  stub has faces on both sides 0.8 m apart and caps between them.
- Ran the walk check myself on the final files: WALK CHECK PASSED for the gatehouse, the tower and the house.
- The house's and the tower's manifest entries are unchanged.
- What I would still call weak, in order: the foxgloves, the thin portcullis bars with the ribs showing through, the
  columns' repeating paint, the short passage against his passage pictures.
- Two changes of my own to the shared tools, both re-checked on all three buildings: the outside view now frames
  the building itself instead of its whole ground (the gatehouse started small on its wide grassy base), and the walk
  check now walks 1.5 m clear of a passage's rear arch before it judges (it had stopped exactly on the floor's edge).
- The 3D view inside the Claude app still cannot be drawn by the check here.

# The Herders' Round Tent (N3): the model

![His pictures beside the model](n3-the-herders-round-tent-sheet.jpg)

The first of the four nomad tents, and the fourth building. His pictures: `art/n3-out-the-herders-round-tent.png`
and `art/n3-in-the-herders-round-tent.png`, plus the reference pack in `art/refs/n3-the-herders-round-tent/`. He
asked for "some of the tents, nomadic people's buildings" after the gatehouse and brought the packs; he was told
this one would go first "unless you name another" and named none. Made by Opus 5.5 at high effort, in one pass with
the helper's own round of fixes. The script is `tools/ruins_01/n3_herders_round_tent.py`.

## What was made
- A felt round tent, like a yurt. It is the first of the four nomad tents.
- One game model: `n3-the-herders-round-tent.glb`.
- It has five parts:
  - **house:** the felt wall with its band and braid, the lattice and quilted lining inside, the door frame with the ram's horns and crest, the threshold and the plank floor.
  - **roof:** the felt roof with its straps and spirals, 40 roof poles, the wooden crown ring and 8 spokes, the brass collar, cap and stove pipe.
  - **door:** the orange door leaf. It turns on its hinge.
  - **props:** 11 guy ropes with pegs and brass rings, 11 tassels, the rolled felt, 3 wall hangings, 4 lanterns and the door mat.
  - **ground:** a round patch of his ground.
- The lanterns and the inside felt glow warm.
- It has its own page: `tents-viewer.html`. Turn the tent from outside, or walk in through the door.
- Sheet: `n3-the-herders-round-tent-sheet.jpg`.

## Numbers
- Detailed sculpt: 2,032,223 triangles.
- Game model: 32,026 triangles.
  - house 15,098 · roof 10,124 · door 112
  - props 4,756 · ground 1,936
- File: 15.6 MB. Page: 23.0 MB.
- 6 texture sets.
- Sharpness, in texture pixels per metre:
  - felt wall 421, roof 608, inside 424
  - floor 325, door 512, ground 152
- Size. This is a proposal for you to confirm:
  - The room is 6.0 m across inside.
  - The felt is 0.14 m thick.
  - The tent is 6.3 m across outside.
  - The wall is 2.49 m high.
  - The crown ring's collar is 3.81 m up.
  - The pipe's cap is 4.70 m up.
  - The door is 1.47 m wide and 2.15 m tall: 2.03 m clear over a 0.12 m step.
  - The floor is 0.10 m up.
  - The pegs are 3.95 m out.
  - The ground patch is 12 m across.

## How each picture was read
- **Four outside views:** the shape.
  - Scaled so the room is 6.0 m across inside: 84.5 pixels a metre.
  - The wall's width was read row by row: it leans in a little as it rises.
  - Then the dome, up to the crown ring.
  - Each view paints the quarter of the felt that faces it.
  - First, a copy was made with the ropes, pegs, tassels, straps, spirals, door and roll taken out, and its light evened out.
  - The roof is painted from his rear view's strap-to-strap pieces, so the straps line up with the rings and ropes.
- **Main painting:**
  - The door's outside face.
  - The mat, un-warped from its corners.
  - The ground (grass, earth and lavender), laid round the tent.
  - The brass ring's top.
- **Four inside walls:** the lattice and quilted lining. Each panel paints its quarter, at 96 pixels a metre.
  - The hangings keep his size: the rams 2.0 x 1.85 m, the flower 1.9 x 2.0 m. They follow the wall's curve.
  - The door's inside face comes from the entry panel.
- **Empty room:**
  - The plank floor, un-perspectived.
  - The wood of the poles and crown ring.
  - The ceiling felt: whole strips between his painted poles, so his poles do not come along.
- **Furnished room:** its big lantern paints the four lanterns. No furniture.
- **Three objects:** not part of this model.

## Where his pictures disagree
- Outside he draws a pipe with smoke; inside, an open sky with the moon.
  - Built as the outside: cap and pipe, no smoke.
  - Inside: the crown ring and spokes, with the cap dark above them. A model has no sky.
- He draws the door open outward.
  - It is modelled shut, hinged on the left as you face it from outside.
  - It swings into the room, so walking into it pushes it open.
- The inside pictures look bigger than the outside allows. They are fitted to the 6.0 m room.
- His wall leans in, but his door frame stands upright. The felt stands upright for a short stretch round the door.
- His views put the ropes in different places. The model has 11, evenly spaced, none in front of the door.
- Inside he draws the rolled felt by the door; outside he draws it outside. It is outside only.

## What still doesn't match (honest list)
- The outside felt is blotchier than his soft ribbed wool.
- The tassels and ropes are thinner than his.
- The horns are simple curled tubes, not his ridged horns.
- The ceiling reads darker and more purple than his lantern-lit pink.
- The wooden crown ring is painted with the poles' wood, not his studded ring.
- The lanterns are smaller than his.
- The ground patch is bigger than his (12 m against about 9 m), with a seam at the front and back.
- His saddle, barrel, bundles and stones are not made.
- Up close, the felt beside the right door post looks a little smeared.

## Walking through it
- The walk starts on the grass 2.5 m in front of the door, so the whole door and the horns fit on a phone.
- Walk in: the door swings open into the room.
- The open door misses the lanterns and the hangings.
- Nothing hangs lower than 2.05 m over the floor, except at the wall.
- The ropes and pegs leave a clear path at least 1.2 m wide on each side of the door.
- The walk check ends with WALK CHECK PASSED.

## Timing
- Building the model: about 3.5 minutes.
- The sheet: about 2 minutes. The walk check: about 2 minutes.
- Helper's own check:
  - The first whole build, then the sheet looked at.
  - One round of fixes: ceiling, hangings, roll, door edge, ground, ropes and tassels.
  - Then the final build.

## Coordinator's check (Dec 9, 2026)

- Read the helper's sheet at full size, all of it, and took my own pictures: the ropes, rings and pegs from low
  behind, the eaves and a tassel close up, straight up at the crown, the wall's foot and a hanging from inside, and
  the felt beside the right door post. The gatehouse's faults are not here: the felt, the hangings, the door leaf and
  the ropes are solid and drawn from every side.
- Ran the walk check myself at phone size on `tents-viewer.html`: WALK CHECK PASSED (onto the grass, the door pushed
  open, in over the threshold, across the room until the wall stops you, out and back in by the buttons).
- Accepted without a second pass. It reads clearly as his tent, outside and in, and what is left is a matter of
  finish, not of anything broken.
- What I would still call weak, in order: the tassels (plain striped cones where his are soft and full); the ropes
  and pegs (pencil-thin ropes and small pegs where his are thick rope on chunky stakes); the ceiling, which is
  darker and more purple than his warm pink felt; the ground, a 12 m disc laid in rings that looks man-made from
  above; the horns, smooth where his are ridged.
- The door leaf is 1.45 m wide, wider than a house door. That follows his outside front view at the 6.0 m room size;
  it is a proposal like every other size.
- The 3D view inside the Claude app still cannot be drawn by the check here.


# The Fortune Tent (N2): the model

![His pictures beside the model](n2-the-fortune-tent-sheet.jpg)

The second of the four nomad tents, and the fifth building. His pictures: `art/n2-out-the-fortune-tent.png`, `art/n2-in-the-fortune-tent.png` and the pack in `art/refs/n2-the-fortune-tent/`. Made by Opus 5.5 at high effort: a first build, its own sheet check, one round of fixes; then the coordinator re-read the floor (see the check at the end). The script is `tools/ruins_01/n2_fortune_tent.py`.

## What was made
- A round fortune-teller's tent with a pointed top.
- One game model: `n2-the-fortune-tent.glb`.
- It has five parts:
  - **house:** the cloth wall (both faces), the doorway's sides, the valance with 11 tassels, the gold eaves ring, 11 gold posts outside, 12 brass posts inside, the tied-back curtains and their rod, the stone floor.
  - **roof:** the cone roof, the starry ceiling, 12 brass ribs, the crown ring with its painted disc, the gold cap and the moth.
  - **beads:** 11 strings of glass drops and bells in the doorway. You walk through them; a game can sway them.
  - **props:** 2 crook poles with lanterns, 9 guy ropes with brass pegs, 9 inside lanterns on brackets, 3 herb bundles, the star chart, the tie-back ropes and tassels.
  - **ground:** his round fringed carpet, and plain ground round it.
- There is no door leaf: the doorway is open between the curtains.
- All 11 lanterns glow, and so does the cloth near them. The crown disc glows faintly.
- It shares a page with the round tent: `tents-viewer.html`. Pick it by name at the top.
- Sheet: `n2-the-fortune-tent-sheet.jpg`.
- The smoking brazier by the door is one of the three objects, a separate item. It is not made.

## Numbers
- Detailed sculpt: 2,046,624 triangles.
- Game model: 47,459 triangles.
  - house 20,636 · roof 10,932 · beads 4,850
  - props 7,415 · ground 3,626
- File: 14.2 MB. Page: 42.0 MB (both tents).
- 6 texture sets.
- Sharpness, in texture pixels per metre:
  - outside wall 438, roof 710
  - inside wall 370, ceiling 333
  - floor 333, carpet 156, curtains 526
- Size. This is a proposal for you to confirm:
  - The room is 6.0 m across inside.
  - The cloth is 0.08 m thick.
  - The tent is 6.2 m across at its foot.
  - The wall leans out to the ground, so the room is 4.9 m across at the wall's top, 2.48 m up.
  - The eaves are 2.52 m up.
  - The gold cap starts at 3.84 m. The moth's wings reach 4.7 m.
  - Inside, the crown ring is 3.67 m up.
  - The doorway is 1.96 m wide and 2.24 m tall.
  - The curtains leave 1.04 m clear, up to 2.0 m.
  - The floor is 0.05 m up.
  - The carpet is 8.0 m across.
  - 9 guy ropes run to pegs 3.75 m out.

## How each picture was read
- **Four outside views:** these set the shape.
  - One ruler for all four: 87.7 pixels a metre.
  - That ruler makes the room 6.0 m across.
  - The wall's lean was read row by row.
  - The roof was read from the eaves to the cap.
  - Each view paints the quarter facing it.
  - Posts, ropes, valance, doorway, lanterns and cap were first taken out of a copy, then the copy's light was evened.
  - Swags, tassels, posts and pegs are painted from his own.
- **Main painting:**
  - The two crook lanterns, the glass beads, the bells and the tie-back tassels.
  - The carpet, un-warped from the ellipse of its edge and of the tent's foot.
  - The plain ground is his plum background.
- **Four inside walls:** all four walls.
  - His brass posts land on the model's posts.
  - The star band and moon band keep his size.
  - His lanterns, herbs and star chart are modelled from his.
- **Empty room:** the stone floor, the starry ceiling (read between his ribs) and the round opening.
  - The floor is read ring by ring: each of his floor's rings is an ellipse in the picture.
  - The star medallion is taken whole.
  - From the medallion to the gold border, the near half is used for both halves.
  - Outside the border, his picture shows the big flagstones only near the door. That piece is repeated round the room, mirrored.
- **Furnished room:** the furniture is not part of it. Used only as a check.

## Where his pictures disagree
- Outside, the top is closed by the cap and moth. Inside, he paints an open sky. Inside, the ring is closed by a disc painted from his opening. It is a painted disc, not a hole.
- The outside wall leans out; his inside walls are upright. The outside wins; the inside posts follow the lean.
- The empty room's back wall has 5 panels; the four-walls sheet has 3 bays. The four-walls sheet is used.
- The inside pictures are drawn bigger than the tent. They are fitted to the 6.0 m room.
- The beads: the main painting is followed. 11 strings, down to 0.55 m above the floor.
- His curtains meet too low to walk through. They are opened to leave 1.04 m clear.
- His crook lanterns stand 0.9 m from the door's middle. They are moved out to 1.42 m, poles at 1.82 m, to keep the path clear.
- The moth shows open wings to every view. The model's wings face the front.

## What still doesn't match (honest list)
- The floor's outer flagstones are one piece of his picture repeated round the room, so the same stones come round again.
- The roof has a jagged zig-zag patch on the gore above the door.
- Seen from above, one side of the carpet's edge is smeared.
- The tassels are smooth spindles on the game model, not threads.
- The herb bundles are small and dark.
- The crook lanterns are a little smaller than his.
- The curtains are narrow strips, so the doorway looks squarer than his.
- The bead glass is pinker and browner than his lilac.
- The ropes are pale gold.
- The inside velvet is darker than his.
- One dark smudge on the inside wall where his lantern was taken out.
- The fringe is darker than his gold.
- The game model is 47,459 triangles, a bit over 45,000.

## Walking through it
- Start: on the plain ground, 4.5 m in front of the doorway.
- From there, the whole doorway, both lanterns and the valance fit on a phone.
- Walk across the carpet, between the lanterns, through the beads and into the room.
- Nothing hangs below 2.0 m in the path. Ropes and pegs are 60° or more from the door.
- The walk check passed.
- The round tent and the three ruins still pass theirs.

## Timing
- Sculpt and bake: about 4 minutes a build (2 full builds).
- Work spread over two sessions (one context break), with a first sheet check and one round of fixes.

## Coordinator's check (Dec 9, 2026)

- Read the helper's sheet at full size and took my own pictures: the same angle as his painting, straight above,
  low behind, the doorway from outside and inside, the room from the doorway, the floor, straight up at the ceiling,
  the valance from below, the star chart. Thin parts are solid and drawn from every side.
- One fault I would not accept: the stone floor was smeared into rings, with real paving only in a strip down the
  middle. His floor picture is not a true perspective, so the one camera fitted to it could not flatten it. I
  changed `floor_cr` in the script to read the floor ring by ring (five of his rings measured as ellipses), rebuilt,
  and looked again: the medallion, the rings of paving, the gold border and the outer flagstones are all there.
- Ran the walk check myself on the final files: WALK CHECK PASSED for the Fortune Tent and the Herders' Round Tent.
  The check's "wall stops you" step turns into the doorway's side here, so I also looked at the room from the middle.
- The other four buildings' manifest entries are unchanged.
- What I would still call weak, in order: the bead glass (chunky brown-pink lozenges close up, where his are small
  lilac drops); the jagged patch on the roof above the door; the tassels; the doorway squarer and more open than
  his; the velvet darker than his.
- A change of mine to the shared viewer for this tent, re-checked on all five buildings: a building can name parts
  the walker passes straight through (`walk.pass_through`), used here for the beads.
- The 3D view inside the Claude app still cannot be drawn by the check here.
