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
