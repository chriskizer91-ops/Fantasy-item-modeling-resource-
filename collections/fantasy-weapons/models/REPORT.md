# Fantasy Weapons, batch 1: report

Made Dec 8, 2026, with Opus 5.5 at high effort, from the two pictures Christopher picked: **R1 The Highland Claymore** and
**02 Peat-Cutter's Hook Knife**. Written by the helper that built them; saved here by the coordinator, whose check is at
the end. The method is the one in `docs/technique.md`, and the scripts are in `tools/fantasy_weapons_01/`.

![His pictures beside the game models](models-sheet.jpg)

## What was made

| Item | Sculpt | Game model | File | Size (proposal) | Origin |
|---|---:|---:|---:|---|---|
| The Highland Claymore | 2,829,462 triangles | 8,714 (blade 1,800, hilt 6,914) | 683 KB | 140 cm from the point to the pommel. A 97 cm blade, a 24 cm grip, quillons 42 cm across, 5.3 cm deep at the pommel. | The middle of the grip, between the hands. The blade points up (+Y). The flat faces +Z, and the edges face +X and -X. |
| Peat-Cutter's Hook Knife | 2,643,126 | 7,024 (blade 2,200, hilt 3,168, charm 1,656) | 758 KB | 26 cm from the top of the hook to the end of the pommel cap, without the charm. The chain and lantern reach 8 cm from where they hang. 4.1 cm deep. | The middle of the grip. The blade points up (+Y). The hook curls over toward +X, so its cutting edge faces +X. His painted side faces -Z. |

All the files are in `collections/fantasy-weapons/models/`:
- **Game models:** `r1-the-highland-claymore.glb` and `02-peat-cutters-hook-knife.glb`.
    - Each has a 1024 px colour picture (JPEG quality 85) and a 1024 px normal map (JPEG quality 80).
    - The knife also has a 1024 px glow map. Only the lantern's flame and glass glow.
    - **Named parts, for live effects:** each GLB has a root node named after the item. Under it, `blade` is the blade
      alone and `hilt` is everything else. On the knife, `charm` is the chain and lantern; its own origin is the top of
      the chain where it hangs from the cap, so it can swing. All parts share one material.
- **`manifest.json`:** the same fields as the ritual-items manifest, every size marked "proposal": true. It also has
  `blade_base` and `tip` points, `blade_length_m`, `blade_half_width_base_m` and `grip_point`; for the claymore,
  `blade_thickness_base_m` and `langet_end_m`; for the knife, `blade_curve_m` (16 points along the middle of the curved
  blade, base to tip) with its length, and `charm_pivot` and `charm_rest_direction`.
- **`cutouts/`:** both pictures with see-through backgrounds. Checked on green: no halos. The claymore's eight ring
  openings stay open.
- **`models-sheet.jpg`** (1080 x 2158 px): for each item, his picture beside the model from the same angle, then front,
  side, back, end-on (from the tip) and three-quarter views, then the numbers.
- **`effects-viewer.html`:** both weapons in one offline phone page (3.2 MB), with Plain, Shadow and Fate (see `effects/`).
  The lantern hangs and sways, and the knife opens on his painted side. Previews, left to right Plain, Shadow, Fate
  charging, Fate releasing: `effects-preview-r1-the-highland-claymore.jpg`, `effects-preview-02-peat-cutters-hook-knife.jpg`.

### Blade points (metres; the grip point is 0,0,0)

| Item | blade_base | tip | Blade length | Half-width at the base |
|---|---|---|---:|---:|
| Claymore | 0, 0.2147, 0 (top of the rain guard) | 0, 1.1869, 0 | 0.972 | 0.036 |
| Hook knife | -0.0017, 0.0824, 0 (where the blade leaves the bolster) | 0.0601, 0.1559, 0 | 0.096 straight; 0.184 along the curve | 0.0089 (the blade's narrow neck) |

## How each picture was read

**The Highland Claymore.** The picture was turned 123.5 degrees so the blade points up. Then each part was built:
- **Blade:** straight and double-edged, sharp on both sides with a low middle ridge, 7.4 mm thick at the hilt and
  thinning toward the point. The painted blade leans 0.4 degrees and wobbles by 2 px, so the outline was made exactly
  symmetric round a fitted straight line, with the width read row by row, and the model was turned upright. A short
  fuller runs up the middle from the hilt for 20 cm and ends in a point. The hammered surface is raised from the picture.
- **Langets and rivets:** two iron strips with rounded tops, either side of the fuller, each with two brass rivets. The
  back face gets the same strips and rivets.
- **Rain guard:** the leather cuff, read row by row, flaring toward the guard, flattened to 0.42 of its width.
- **Quillons:** one bar about 1.1 cm thick, its outline read off the picture. The left arm is painted higher than the
  right, and is kept that way.
- **Quatrefoils:** each is four real rings (2.2 cm across, 3 mm iron) round a small boss. The ring positions and sizes
  come from the eight openings in the picture. The openings are open.
- **Block, ferrules and grip:** turned round the grip's centre line. The twisted wire is raised from the picture.
- **Wheel pommel:** 7.4 cm across and 2.3 cm thick, with a raised ring and a domed boss, painted from where the picture
  shows them. The painted face is slightly oval, because it is seen a little from above.

**Peat-Cutter's Hook Knife.** The picture was turned 108.2 degrees clockwise so the blade points up. The chain and
lantern were read in the original picture, where the lantern hangs straight down. Then each part was built:
- **Blade:** the fern-frond hook, sharp only on the inside of the curve (found as the empty "mouth" inside the blade's
  outline); everything else is a rounded spine, 2.3 to 4.6 mm thick.
- **Fiddlehead and leaves:** the spiral fiddlehead stands 3.6 mm proud of each face. The fern leaves, moss and coil are
  raised from the picture.
- **Bolster:** the plum, leaf-tooled socket is a thick rounded piece whose top follows the gold scroll.
- **Collar and grip:** the gold collar is turned. The grip is turned bark-textured wood. The plum leather band and the
  green braided cord are raised from the picture.
- **Pommel cap:** the outline and curls are a rounded piece, with a turned cup inside where it wraps the grip's end.
- **Chain:** six oval links, alternately face-on and edge-on, as painted.
- **Lantern:** turned round its own axis (tilted 3 degrees in the painting), as wide as the picture shows it row by row.
  The gold bars are raised. The glow is read from how green and bright each point of the picture is.
- **Turned to face +X:** the hook curls toward -X as painted. To make the cutting edge face +X, the finished model is
  turned half round, so his painted side faces -Z and the proof sheet looks at it from behind.

## What still doesn't match (honest list)

Only one side of each item is painted; the backs, sides and three-quarter views are worked out.

**All items**
- The viewer's warm light makes the claymore's steel look tan and its grip a little brown beside his grey-steel picture.
  The knife looks closer to his picture.

**Claymore**
- The picture's wheel pommel is seen slightly from above. The model's wheel faces straight out, so from his angle its
  edge band shows less than he painted.
- The langets are painted as two strips side by side on one face. A real claymore usually has one langet on each face;
  the model follows the painting, so it has four.
- The twisted wire is raised relief on the grip, not a separate wire. Close up it reads as ridged bands.
- The quillon bar's ends merge into the rings as painted. From the side the bar is a flat 1.1 cm strip.

**Hook knife**
- **Charm:** the knife is painted lying down with the lantern hanging below it, so in the model, standing blade-up, the
  charm sticks out sideways. The charm node can be swung to hang; the effects viewer does this.
- **Cords:** the braided green cords are relief on the grip, not separate cords. From most angles they look darker and
  flatter than his bright braids.
- **Grip-to-cap join:** a small pale patch where the cap meets the grip: his picture's blue rim light, painted on.
- **Pommel cap:** the curled lips are a rounded plate. From the side the cap is a plain rounded cup, not a scroll.
- **Back face:** the side away from his picture copies the painted side, so the fern pattern is mirrored there.
- **Picture's viewpoint:** the painting is in strong three-quarter perspective, with the grip nearer the viewer. It was
  treated as straight-on, so the grip end is a little thicker than the collar end, as painted.

**Weakest three:** the knife's cords (flat and dark next to his crisp braids), the claymore's pommel (it faces straight
out where his is turned), and the knife's charm sticking out sideways at rest.

## Time

- Reading the pictures and building the claymore: about 15 minutes, including the pommel fixes.
- Reading the pictures and building the hook knife: about 10 minutes.
- Fixes, sheet, manifest, checks and this report: about 15 minutes.
- Computer time: each model builds in 15 to 20 seconds, and the whole batch rebuilds in about 45 seconds (`run_all.sh`).

## What was used

- python3 with numpy, scipy, scikit-image and Pillow; trimesh, fast-simplification, xatlas, pygltflib and manifold3d.
- Headless Chrome with three.js, read from his Cast of Five repo, which was not changed. No Blender.
- The million-triangle sculpts stayed in memory and in `/home/claude/work/fw01/`.

## The coordinator's check (Dec 8, 2026)

- Looked at `models-sheet.jpg` at full size: each model plainly reads as his picture from his angle and from the
  other sides. The claymore's ring openings are open; the knife's curl, fiddlehead, chain and glowing lantern are there.
- Read the GLBs: the parts are named `blade` and `hilt` (and `charm`), as the effects need.
- The manifest's numbers match the table above. Not re-measured: the sculpt triangle counts, which are the helper's.
- All sizes and origins are proposals until Christopher confirms them.
