# Fantasy Weapons, batch 1: report

Batch 2 (spear, glaive, axe, staff) is further down this page.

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

---

# Fantasy Weapons, batch 2: report

Made Dec 8, 2026, with Opus 5.5 at high effort: one of each weapon type that had no model yet. Christopher asked for
"one of each weapon type that hasn't been 3D modeled yet"; the coordinator chose **18 The Heron Queen's Spear**,
**M7 The Witching Hour** (a glaive), **P1 Plain Bearded Axe** and **R19 The Gnarled Oak Staff**. Four helpers built
them at the same time, one weapon each. Each wrote its own part of this report; the coordinator saved it here, and the
coordinator's check is at the end. The scripts are in `tools/fantasy_weapons_02/`.

![His pictures beside the game models](models-sheet-2.jpg)

## What was made

| Item | Sculpt | Game model | File | Size (proposal) | Origin |
|---|---:|---:|---:|---|---|
| The Heron Queen's Spear | 2,963,174 triangles | 8,504 (blade 1,498, hilt 4,608, charm 2,398) | 844 KB | 200 cm from the point to the tip of the butt spike. A 43 cm head, a shaft 4.2 cm thick (as painted), feathers reaching 30 cm down from the binding and spreading 24.5 cm across. | The middle of the corded stretch between the second and third silver bands, 110 cm from the point. The point is up (+Y). The flat of the head faces +Z (his painted side). The feathers (`charm`) hang from the binding under the pearls. |
| The Witching Hour | 2,935,210 triangles | 8,994 (blade 1,598, hilt 5,818, charm 1,578) | 882 KB | 200 cm from the point to the end of the pommel, keeping his proportions: 47 cm of bare steel above the gold (49 cm along the curve), a 19 cm clock, a 5 cm thick shaft, a 28 cm laced wrap. 48.6 cm wide with the cogs and ribbon. | The middle of the plum laced wrap (the main hand). The blade points up (+Y), and the cutting edge faces +X. His painted side faces -Z. The ribbon and key (`charm`) hang from the knot under the clock. |
| Plain Bearded Axe | 2,340,352 triangles | 6,420 (blade 3,496, hilt 2,924) | 585 KB | 80 cm from the top horn to the butt. Head 26.2 cm from edge to poll, cutting edge 25.9 cm point to point (32.6 cm along the curve), eye and poll 4.5 cm thick, haft 5.6 x 3.8 cm at the head and 4.6 x 3.7 cm low down. | On the haft 4.5 cm above the rope wrap, where the middle of the hand sits. The haft is upright (+Y), head at the top. The cutting edge faces +X. His painted side faces -Z. |
| The Gnarled Oak Staff | 2,446,252 triangles | 8,394 (blade 4,682, hilt 3,712) | 752 KB | 175 cm from the top of the crown to the bottom of the iron cap. The crown is about 28 cm across and 9 cm deep; its ring of wood is up to 6.4 cm thick round an opening about 10 cm across. The shaft is 6 to 8 cm thick, as painted. | The middle of the shaft 118 cm above the foot, about chest height for a walking staff. The crown is up (+Y), and its opening faces +Z (his painted side). On a staff the `blade` part is the crown. |

All the files are in `collections/fantasy-weapons/models/`:
- **Game models:** `18-the-heron-queens-spear.glb`, `m7-the-witching-hour.glb`, `p1-plain-bearded-axe.glb` and
  `r19-the-gnarled-oak-staff.glb`.
    - Each has a 1024 px colour picture (JPEG quality 85) and a 1024 px normal map (JPEG quality 80).
    - The glaive also has a 1024 px glow map: the clock hands, a little of their halo, and a glint on the heart.
    - **Named parts, for live effects:** `blade` is the striking part (spear head, glaive blade, axe head, the staff's
      crown), `hilt` is everything else, and `charm` is what hangs (the spear's feathers, the glaive's ribbon and key),
      with its own origin where it hangs.
- **`manifest.json`:** now six weapons. Every size is marked "proposal": true. Each has `blade_base`, `tip`,
  `blade_length_m`, `blade_half_width_base_m` and `grip_point`; the glaive and the axe also have `blade_curve_m`.
- **`cutouts/`:** the four pictures with see-through backgrounds.
- **`models-sheet-2.jpg`:** for each item, his picture beside the model from the same angle, then five more views and
  the numbers. His picture keeps its shape (it is padded to a square, not squashed).
- **`effects-viewer.html`:** all six weapons in one offline phone page (7.3 MB), each in Plain, Shadow and Fate. The
  page now fits each weapon between the title and the buttons, so a 2 m spear fills the screen. Previews, left to right
  Plain, Shadow, Fate charging, Fate releasing: `effects-preview-<id>.jpg`, one per weapon.

## Each weapon

### 18 The Heron Queen's Spear

Blade points (metres; the grip point is 0,0,0): blade_base 0, 0.6654, 0 (top of the gold collar); tip 0, 1.0992, 0;
length 0.434; half-width at the base 0.050 (across the barbs). The feathers hang from 0, 0.5908, 0, straight down.

**How the picture was read.** The picture was turned 41.96 degrees clockwise so the point is straight up. Then each part
was built:
- **Head:** a long leaf-shaped point of pearly steel. It is double-edged with a middle ridge, 1.6 cm thick at its base
  and thin at the edges. The outline is exactly as painted, with the two back-swept barbs: a short corner with a crescent
  curve on the left, a longer hook with a notch on the right. The pink, blue and gold sheen is paint from his picture;
  nothing glows.
- **Head angle:** the painted head leans 2.1 degrees off the shaft's line and sits 1 cm to its right. It was built and
  painted as drawn, then turned and moved onto the shaft's line so the spear is straight.
- **Gold leaf fitting:** raised from the picture's gold, on the blade and on the engraved silver socket neck.
- **Collar and pearls:** two gold rings with an engraved band between them. Twelve pearls 2 cm across go round its foot:
  the six painted ones fit a ring 9 cm across exactly, and the six at the back copy them.
- **Feathers:** one thin feather skirt (3.6 mm) hanging from the binding, wide to the sides as painted and three
  quarters as deep front to back. Its outline comes straight from the picture, so the gaps between the feather tips, and
  between the feathers and the shaft, stay open. The back half copies the front. Barbs and quills are raised from the
  picture.
- **Binding:** the small gold leaves under the pearls, a short turned cone.
- **Shaft:** pale wood, turned, 4.2 cm thick. The teal cord crossing it in open X's (three stretches) is raised 4 mm
  from the picture's teal.
- **Wraps and bands:** each turned, as wide as the picture shows it row by row, with the braid, whipping and tooling
  raised. From the top: the plum braided wrap (it runs up under the binding), a gold leaf-tooled band, three engraved
  silver bands, the teal cord whipping, a gold band, the plum diamond-braided grip and the gold leaf-tooled ferrule.
- **Butt spike:** plain steel, four-sided, one edge toward the viewer.
- **Texture shared out by part:** the head, collar, pearls and feathers get more texture pixels per centimetre, and the
  long plain shaft fewer.
- **Colours taken before the relief is raised,** so the thin raised cords keep their bright teal.
- **Grip point (proposal):** the middle of the corded stretch between the second and third silver bands, 110 cm from the
  point and 90 cm from the butt. A spear this long is carried mid-shaft, and the painting frames this stretch with two
  bands and a cord. The plum braided grip near the butt reads as the back hand's place.

**What still doesn't match.**
- **Feathers:** one thin skirt, not separate plumes. From his angle and three-quarter it reads as a ruff. Straight from
  the side, the inner feathers show as thin curved strips, a little cage-like. The back half is a copy of the front, and
  the right-side feathers carry his picture's blue rim light.
- **Feather top:** where the skirt starts under the pearls it has a straight top edge, partly hidden by the pearls.
- **Head straightened:** it is turned 2.3 degrees and moved 1 cm compared with his painting.
- **Shaft:** 4.2 cm thick, as painted, which is thick for a real 2 m spear. A longer size (for example 240 cm) would
  give a 3.5 cm shaft.
- **Teal cords:** raised from the picture, not separate cords. The hidden half repeats the front's X's. At the exact
  side they look like loops.
- **Bands, wraps and butt spike:** the right side shows his picture's blue rim light.
- **Pearls:** close up they show as 10-sided beads.
- **Viewer light:** the warm light makes the pale silver-grey wood, the pearls and the pearly head look tan or golden
  beside his picture.

**Weakest three:** the feathers seen straight from the side, the copied hidden half of the corded shaft, and the
faceted, tan-looking pearls.

**In the three looks.** Shadow's smoke and motes hug the spear head only. Fate's glow, arcs and sparks sit on the head,
and the release ring is centred on it, about one and a half head-lengths across. The feathers hang straight down and
clear the shaft by 4.5 cm when they sway.

**Time.** Reading the picture about 15 minutes; building and five rounds of fixes about 30 minutes; effects check about
10 minutes. The model builds in about 30 seconds.

### M7 The Witching Hour

Blade points: blade_base 0.05, 1.1975, 0 (where the steel leaves the gold scrolls); tip -0.0742, 1.6471, 0; 0.466
straight, 0.489 along the curve; half-width at the base 0.041. The ribbon and key hang from 0.0798, 0.9794, 0 (top of
the knot); as painted they point along 0.696, -0.718, 0. Glow: the clock hands glow fully, their violet halo on the dial
a little, and the red heart glints faintly. The warm light along the blade's edge is paint.

**How the picture was read.** The picture was turned 43.85 degrees clockwise so the shaft stands straight up. The ribbon
and key were read in the original picture, where they hang straight down. Then each part was built:
- **Blade:** one big single-edged glaive blade. The long curved cutting edge has a ground bevel about 3 cm wide, and the
  last 10 cm of the back near the point are sharpened too. The rest of the back is a rounded spine, including the
  concave curve and the hooked shoulder above the clock. It is 6.4 mm thick at the base and 2.8 mm near the point, and
  carries on hidden under the gold scrolls and into the clock, so it is held. The faint painted glow round its outline
  was left out of its shape.
- **Gold scrollwork:** the scrolls that grip the blade's base and frame the clock form one rounded gold piece, including
  the little hook under the clock that the ribbon is tied to. It is thicker than the blade, so it sits proud on both
  faces.
- **Clock:** a round case. The parchment dial (16 cm across) sits a little below a rounded gold rim. The two hands are
  thin raised pieces and glow violet-white. The red heart is a small dome. The hour ticks are raised from the picture.
  The clock gets more than its share of the texture and the long shaft less, so the face stays crisp.
- **Cogs:** the two brass cog wheels behind the clock's upper right are a thin piece set a little behind it, with small
  round hubs. The eight gaps between the spokes are open.
- **Socket, shaft, bands, wrap, pommel:** all turned round one straight centre line fitted to the picture, as wide as
  the picture shows each row: the gold socket with its beaded ring, the near-black wood shaft in three lengths, four
  gold beaded bands, the plum leather wrap with its crossed lacing raised from the picture, and the bell-shaped gold
  pommel with its ball.
- **Charm:** the knot is a rounded lump round the hook. The key and its ring are a thin gold piece whose ring and
  trefoil openings stay open. The ribbon is two thin tails (2.6 mm, rounded edges), split along the gold edge line where
  the right tail crosses in front of the left. Each tail twists and swings in depth along its length, set at eleven
  points down each tail from how wide and how turned the band looks. Both faces are painted from the picture. The
  opening inside the left tail's curl is open.
- **Turned to face +X:** as painted, the cutting edge faces left. To make it face +X, the model is turned half round, so
  his painted side faces -Z and the proof sheet looks at it from behind.
- **Grip point (proposal):** the middle of the plum laced wrap, where the main hand goes. A second hand would go on the
  dark shaft about 57 cm above it, between the second and third gold bands.

**What still doesn't match.**
- **Ribbon:** each tail is a curved sheet shaped by eleven hand-read depth and twist points. Where the left tail really
  folds over itself at its curl, the model only twists it. From the side, the top of the left tail is a wide, slightly
  crumpled flap.
- **Charm at rest:** as with the hook knife, the charm is built as painted, so on the upright model it sticks out
  sideways until it is swung to hang; the effects page does that. To clear the shaft when it hangs, the right tail's
  lower half and the key lean 3 to 4 cm toward his painted side.
- **Colours in the viewer's light:** the steel looks warmer and browner than his blue-violet. The wood shaft is dark
  brown all round; his cold blue rim light on its edge was left out so it isn't copied round the back.
- **Clock back:** the back of the case copies the dial as a second face (hands and heart painted flat, mirrored), not a
  plain case back.
- **Scrollwork:** its sides are rounded but plain. A few small lavender patches show on its sides where his rim light is
  painted on the gold. The scrolls are one piece, not separate curls.
- **Cogs:** a flat piece without real teeth in depth. The hubs are simple domes.
- **Knot:** a smooth lump, not a tied bow.
- **Back face:** the side away from his picture copies the painted side, so the blade's mottling and the gold scroll
  paint are mirrored there.

**Weakest three:** the ribbon's left-tail curl (twisted, not truly folded over), the steel's colour in the viewer's warm
light, and the plain copied back of the clock.

**In the three looks.** In Plain the clock hands glow violet-white. Shadow's smoke, haze and motes sit on the curved
blade only. Fate's veins and violet sheen cover the blade, with arcs and sparks along its edges, and the release ring
spreads round the middle of the blade. The ribbon and key swing to hang straight down beside the socket; the closest
point to the shaft is 2.6 mm, nothing inside it.

**Time.** About 70 minutes of the helper's work, most of it on the ribbon and the clock; effects check about 10 minutes.
The model builds in about 30 seconds.

### P1 Plain Bearded Axe

Blade points: blade_base 0.1434, 0.4281, 0 (the beard's point); tip 0.0846, 0.68, 0 (the top horn's point). 0.259 m
straight, 0.326 m along the cutting edge. Half-width at the base 0.0061 (half the ground bevel). For an axe, the
"blade" points run along the cutting edge.

**How the picture was read.** The picture was turned 59.4 degrees so the haft stands exactly upright. Then each part
was built:
- **Head:** one piece of forged iron, its outline read off the picture. A long curved cutting edge runs from the top
  horn down to the beard's point. A deep hollow curve sits between the beard and the haft, and another sweeps from the
  top horn to the poll, so both corners hook. The bright ground bevel along the edge is 1.2 cm deep. The head is a
  wedge: under half a millimetre at the edge, about 3 mm behind the bevel, 4 mm in the beard and 9 mm near the neck.
  Then the neck swells into a 4.5 cm block, so the eye wraps right round the haft. The scratches are raised from the
  picture.
- **Poll:** the squared hammer block on the back. The picture sees it a little from the end and from below, so its end
  face and underside show as narrow strips. They are built as real flat faces and painted from those strips, not
  smeared from the edge.
- **Collar:** the socket's lower lip, a ring round the haft that stands just proud of the head's sides.
- **Stud:** the round amber stud near the neck, 1.4 cm across. It is a rivet, so the back has one too.
- **Haft:** dark oak, straight, as wide as the picture shows on each row. It tapers from 5.6 cm at the head to 4.6 cm.
  It is oval, and near the head it is shaped to fit the eye. The grain is raised from the picture.
- **Butt:** a flat cut end, painted from the oval face the picture shows.
- **Rope:** five real round turns of three-strand rope, the strands twisted in. Each turn crosses the front where his
  painted turn is, and the ends tuck under at the back.
- **Turned to face +X:** the edge faces -X as painted. The model is turned half round, so his painted side faces -Z and
  the proof sheet looks at it from behind.
- **Grip point (proposal):** on the haft 4.5 cm above the rope wrap: the middle of a hand whose little finger rests on
  the rope. A one-hand axe is held low, and the rope stops the hand slipping off.

**What still doesn't match.**
- **Viewpoint:** the picture looks at the axe from about 25 degrees below. It was treated as straight-on, so from his
  angle the butt's end face doesn't show and the end looks squared. The rope turns run straight across where his curve.
- **Rope:** in the viewer's light it reads darker and thinner than his pale, chunky wrap. The frayed fibres are not
  modelled.
- **Iron colour:** under the viewer's warm light it looks bronze-tan beside his cool grey.
- **Poll top:** the hidden top face copies iron from the cheek's edge, so it shows faint lengthwise streaks.
- **Haft thickness:** at 80 cm the painted haft is 4.6 to 5.6 cm across, thicker than a usual axe haft (about 3.2 cm).
  Either the axe is really bigger (about 110 cm) or the haft is painted chunky. That is his call.
- **Back stud:** the stud on the back cheek is not in his picture. It is added because a rivet goes through.
- **Release flash:** in Fate's release, the flash in the middle of the head is mostly hidden by the thick iron. The ring
  of light shows.

**Weakest three:** the rope (darker and thinner than his), the butt's end face not showing from his angle, and the
warm-tinted iron.

**In the three looks.** Shadow's smoke and motes hug the iron head only (edge, horn, beard, poll). Fate's glowing veins
cover the whole head, arcs and sparks run along the edge and poll, and the release ring spreads round the head. Nothing
reaches along the haft.

**Time.** Reading the picture and building about 25 minutes, including fixing a thinning step that swallowed the thin
blade; effects check about 6 minutes. The model builds in 23 seconds.

### R19 The Gnarled Oak Staff

Blade points (on a staff the "blade" is the crown, everything above the binding): blade_base 0.0173, 0.2548, 0 (the top
of the binding); tip 0.0173, 0.5697, 0; length 0.315; half-width at the base 0.045. The crown's opening is centred at
0.047, 0.394, 0.007 and is 0.101 across.

**How the picture was read.** His picture shows the staff leaning about 30 degrees. It was stood upright, and the slight
lean of the painted shaft (a quarter of a degree) corrected. Then each part was built:
- **Crown:** two heavy strands rise out of the shaft, one up the left and one sweeping up the right. They wrap round and
  merge into a thick ring of wood round a clean, nearly round opening about 10 cm across.
    - The ring is one rounded piece cut straight from the outline in his picture. At each point it is as thick as a
      round strand of that width, up to 6.4 cm, and it bulges a little toward the viewer round the opening.
    - The dark cracks between strands are filled and kept as grooves. The small black gap above the knot at the top
      right of the opening is filled too, so the opening is the clean round one he painted.
    - The thinner twigs with their cut stubs (the lattice on the left, the stubs at the top, the branch down the right)
      are a second layer of rounded pieces, each as thick as its own width. They sit 2 to 3.5 cm behind the ring,
      further back the further out they are, so from the side the crown is a rounded tangle.
    - The paint is his picture, projected straight on; the back is the front, mirrored. The bark grooves are raised
      from his light and dark, and the colours are taken before the grooves are raised, so the grooves keep their paint.
    - Hidden parts of the twigs take paint from their own wood nearby, not from the ring in front of them.
- **Binding:** the twisted wood carries straight through at its painted width; there is no collar. His grey-green strip
  shows in two places between the wire turns, so it is two thin strips lying on the wood, 1 mm proud. Five turns of
  copper wire, 5.4 mm thick, hug the wood and cross each other, fitted to the copper in his picture.
- **Shaft:** round, 6 to 8 cm thick as painted, keeping his bends, with a two-strand rope twist and two knot eyes
  swelling out.
- **Foot:** an iron cap 10 cm long with a flat end.
- **Nothing glows and nothing hangs.**
- **Grip point (proposal):** the middle of the shaft 118 cm above the foot, about chest height for a walking staff, on
  the slightly narrower stretch just above the shaft's first swelling.

**What still doesn't match.**
- **Bark:** it reads as many small grooves, softer than his few deep, crisp ones with strong highlights.
- **Ring:** the strands inside it are one merged body. They don't pass over and under each other in depth; the cracks
  between them are painted, with grooves raised from them.
- **From the side:** the ring is a rounded slab 6.4 cm thick with the twigs stepped behind it. His picture only shows
  the front, so the side is a proposal.
- **Wire:** the five turns only roughly follow his painted crossings, the lower two least well. The two strips are
  mostly a plain grey-green, not his rusty metal, and stand out more than his.
- **Opening:** 10 cm across, very slightly smaller than painted.
- **Shaft thickness:** 6 to 8 cm as painted, which is chunky for a hand. It can be slimmed if he prefers.
- **Effects:** they scale with the crown's 31 cm, not the staff's 175 cm, so they are small beside the whole staff.

**Weakest three:** the soft bark, the ring being one merged body rather than woven strands, and the approximate wire.

**In the three looks.** Shadow's smoke and motes sit on the crown only. Fate makes the whole crown glow violet with
veins and sparks, stopping cleanly at the binding, and the release flash is a bright ball with a ring of light in the
crown's opening.

**Time.** Two rounds. The first built the crown from round tubes traced along his picture; the coordinator sent it back
because it did not read as his thick ring (the tubes were the coordinator's instruction, and the wrong call). The second
round rebuilt the crown and binding. Each build takes about 50 seconds.

## For all four

- Only one side of each item is painted; the backs, sides and three-quarter views are worked out.
- The viewer's warm light makes steel, iron, pearl and pale wood look tan or golden beside his pictures. This shows on
  every weapon and is the viewer's lighting, not the paint.

## What the helpers found in the shared tools

Not fixed in the shared files yet; each helper worked round it in its own script.
- **Raised detail loses its colour in the bake** (`lib17.bake`): thin raised cords and grooves come out dark, because
  each texture point looks up the nearest sculpt point after the relief is raised. The spear and staff scripts take
  the colours before raising the relief. This is very likely why the hook knife's green cords are dark.
- **Thinning can swallow a thin blade** (`lib17.simplify`): taking the axe's million-triangle head down to 3,000
  triangles once left only the eye block. The axe script builds its game head from a coarse copy of the same outline.
- **Rim light smears round the back:** hidden sides that copy the picture's outermost pixels pick up his blue rim
  light. The spear paints round parts from a few pixels inside the outline.

## What was used

- python3 with numpy, scipy, scikit-image and Pillow; trimesh, fast-simplification, xatlas, pygltflib and manifold3d.
- Headless Chrome with three.js, read from his Cast of Five repo, which was not changed. No Blender.
- The million-triangle sculpts stayed in memory and in `/home/claude/work/fw02/`.

## The coordinator's check (Dec 8, 2026)

- **Looked at each helper's sheet and close-ups at full size, then at `models-sheet-2.jpg`.** The spear, the glaive and
  the axe plainly read as his pictures from his angle and from the other sides. The glaive's clock face is crisp, its
  cog gaps are open, and the spear's feather gaps are open.
- **Sent the staff back once.** Its first crown was thin tubes round an opening twice too big, with a wide collar for
  a binding. The second reads as his thick ring with a round opening. Still seen in the second: faint bluish lines in
  some of the crown's grooves (his rim light, painted in), and the two grey-green strips are plainer and more visible
  than his.
- **Rebuilt all four from their scripts** with `run_all.sh` (2 minutes 25 seconds). The spear's file came out byte for
  byte the same as the helper's.
- **Read the manifest:** the parts are named `blade`, `hilt` and `charm` as the effects need, and the numbers match the
  table above. Not re-measured: the sculpt triangle counts, which are the scripts' own.
- **Shot the effects page** for all six weapons in the four looks: no page errors, every weapon in frame on a phone
  screen, effects on the `blade` part only, charms hanging.
- **Changed after the helpers finished:** the family labels (Polearms, Axes, Staffs), the page's fit-to-screen, and the
  sheet keeping his picture's shape.
- **Questions for Christopher from this batch:** the axe's haft is 4.6 to 5.6 cm thick at 80 cm (is the axe bigger, or
  the haft just painted chunky?); the spear's shaft is 4.2 cm and the staff's 6 to 8 cm, both as painted; whether the
  spear and staff picked were the ones he wanted.
- All sizes, origins and grip points are proposals until he confirms them.

# Fantasy Weapons, batch 3: report (two weapons built from words, with no picture)

Made Dec 8, 2026, with Opus 5.5 at high effort. Christopher asked for an experiment: "verbally describe a weapon in
enough detail that an Opus 5.5 sub agent can 3D model something without a reference photo. Your decision on how it
looks you have full creative license for this I'm going to say two different items". The coordinator designed two
weapons in words (`../descriptions.md`): **D1 The Comet-Tail Falchion** and **D2 The Bell-Ringer's War Hammer**. Two
helpers built them at the same time, one each, from the description alone. Each wrote its own part of this report;
the coordinator saved it here, and the coordinator's check is at the end. The scripts are in
`tools/fantasy_weapons_03/`.

![The two models, each from both sides](models-sheet-3.jpg)

## What the experiment showed

- **It works.** A helper can build a weapon from words alone. Every size and count in both descriptions came back
  exact when the model was measured.
- **All sides are real.** A picture shows one side, and the rest is worked out. Here front, back, sides and end were
  each built and painted.
- **Words can be wrong in ways a picture cannot.** Each first description had five places that could not be built as
  written (listed under each weapon). The helpers built the nearest sensible thing and said so. Both descriptions
  are now corrected to what was built (version 2).
- **The surface is the hard part.** The falchion's first build was exact and plain, like a technical drawing, and its
  crystal looked like fluted metal. It went back once for a richer finish. A picture carries wear, shine and grain
  for free; words have to ask for each.
- **Still short of his painted pictures:** metal is matte (the game model has one material, so nothing can shine more
  than anything else), and the viewer's warm light turns the steel tan and the bronze orange. The baked colours
  themselves match the description's colour codes.
- **Time:** the falchion about 80 minutes plus 45 for its second round; the hammer about 75 minutes. A picture-based
  weapon in batch 2 took 25 to 60 minutes.

## What was made

| Item | Sculpt | Game model | File | Size (proposal) | Origin |
|---|---:|---:|---:|---|---|
| The Comet-Tail Falchion | 2,853,874 triangles | 6,604 (blade 2,456, hilt 4,148) | 524 KB | 78 cm from the point to the crystal's point: blade 60 cm (3.8 cm wide at the guard, 5.6 cm at its widest), guard 12 cm across, grip 10.4 cm, pommel 4.2 cm. 12.0 x 78.0 x 3.3 cm. | The middle of the grip. The blade points up (+Y), the cutting edge faces +X, the front face +Z. |
| The Bell-Ringer's War Hammer | 2,989,756 triangles | 7,600 (blade 2,388, hilt 3,564, charm 1,648) | 610 KB | 68 cm from the top spike's point to the bottom of the pommel ring; the small bell hangs 9.1 cm below. Head 19.7 cm from the beak's point to the bell's face; bell 7.5 cm long and 5.6 cm across the lip. 19.7 x 77.1 x 5.6 cm. | The middle of the leather grip. The head is up (+Y), the bell's face points +X, the beak -X, the langets face +Z and -Z. The thong and small bell (`charm`) hang from the pommel ring. |

In `collections/fantasy-weapons/models/`:
- **Game models:** `d1-the-comet-tail-falchion.glb` and `d2-the-bell-ringers-war-hammer.glb`, each with a 1024 px
  colour picture and a 1024 px normal map. The falchion also has a glow map (the crystal pommel).
- **Named parts:** `blade` is the falchion's steel and the hammer's whole head; `hilt` is the rest; the hammer's
  `charm` is the thong and small bell.
- **`manifest.json`:** now eight weapons. The two new entries are marked `"described": true`.
- **`models-sheet-3.jpg`:** each model from one side and the other, then five more views and the numbers.
- **`effects-viewer.html`:** all eight weapons (8.9 MB), each in Plain, Shadow and Fate; previews in
  `effects-preview-<id>.jpg`.

## Each weapon

### D1 The Comet-Tail Falchion

Blade points (metres; the grip point is 0,0,0): blade_base 0, 0.08, 0 (top of the guard, middle of the blade); tip
-0.006, 0.68, 0; 0.600 straight, 0.602 along the middle of the blade; half-width at the base 0.019. Glow: the crystal
pommel.

**How the description was read** (version 2).
- **Blade:** drawn from formulas. The spine is straight for 44 cm. The edge swells from 3.8 to 5.6 cm wide at 44 cm,
  then follows one arc of about 32 cm radius to a sharp point (about 30 degrees), 60 cm up and 1.3 cm in from the
  spine line. The clip dips 4 mm and is sharpened. The faces fall evenly from the spine (6 mm, 4 mm at 44 cm, 1.7 mm
  near the point) to a brighter 9 mm ground band. The groove, tail lines, star and hole bevels are cut into both
  faces. Five open holes (14 to 4 mm), with a flush brass ring round the biggest. The blade sits 4.5 mm deep in the
  guard's slot.
- **Guard:** one brass piece: a 4.4 x 2.2 x 2.7 cm block with softened corners and an 8 mm star on each face. Two arms
  leave its sides, tops level with its top, and taper in an S (right end 1.6 cm down, left end 1.6 cm up) to 1.2 cm
  balls, 12 cm across.
- **Grip:** a pebbled midnight-blue leather barrel with a raised twisted silver wire: 11 turns, 0.5 mm proud. Two
  beaded brass rings.
- **Pommel:** a brass cup flaring to 3.3 cm, four claws on the corners of an eight-sided crystal point. Its faces
  alternate light and deeper ice blue with near-white corner lines. It glows evenly, strongest at the cup.
- **Colour:** made by rules from the codes, on every side, each face of the blade its own: brush lines, patina and
  rubbed patches, a forge-grey spine, nicks and an oily bloom on the steel; cast pits, dark inside corners, bright
  worn corners and dings on the brass; a smoother palm patch on the leather; soft shadows in the joins.

**Measured against the description:** 78.00 cm overall; blade 60.00 cm; 3.82 cm wide at the guard and 5.60 at 44 cm;
point 60.00 up and 1.30 in; clip dip 4.00 mm; spine 5.93, 3.97 and 1.73 mm; groove 7.0 mm wide, 1.20 deep, from 3.01
to 33.99 cm; five holes at their heights and sizes, all open; tail lines 3.00 mm clear, meeting at 30.0 cm; stars
9.0 and 8.0 mm; guard block 4.40 x 2.2 x 2.70 cm, 12.00 cm across the arms; grip 10.4 cm; 11 wire turns; cup lip
3.30 cm; crystal 3.0 cm with eight flat faces. Unlit, the steel's baked colour is 154, 162, 173 against the code's
154, 163, 173.

**Where the first description could not be built** (the coordinator's errors, corrected in version 2):
1. The edge "like a quarter of a circle" cannot reach the stated point. Now: one arc of about 32 cm radius.
2. The guard block was narrower (2.6 cm) than the blade it holds (3.8 cm). Now 4.4 cm.
3. The block was thinner (1.6 cm) than the ring under it (2.5 cm). Now 2.7 cm.
4. The cup (2.6 cm) was smaller than its crystal (3.0 cm). Now it flares to 3.3 cm.
5. "2 mm thick just before the point" is impossible where the two ground bands meet. Now about 1.7 mm.

**What the helper had to decide** (the description was silent): how the edge swells (a smooth curve); the clip's
curve; the tail lines' curve (straight lines would touch the smallest hole); the brass ring just outside the big
hole's bevel; the stars as an outline with eight rays; the wire as two twisted strands; pebble size; the palm patch
on the spine side; the crystal's corners facing front, back and sides; the claws' size; the arms centred front to back
on the block; the width of the crystal's corner lines.

**What doesn't match.**
- The leather palm can't be truly shinier, nor the crystal look deep: the model has one roughness everywhere.
- The crystal's corner lines merge into a small pale tip at the point.
- Fine engraving is crisp but only about two texture dots wide; the plain middle of the blade has the least texture,
  so its brush lines are faint.
- Steel looks tan and brass very yellow in the viewer's warm light.
- The brass is still fairly even at sheet size; its pits and dings only show in close-ups.

### D2 The Bell-Ringer's War Hammer

Blade points (metres): blade_base -0.1042, 0.452, 0 (the beak's point); tip 0.093, 0.474, 0 (the middle of the
striking face); length 0.198; half-width 0.021 (the bell's waist). The charm hangs from 0, -0.132, 0, straight down.
On a hammer the effect's line runs through the head.

**How the description was read.**
- **Iron block:** 3.6 x 4.4 x 3.4 cm with 3 mm bevels, covered in shallow hammer dimples, a domed rivet on each side.
- **Bronze bell:** a turned shape lying on its side, 7.5 cm long: 3.4 cm across at the block, a 4.4 cm shoulder, a
  4.2 cm waist, flaring to a rounded lip 5.6 cm across. The mouth is closed by a striking face set 4 mm inside the
  lip, domed, with a raised four-pointed star. Two bead lines, and between them twelve curling wave crests cut in.
- **Beak and spike:** a four-sided iron beak 9 cm long along its curve, its point 2.2 cm lower than its base; a
  straight 5 cm top spike with a square collar.
- **Haft:** pale ash, oval 2.9 x 2.5 cm, 54 cm showing; two iron langets 14 cm long, three rivets each.
- **Grip and pommel:** an iron ring, 16 cm of oxblood leather in 11 stepped turns, an iron ring; a flaring iron cap; an
  open iron ring 2.4 cm across on a short forged foot.
- **Charm:** a 4 mm oxblood thong looped through the ring with a knot, 7 cm long, bound at the bottom to a small
  bronze bell 2.0 cm tall, open and dark inside, with a clapper.
- **Colour:** by rules from the codes: mottled bronze, bright on the lip, beads, star and shoulder, thin green in the
  wave grooves; dimpled iron, worn lighter on bevels, corners and rivets; ash with straight grain, darker near the
  grip; leather darker in the steps.

**Measured against the description:** block 3.6 x 4.4 x 3.4 cm; bell 34, 44, 42 and 56 mm across at 0, 15, 45 and
75 mm; lip 6 mm; face inset 3.99 mm, domed 1.99 mm; star ridges 2.0 mm tall and 5.06 mm wide; beads 1.51 x 1.92 mm at
22 and 38 mm; 12 crests 0.60 mm deep; beak 90 mm with a 22 mm drop; spike 5.0 cm; langets 14 cm x 14 mm x 2.5 mm with
rivets at 30, 60 and 90 mm; 11 turns; cap 22 mm tall flaring to 33 mm; ring 24 mm of 4 mm bar; thong 7.0 cm; small
bell 20 x 18 mm. Unlit, the bronze's baked colour is 161, 114, 57 against the code's 169, 119, 58.

**Where the first description could not be built** (the coordinator's errors, corrected in version 2):
1. A round collar 2.0 cm across cannot go round a 1.6 cm square spike (its corners are 2.26 cm apart). Built square.
2. Eleven turns of a 1.4 cm strap in 16 cm is 1.45 cm a turn: the turns cannot overlap. Built as a wider strap.
3. The bell hanging "12 cm further" did not add up: 7 cm of thong and a 2 cm bell is about 9 cm.
4. The bell's root (3.4 cm) is as wide as the whole block, so it covers the block's bevels on that face.
5. A "tiny" loop on the small bell has to pass a 4 mm thong. Built with a 4.4 mm opening.

**What the helper had to decide:** the star's ridges widen toward the middle (so they read as a star, not a cross);
the design of the wave crests; the beak's square section, its length measured along the curve; the haft's swell
fading out 7 cm above the grip; the langets' 2 cm points; a short forged foot joining the ring to the cap; a binding
on the thong and a clapper in the small bell.

**What doesn't match.**
- The bronze is matte and orange in the viewer, not "bright worn bronze": one material for the whole model, and the
  warm light.
- The thong reads as a twisted cord, not a three-strand braid.
- The hammer dimples and the wood grain are faint at sheet size; two hairline marks show on the bell in close-up.
- Shadow's smoke drifts along the head toward the bell, because the effect follows the line from beak to face. An
  option in the shared effects code to drift upward instead would fix it; not made.

## What the helpers found in the shared tools

Not fixed in the shared files; each worked round it in its own script.
- **One material for the whole model** (`lib17.write_glb_nodes`): no part can be shinier or more metallic than
  another, and there is no roughness map. This is the main reason metal and crystal look flat.
- **Flat faces on exact grid planes break apart** when a shape is turned into a mesh; shifting the grid a little
  avoids it.
- **Thinning stops after four rounds** (`lib17.simplify`), and **the bake looks colours up on the raised surface**
  (`lib17.bake`): both as in batch 2.

## What was used

- python3 with numpy, scipy, scikit-image and Pillow; trimesh, fast-simplification, xatlas, pygltflib and manifold3d.
- Headless Chrome with three.js, read from his Cast of Five repo, which was not changed. No Blender.
- No picture of any kind. The sculpts stayed in memory and in `/home/claude/work/fw03/`.

## The coordinator's check (Dec 8, 2026)

- **Looked at each helper's sheet and close-ups at full size, then at `models-sheet-3.jpg`.** Both read as their
  descriptions from every side. Falchion: the five holes are open and shrink toward the grip, the brass ring is round
  the biggest, the tail lines meet below the last hole, the guard is an S with the block wider than the blade, the
  wire winds round the blue grip, and the crystal reads as a cut stone with light and deeper faces. Hammer: the bell
  with its wave band, bead lines and raised star, the curved beak, the spike on its square collar, the riveted
  langets, the stepped red grip, the open ring, and the thong with its knot and small open bell.
- **Sent the falchion back once.** Its first build was exact and plain: flat steel, flat brass, a crystal like fluted
  metal. The coordinator corrected the description (version 2) and asked for the finish. The second build has
  patina, brush lines, a bright ground band, worn brass corners and a faceted crystal.
- **Accepted the hammer as first handed back,** with the weak spots listed above.
- **Measured both files independently:** falchion 12.0 x 78.0 x 3.3 cm, blade 3.82 cm wide at the guard and 5.60 cm at
  44 cm; hammer 19.7 x 77.1 x 5.6 cm, bell lip 5.6 cm across, small bell's bottom 9.1 cm below the ring. They match
  the helpers' numbers. Not re-measured: the sculpt triangle counts and the fine sizes (engraving depths, bead sizes),
  which are the helpers' own measurements.
- **Rebuilt both from their scripts** with `run_all.sh` (1 minute 18 seconds). Both files came out byte for byte the
  same as the helpers'.
- **Shot the effects page** for all eight weapons in the four looks: no page errors, every weapon in frame on a phone
  screen, effects on the `blade` part only, the hammer's bell hanging straight down, the falchion's crystal glowing in
  Plain.
- **Changed after the helpers finished:** the falchion script's opening notes (they still described version 1), the
  hammer's size note, and the description of the hammer (version 2).
- **Not Christopher's pictures.** These two are the coordinator's designs under his "full creative license". Every
  shape, size, colour and origin is a proposal; he has not seen or approved them yet.

# Fantasy Weapons, batch 4: report (the six knives)

Made Dec 8, 2026, with Opus 5.5 at high effort. Christopher said: "Let's continue starting with The rest of the knives
first". The coordinator read that as the six knife pictures that had no model yet: **01 Faire Cutler's Knife**,
**04 Owl-Hush Knife**, **P4 Plain Lantern Hanger**, **R4 The Broken-Back Seax**, **R5 The Ironwood Camp Knife** and
**R6 The Mountain Kukri**. (The two daggers and the messer are left for the next round unless he says they count as
knives.) Six helpers built them at the same time, one knife each. Each wrote its own part of this report; the
coordinator saved it here, and the coordinator's check is at the end. The scripts are in `tools/fantasy_weapons_04/`.

**Changed since (same day):** after he saw these six, five of them were changed (the Owl-Hush Knife is now 32 cm, the
seax 36 cm and the kukri 40 cm; round grips became oval; the Lantern Hanger's mark is on both sides) and three more
knives were built. What follows is the first round as it was handed back; where the two differ, the **second round**
section after it is the one that matches the files, and the sheet below shows these six as they are now.

![His pictures beside the game models](models-sheet-4.jpg)

## What was made

| Item | Sculpt | Game model | File | Size (proposal) | Origin |
|---|---:|---:|---:|---|---|
| Faire Cutler's Knife | 2,637,924 triangles | 8,551 (blade 2,018, hilt 4,837, charm 1,696) | 702 KB | 24 cm from the point to the end of the handle. The blade is 12.1 cm from the bolster to the point, 3.1 cm wide and 3 mm thick at the spine. The handle is 10.3 cm long, 3.3 cm tall at the grip and 2 cm thick; the bolster is 2.1 cm thick. The ribbon hangs about 7.6 cm below the knot. | On the handle's centre line half way between the bolster and the end of the handle, by the middle pin. The point is up (+Y) and the cutting edge faces +X. His painted side faces -Z. The knot and tails (`charm`) hang from the middle of the knot. |
| Owl-Hush Knife | 2,789,958 triangles | 7,742 (blade 1,300, hilt 5,116, charm 1,326) | 813 KB | 27 cm from the point to the bottom of the owl's head; the feathers are extra. Blade 14.6 cm long, 2.3 cm wide at the guard, 4.4 mm thick. Wings 6.9 cm across and 7 mm thick. Grip 1.8 to 2.1 cm across the bark (as painted). Owl head 2.9 cm. Feathers 4.8 cm. | On the grip's centre line halfway between the bronze ferrule and the neck wrap, the middle of the strapped grip. The point is up (+Y). The flat of the blade faces +Z (his painted side), and the gold-lit edge faces +X. The cords, beads and feathers (`charm`) hang from the knot on the neck. |
| Plain Lantern Hanger | 2,442,924 triangles | 7,898 (blade 2,000, hilt 5,898) | 615 KB | 45 cm from the point to the end of the pommel cap (straight line). Blade 27.7 cm straight (28.4 cm along the curve), 3.9 cm wide at the bolster, 4 mm thick at the spine. Grip 3.9 x 3.1 cm (oval), bow strap 0.9 cm x 4.5 mm. | On the grip's centre line halfway between the bolster and the pommel cap, the middle of the hand inside the bow. The grip is upright (+Y), blade above. The cutting edge and the bow face +X. His painted side faces +Z. |
| The Broken-Back Seax | 2,745,560 triangles | 6,190 (blade 3,198, hilt 2,992) | 595 KB | 45 cm from the point to the end of the iron cap. Blade 27.2 cm long, 4.8 cm wide, 5.5 mm thick at the back. Collar 4.8 cm across. Antler grip 4.6 to 5.6 cm thick, as painted. Cap 6.1 cm across. | On the grip halfway between the collar and the cap, the middle of the hand. The point is up (+Y). The cutting edge faces +X. His painted side faces -Z. |
| The Ironwood Camp Knife | 2,929,972 triangles | 8,032 (blade 1,998, hilt 4,824, charm 1,210) | 648 KB | 38 cm from the point to the end of the pommel; the lanyard is extra. Blade 22.8 cm long, 3.8 cm wide, 5 mm thick at the spine by the guard. Guard 8.5 cm end to end. Grip 9.6 cm long, 4.4 x 3.6 cm (oval), as painted. Cord 6 mm. | The middle of the leather grip (the third of five ribs). The point is up (+Y). The cutting edge faces +X. His painted side faces -Z. The lanyard (`charm`) hangs from the pommel's hole. |
| The Mountain Kukri | 2,162,058 triangles | 5,442 (blade 2,326, hilt 3,116) | 486 KB | 45 cm from the point to the end of the brass cap, in a straight line. Blade 27.4 cm from the bolster to the point (27.8 cm along its middle), 4.6 cm wide at the bolster and 7.3 cm across the belly, 7.5 mm thick at the spine. The grip is 4.9 to 5.6 cm thick, as painted. | On the grip's centre line halfway between the two horn rings, the middle of the hand. The grip is upright (+Y), blade at the top. The cutting edge faces +X. His painted side faces -Z. |

All the files are in `collections/fantasy-weapons/models/`:
- **Game models:** `01-faire-cutlers-knife.glb`, `04-owl-hush-knife.glb`, `p4-plain-lantern-hanger.glb`,
  `r4-the-broken-back-seax.glb`, `r5-the-ironwood-camp-knife.glb` and `r6-the-mountain-kukri.glb`.
    - Each has a 1024 px colour picture (JPEG quality 85) and a 1024 px normal map (JPEG quality 80).
    - The Owl-Hush Knife also has a 1024 px glow map: the owl's two amber eyes.
    - **Named parts, for live effects:** `blade` is the steel, `hilt` is everything else, and `charm` is what hangs (the
      Faire Cutler's ribbon, the Owl-Hush Knife's feathers, the camp knife's lanyard), with its own origin where it hangs.
- **`manifest.json`:** now fourteen weapons. Every size is marked "proposal": true.
- **`cutouts/`:** the six pictures with see-through backgrounds.
- **`models-sheet-4.jpg`:** for each knife, his picture beside the model from the same angle, then five more views and
  the numbers.
- **`effects-viewer.html`:** all fourteen weapons in one offline phone page, each in Plain, Shadow and Fate. Previews:
  `effects-preview-<id>.jpg`, one per weapon.

## Each knife

### 01 Faire Cutler's Knife

Blade points (metres; the grip point is 0,0,0): blade_base 0.002, 0.0674, 0; tip 0.0012, 0.1885, 0; length 0.121;
half-width at the base 0.0156. The ribbon hangs from 0.0206, -0.0386, 0 (the middle of the knot).

**How the picture was read.** The knife was built where it lies in his picture, then turned upright and half round.
- **Blade:** drop-point patterned steel, outline exactly as painted. The spine is nearly straight and drops gently to
  the point. The edge has a long belly and is sharp from the point back to the finger notch (a rounded bite beside the
  bolster, not sharp). It is a thin wedge ground flat from spine to edge, 3 mm at the spine by the bolster and thinner
  toward the point. The wavy bands, the gold light and the blue edge light are his paint; the bands are raised very
  slightly.
- **Maker's mark:** the gold crescent is a thin inlay 0.3 mm proud, on his side only. The back of the blade behind it
  copies steel from nearer the point, so there is no ghost of the mark.
- **Bolster:** picked out by its brass colour. A rounded block 2.1 cm thick, a little proud of the handle, with a steep
  bevel down to the blade at its front. It runs into the small lip that guards the finger. Its hammered look is raised
  from his light and dark.
- **Handle:** plum wood, as long and curved as painted, with the belly swell and the bird's-beak end. 2 cm thick, oval.
  The grain is raised a little.
- **Pins:** three brass pins, low domes on both faces.
- **Eyelet:** the brass ring of the lanyard hole, 8.1 mm across with a real see-through hole of 5.5 mm. It follows the
  handle's curve on both faces and lines the hole.
- **Ribbon:** two strands come out of the hole on his side and run over the handle's edge to the knot; they dip into
  the hole and meet a matching strand down the back. The knot is a rounded lump just below the handle's edge. Two tails
  curl down, the right one in front and the left one behind, each turning over where it is painted narrow. About
  0.8 mm thick with rounded edges; the gap between the tails is open.
- **What hangs:** the strands through the eyelet lie on the handle and stay with the hilt. The knot and the two tails
  are the `charm`, hanging from the middle of the knot (not from the hole, where they could not swing).
- **Grip point (proposal):** half way along the handle, beside the middle pin.

**What still doesn't match.**
- **Colour in the viewer:** the warm light makes the plum handle redder and the lilac ribbon pinker.
- **Ribbon:** it is a band that turns and twists, not cloth with folds. The strand down the back is a mirror copy. From
  the side the tails are thin flat strips. The knot is one rounded lump with the painted wraps raised on it.
- **Bolster front:** a steep bevel that looks like a small shelf close up; the lip comes to a small point edge-on.
- **Copied side:** the handle's spine side carries his highlight as a stripe.
- **Metal:** matte, not shiny.
- **Blade length:** his prompt says a 13 cm blade; at 24 cm overall it is 12.1 cm.

**Weakest three:** the warm-tinted handle and ribbon, the ribbon twisting where cloth would fold, and the shelf-like
bolster front.

**In the three looks.** No page errors. The whole knife is in frame with his painted side showing. The effects are on
the blade only. The knot and tails hang straight down, clear of the handle.

**Time.** Reading the picture about 15 minutes; building and four rounds of fixes about 40 minutes; effects check about
5 minutes. The model builds in about 38 seconds.

### 04 Owl-Hush Knife

Blade points: blade_base -0.0003, 0.0538, 0; tip -0.0002, 0.1994, 0; length 0.1456; half-width at the base 0.0113. The
feathers hang from -0.0136, -0.0368, 0 (where the cords leave the knot).

**How the picture was read.** The picture was turned 116 degrees clockwise so the point is straight up.
- **Blade:** a slender dagger blade, read as double-edged: the point is on the centre line, both edges taper straight
  to it and both show a thin bright bevel. On one edge, 2 cm above the guard, there is a small notch with a short blunt
  flat below it. A flattened diamond in section, 4.4 mm at the guard and under 1 mm near the point. The pale lilac
  feather down the middle is inlaid as very shallow relief (about 0.15 mm), its quill on the middle ridge.
- **Straightened:** the blade and guard are painted 2.7 mm to one side of the grip's line. They were built as painted,
  then moved onto the line.
- **Guard wings:** two owl wings cut from his outline as one rounded piece with the collar. 7 mm thick at the root,
  under 4 mm at the hooked tips, with fully rounded edges. The right wing reaches higher, as painted. The layered
  feathers are raised from the picture.
- **Collar:** the engraved leaves and the point that runs up onto the blade. It swells from 4.8 mm at the top to 1.8 cm
  where it meets the grip.
- **Grip:** birch bark, turned, 1.8 to 2.1 cm across, swelling in the middle. The plum straps crossing in X's, the band
  at the top and the wrap round the neck stand 1 mm proud. A bronze ring with a raised braided band sits above the
  head.
- **Owl head:** egg-shaped, 2.9 cm across and nine tenths as deep, with the face flattened toward his side and turned
  so its crown points toward the bottom of the pommel, as painted. The facial discs are shallow dishes, the eyes are
  domes and the beak stands 1.7 mm proud. The back copies the brown and cream barred rim feathers, ring by ring (not a
  second face). The eyes glow softly; nothing else does.
- **Feathers:** two plum cords, each with a gold bead and a barred owl feather with a raised pale quill. The feathers
  are separate, the gap between them is open, and they are 1 mm thick. The knot is 1.4 cm out from the centre and the
  head is 1.45 cm in radius, so feathers hanging straight down from the knot would pass through the head. The cords run
  back from the knot instead, and the feathers lie 1.4 to 1.6 cm behind the middle of the knife. From his angle they
  are exactly as painted.
- **Grip point (proposal):** halfway between the bronze ferrule and the top of the neck wrap.

**What still doesn't match.**
- **Back of the owl's head:** made up. It is swirly and slightly smeared barred feathers, and the bottom is a plain
  dark cap.
- **Feathers:** they sit 1.4 to 1.6 cm behind the knife on cords angled backward, and clear the head by about 2 mm when
  they hang. Near the knot the cords pass through the knot's lump.
- **Knot:** one lump, not two loops.
- **Grip thickness:** 1.8 to 2.1 cm is thin for a hand at 27 cm. At about 32 cm long it would be 2.5 cm. His call.
- **Beak:** only 1.7 mm of relief.
- **Copied hidden sides:** the blade's feather inlay, the wings and the grip straps are copied to the back. The left
  side of the grip and head carries his blue rim light.
- **Viewer light:** the plum-tinted steel reads tan or bronze. Metal is matte.

**Weakest three:** the made-up back of the head, the feathers hanging behind the knife, and the steel looking tan in
the viewer.

**In the three looks.** No page errors. The effects are on the blade only. The feathers swing down and hang behind the
head, clear of it.

**Time.** Reading the picture about 20 minutes; building and four rounds of fixes about 45 minutes; effects check about
5 minutes. The model builds in about 43 seconds.

### P4 Plain Lantern Hanger

Blade points: blade_base 0.0074, 0.0971, 0 (the middle of the blade where it leaves the rim); tip -0.0483, 0.3685, 0;
0.277 m straight, 0.284 m along the curve (16 points); half-width at the base 0.0195.

**How the picture was read.** The picture was turned 116.4 degrees so the grip stands upright with the blade up.
- **Blade:** plain brushed grey steel, single-edged and curved. The cutting edge is the edge that bulges out with a
  belly; the point sweeps back toward the spine side. 3.9 cm wide at the bolster, narrowing steadily to a fine point. A
  thin wedge ground flat from spine to edge: 4 mm at the spine by the bolster, 1.5 mm near the point, sharp along the
  whole edge, with a rounded spine. The soft brushing is raised very lightly from the picture.
- **Bolster:** a brass collar, its outline read off the picture (slanted top, gently curved bottom). 3.4 cm deep, with
  flat faces and rounded sides, proud of the grip and the blade. Its hammered surface is raised from the picture.
- **Rim:** a raised lip where the blade comes out, 4 mm tall and 1 mm proud of the collar.
- **Lantern mark:** the little lantern with its ring is cut 0.7 mm into the brass and dark; its two window panes are
  brass. It is struck on one side only, so the back of the bolster is plain hammered brass.
- **Knuckle bow:** one solid brass strap cut from the picture's outline, so the D-shaped opening is open from both
  sides. About 0.9 cm wide as painted (wider at both ends), 4.5 mm thick, with rounded edges, hammered. It runs into
  the side of the bolster and through the side of the cap with no gap.
- **Grip:** dark red-brown wood with a rough grain, turned. 3.9 cm across as painted, a little oval (3.1 cm deep). The
  grain is raised from the picture.
- **Leather:** not three ribs, as the coordinator's brief had it, but bands. One band sits against the bolster, and
  two wide straps lie side by side a third of the way up from the cap, each overlapping the next like two turns of one
  strap. Each is a real band 1.5 mm proud, with the slanted edges he painted.
- **Pommel cap:** a brass cup over the end of the grip, a little proud, with a rounded end. The bow joins its side.
- **Grip point (proposal):** halfway between the bottom of the bolster and the top of the cap.
- Nothing hangs and nothing glows.

**What still doesn't match.**
- **Viewpoint:** the picture looks at the knife a little from below. The model is straight-on, so the bands' curves and
  the cap's end face read flatter.
- **Bolster top:** painted from the thin strip along the outline, so it has faint lengthwise streaks.
- **Back of the bolster:** plain, with no lantern mark. That is a guess.
- **Bow thickness:** 4.5 mm was chosen; the picture doesn't show it.
- **Grip thickness:** 3.9 cm is chunky for a 45 cm knife (a 3 cm grip would mean a knife about 35 cm long). Is the
  knife bigger, or the grip painted thick? His call.
- **Viewer light:** tints the steel tan and the brass yellower.
- **Cap:** its top band is painted from the brass below it, mirrored.

**Weakest three:** the flatter bands and cap, the streaky bolster top, and the warm-tinted steel.

**In the three looks.** No page errors. The whole knife is in frame with the lantern side toward the viewer. The
effects are on the steel only and follow its curve.

**Time.** About 45 minutes reading and building, plus 3 minutes for the effects check. Fixed along the way: a gap where
the bow met the cap, a ghost of the lantern on the back of the bolster, saw-toothed band edges, and the cap's top
paint. The model builds in about 24 seconds.

### R4 The Broken-Back Seax

Blade points: blade_base -0.0026, 0.0959, 0 (where the blade leaves the collar, on the centre line); tip 0.0029,
0.3681, 0; length 0.2722; half-width at the base 0.0206.

**How the picture was read.** The picture was turned 109.2 degrees so the point is straight up.
- **Blade:** one piece of steel with one cutting edge, its outline read off the picture. The edge is nearly straight,
  then curves in to the point. The back runs straight from the collar, then breaks and runs straight down to the point.
- **Thickness, from the painted facets:** the pattern panel and the strip above it are the thick part (5.5 mm at the
  collar, 4.5 mm near the point). The plain grey steel below is a long flat bevel down to a sharp edge. The broken back
  has its own narrow bevel, with a crease from the point to where the brass lines meet. The back is square with
  softened corners, not sharpened.
- **Notch and step:** near the collar the edge stops at a small notch. From there to the collar the blade is full
  thickness, and the bevel ends in a small step.
- **Pattern panel:** nested chevrons of light and dark twisted steel, pointing toward the point, framed by two thin
  brass lines that meet near the tip. The light layers are raised and the dark ones sunk, 0.3 mm, from the picture. The
  brass lines are flush. Pitting and scratches are raised, fading at the very edge.
- **Other side:** a mirror image with the same panel and brass lines.
- **Edge cleaned up:** the cutout's edge wobbled where his thin dark edge meets the black background, so the outline
  was smoothed, keeping the point, the corner of the broken back and the notch.
- **Collar:** a plain brass ring 4.8 cm across and 2.7 cm long; its dents are raised from the picture.
- **Grip:** polished antler, round: 4.6 cm at the collar, 5.6 cm in the palm, 5.1 cm, then 5.5 cm at the cap. The dark
  furrows are sunk and the pale ridges raised.
- **Cap:** dark iron, a short flat-ended ring 1.3 cm long and 5.7 to 6.1 cm across. Its lower half is in deep shadow in
  his picture (the cutout lost it), so it was taken from the cap's own rounded outline.
- **Painted from his angle:** the picture looks along the knife a little from the point's end. The knife is built
  straight-on, and the round parts are painted as seen from that angle, from a few pixels inside the outline.
- **Turned to face +X:** his painted side faces -Z.
- **Grip point (proposal):** halfway between the collar and the cap.

**What still doesn't match.**
- **Grip thickness:** 4.6 to 5.6 cm at 45 cm. A 35 cm seax would give 3.6 to 4.4 cm. His call.
- **Viewpoint:** the rims run straight where his curve, and the cap looks shorter than in his picture.
- **Cap end:** not in his picture. It is painted from the band, and looks black from below in the viewer (which has no
  light from underneath).
- **Top of the back:** painted from the very outline, so his small notches show as stripes.
- **Viewer light:** the steel reads tan and the silver chevrons a little golden.
- **Worked out, not painted:** the other flat, the backs of the grip, collar and cap, and the bevel thicknesses.

**Weakest three:** the thick grip at the proposed size, the cap seen straight-on, and the warm-tinted steel.

**In the three looks.** No page errors. In frame with the painted side toward the viewer. The effects are on the blade
only.

**Time.** About 50 minutes reading and building, plus 5 minutes for the effects check. The model builds in about
32 seconds.

### R5 The Ironwood Camp Knife

Blade points: blade_base 0.0009, 0.0687, 0 (where the blade leaves the guard); tip -0.002, 0.2967, 0. The blade is
0.228 m long and straight. Half-width at the base 0.0191. The lanyard hangs from 0.0085, -0.0705, 0 (the pommel's
hole).

**How the picture was read.** The picture was turned 112.6 degrees so the grip stands exactly upright, with the point
at the top. Then each part was built:
- **Cut-out:** the background is near-black, but the brass and steel have a soft glow round them that is as dark as
  the grip's shadowed underside. The cut-out peels away only the smoothly fading glow and keeps every sharp edge, so
  the dark leather stays.
- **Blade:** a wide clip-point. The cutting edge is straight from the guard, then curves up in a belly to the point.
  The spine is straight to about the middle, then a long straight clip runs down to the point. Four flat surfaces meet
  in crisp lines, each where the picture paints it:
    - the main flat: a flat grind from the bright line 4 cm in from the edge, down to a narrow edge bevel 1.5 mm wide;
    - the dark band along the spine: a bevel that takes the spine from 5 mm to under 3 mm, starting with an angled step
      near the guard and ending in a diagonal;
    - the clip's bevel, down to a blunt false edge about 1 mm thick;
    - the unground block by the guard, with a clear step where the grind starts.

  The blade thins toward the point and is sharp at the edge. The pitting is raised from the picture.
- **Guard:** a solid brass plate across the blade, 5.6 mm thick, 8.5 cm end to end and 3.5 cm across. The spine-side
  arm is squarer and the edge-side arm rounder, as painted. The picture shows its top face as a band above its front
  edge, so both are real faces, each painted from its own strip. The painted guard leans 1.9 degrees; it is built
  square to the blade and painted along the lean.
- **Collar and spacers:** a short brass collar flaring into the plate's underside. At the guard end: a black ring, a
  thin brass ring and a black ring. At the pommel end: black, brass, black.
- **Grip:** stacked leather washers with four deep grooves, leaving five broad ribs (the coordinator's brief said
  about six). The grip is 4.4 cm wide as painted and made oval, 3.6 cm deep. The washer lines are raised from the
  picture.
- **Sagging arcs:** the picture is seen a little from the point's side, so the rings and grooves are painted as arcs
  that sag in the middle. Each round part is painted along its arcs, so every groove and ring keeps its own colour all
  the way round.
- **Pommel:** a brass cap with a rounded end and a real 8 mm lanyard hole straight through it front to back, 0.8 cm
  toward the edge side, as painted. The inside of the hole is dark.
- **Lanyard (`charm`):** one closed loop of braided leather cord, 6 mm thick as painted. It goes out of the front of
  the hole, along the lower strand to the knot, back along the upper strand, round behind the pommel and in at the back
  of the hole. The strands are apart, so the loop is open from the front, the side and below. The knot is one rounded
  piece, 1 cm thick, cut from his outline. Its origin is at the hole.
- **Turned to face +X:** as painted the cutting edge faces -X, so the model is turned half round. His painted side
  faces -Z.
- **Grip point (proposal):** halfway along the leather, the middle of the third of five ribs.
- Nothing glows.

**What still doesn't match.**
- **Viewpoint:** his picture looks slightly down from the point. Straight-on, as built, the guard shows only its thin
  front edge instead of his chunky brass band, and the grip's grooves run straight across instead of sagging.
- **Guard depth:** the plate is made 3.5 cm across so it covers the collar, which is as deep as the oval grip. That is
  chunkier than a usual camp-knife guard, but the picture can't show its depth.
- **Knot:** a rounded lump with his light and dark on it, plainer than his tied turns. The braid shows faintly.
- **Steel colour:** under the viewer's warm light it reads tan beside his cool grey.
- **Grip and cord sizes:** at 38 cm the painted grip is 4.4 cm wide and the cord is 6 mm thick. His call.
- **Small things:** a small shadow sliver under the pommel stays in the cutout. The last rib's pale lower lip is his
  painted highlight, and it carries round the back.
- **The back** copies the front, including the dark spine band and the clip.

**Weakest three:** the guard from his angle, the knot, and the warm-tinted steel.

**In the three looks.** No page errors. The whole knife is in frame, opening on his painted side. Shadow's smoke and
Fate's veins, arcs and ring sit on the steel blade only. The lanyard hangs straight down below the pommel, clear of the
knife.

**Time.** Reading the picture about 30 minutes (the cutout without its glow, the four flats, the sagging arcs);
building and checking about 50 minutes. The model builds in about 45 seconds.

### R6 The Mountain Kukri

Blade points: blade_base 0.0025, 0.0944, 0 (the middle of the blade at the bolster); tip 0.0625, 0.3616, 0. 0.274 m
straight, 0.278 m along the middle of the blade (16 points). Half-width at the base 0.0228.

**How the picture was read.** The picture was turned 106.8 degrees so the grip stands exactly upright. Laid out like
that the knife is 1,612 px from the point to the end of the cap, so 1 px is 0.28 mm. Then each part was built:
- **Blade:** one piece of forged steel, its outline read straight off the picture.
    - **Shape:** it leaves the bolster 4.6 cm wide and runs straight for about 11 cm. Then it bends forward, toward the
      edge, and widens into a 7.3 cm belly ending in a point.
    - **Cutting edge:** the inner edge of the bend. It is nearly straight and a little hollow near the handle, then
      bulges round the belly to the point.
    - **Spine:** the outer edge. It runs straight up to a corner 11 cm above the bolster, then curves down to the
      point.
    - **Bevel:** the wide bright bevel along the whole edge was traced by hand on his picture, 1.4 to 1.8 cm wide. It
      is ground steeper than the flats, so where it meets the dark flats there is a real crisp line, as painted.
    - **Thickness:** 7.5 mm at the spine by the bolster, 5.8 mm at the bend, 3.8 mm in the belly, under 1 mm at the
      point. The flats thin to half the spine's thickness at the bevel line, and the bevel runs down to a 0.3 mm edge.
    - **Pale band:** the narrow pale band along the slanting spine is built as a worn chamfer on the spine's corner.
    - **Finish:** the rough, pitted forge finish is raised from the picture's own light and dark. It is strong on the
      flats and faint on the polished bevel.
- **Notch:** 2.6 cm above the bolster the bevel stops at a squared shoulder. Below it the blade is unsharpened and
  stays thick, so the edge starts with a small step, as painted.
- **Bolster:** a brass collar 2.3 cm long and as wide as the grip, with the blade set into its top face. On the edge
  side its top runs out as a thick rounded tongue, the lip, which curls down into the collar. Seen from above, the
  bolster and lip make a teardrop shape. The lip's outline was traced by hand on his picture.
- **Grip:** dark water-buffalo horn, turned, as wide as the picture shows on each row. It swells from 4.9 cm by the
  bolster to 5.6 cm in the middle and narrows to 5.2 cm by the cap. Its two rings are each a pair of round beads with a
  groove between, as painted. The faint grey streaks are his paint, with a little relief.
- **Cap:** brass, flaring from 5.4 cm to 6.2 cm at its rounded lip, 2 cm long, closed at the end. It has one small
  domed pin a little right of the front, as painted. The pin goes through, so the back has one too.
- **Viewpoint:** the picture looks down the knife a little from the blade end, about 12 degrees at the bolster and 21
  at the cap. The camera is close, so the angle grows along the knife. The knife is built straight-on as usual, but the
  round parts are painted from where the tilted view shows each point. They are also painted from inside his blue rim
  light, so it isn't smeared round the back.
- **Turned to face +X:** as painted the edge faces -X. The model is turned half round, like the hook knife and the axe,
  so his painted side faces -Z.
- **Grip point (proposal):** halfway between the two horn rings, the middle of the hand.
- Nothing hangs and nothing glows.

**What still doesn't match.**
- **Viewpoint:** his camera is close and looks down the knife a little. The model is straight-on, so the rings and the
  cap's edges run straight across where his curve, and the bolster's top face doesn't show from his angle.
- **Horn colour:** the grip is painted with his near-black colours, but in the viewer's warm light it reads
  olive-brown.
- **Steel colour:** the warm light also tints the grey steel tan, so the dark flats read lighter than in his picture.
- **Bolster lip:** its outline is traced by hand and its depth is a guess. From the back three-quarter view a colour
  seam shows where it meets the collar.
- **Grip thickness:** at 45 cm the painted grip is 4.9 to 5.6 cm thick, thicker than a usual kukri grip (about 3.5 to
  4 cm). Either the knife is bigger or the grip is painted chunky. That is his call.
- **Back pin:** the pin on the back of the cap is not in his picture. It is added because a pin goes through.
- **Cap end:** the end face is hidden in his picture. It is painted from the plain brass just above the lip.
- **Blade base:** a band about 3 mm deep where the blade enters the bolster copies the steel just above it, so it is
  slightly streaky.

**Weakest three:** the horn reading olive-brown in the viewer's light, the rings and cap edges running straight where
his curve, and the hand-traced bolster lip.

**In the three looks.** No page errors. The whole knife is in frame on a phone screen, opening on his painted side.
Shadow's haze and motes, and Fate's veins, arcs and release ring, stay on the steel and are sized to the blade.

**Time.** About 32 minutes reading and building (the bolster lip was rebuilt three times and the thinned blade's game
mesh replaced); the effects check about 3 minutes. The model builds in about 25 seconds.

## For all six

- Only one side of each knife is painted; the backs, sides and three-quarter views are worked out.
- The viewer's warm light makes steel look tan, and dark horn olive, beside his pictures. This shows on every weapon
  and is the viewer's lighting, not the paint.
- The metal is matte: the game model has one material, so brass and steel do not shine.
- **Where the coordinator's brief was wrong, and the helpers followed the picture instead:** the Lantern Hanger's grip
  has leather bands, not ribs; the seax's chevrons point toward the point and its back is not sharpened; the Faire
  Cutler's ribbon hangs from its knot, not from the hole; grips are as thick as painted, not "about 3 cm".

## What the helpers found in the shared tools

Not fixed in the shared files (except the first); each helper worked round it in its own script.
- **The sheet's subtitle** said "Built from written descriptions" for every batch (`make_sheet.py`). Fixed by the
  coordinator in this batch's copy.
- **The cutout cuts small dark marks out as holes** (`cutout.make_mask`, `hole_max` 1500): the lantern mark vanished.
  Passing `hole_max=5000` keeps it.
- **The cutout drops very dark parts of a `.jpg` picture:** the lower half of the seax's iron cap was lost even at a
  low threshold, and was added back from the cap's own outline.
- **Outlines are in whole pixels,** and a JPEG wobbles by about 3 px, so thin edges come out lumpy. The seax smooths
  its outline.
- **A turned part's end closes as one fan of long triangles** (`kit.turned`) and bakes as streaks. The seax gives ends
  their own ring.
- **Thinning a blade leaves long slivers** (`lib17.simplify`). The kukri builds its game blade straight from the
  outline, with the bevel line as a real fold.
- **Choosing a paint area by colour makes streaks** (the region copies its nearest pixels). Choose by outline.
- **The viewer has no light from below,** so faces that point down (a cap's end) look black.
- **The same-angle render ignores the tilt when the knife is seen from behind** (`render.py`, `back` = 1), so a
  picture that looks along the knife can't be matched exactly on the sheet.
- **A flat piece's edge wall is one band of long triangles** (`lib17.slab`) and paints as blocky smears. The camp knife
  splits those triangles.
- **A drilled hole's wall needs extra points,** or it bakes the colour of the metal round it.

## What was used

- python3 with numpy, scipy, scikit-image and Pillow; trimesh, fast-simplification, xatlas, pygltflib and manifold3d.
- Headless Chrome with three.js, read from his Cast of Five repo, which was not changed. No Blender.
- The million-triangle sculpts stayed in memory and in `/home/claude/work/fw04/`. Six helpers shared the machine
  through a build lock, one sculpt in memory at a time.

## The coordinator's check (Dec 8, 2026)

- **Made its own sheet for each knife as it was handed back** and read it at full size with the helper's close-ups and
  effects strip, before putting the knife on the live page.
    - **Lantern Hanger:** reads as his knife: the curve, belly and upswept point, the brass bolster with the lantern
      mark, the D-shaped bow open from both sides and joined at both ends, the wood grip with leather bands. Seen in
      close-up: a small pale wedge on the middle of the cap's top edge; the cap is a low dish.
    - **Faire Cutler's Knife:** reads as his knife: drop point, wavy steel, crescent, brass bolster with its lip, plum
      handle with three pins, a brass eyelet with a real hole, the lilac ribbon with knot and two tails. The hole is
      open and the ribbon goes through it on both sides.
    - **Broken-Back Seax:** reads as his seax: the broken back, the chevron panel with brass lines, the notch and
      step, brass collar, antler grip, iron cap. The cap looks smaller than his from his angle (the viewpoint).
    - **Owl-Hush Knife:** reads as his knife: the feather-etched blade, two wings with layered feathers and real
      thickness from every side, the strapped birch grip, the owl head with bright amber eyes, two barred feathers. The
      back of the owl's head is made up, and the feathers hang a little behind the head, about 2 mm clear.
    - **Mountain Kukri:** reads as his kukri: the forward bend, the belly, the bright bevel with a crisp line against
      the pitted flats, the notch, the bolster with its lip, the ringed horn grip, the flared cap with its pin. In a
      close look at the bolster from behind there is a squared seam where the lip joins the collar. The horn is olive
      in the viewer where his is near-black.
    - **Ironwood Camp Knife:** reads as his knife: the clip point with its dark spine band and crisp grind lines, the
      brass guard, black and brass spacers, five leather ribs, the brass pommel with a real hole, the braided lanyard
      with its knot. From his angle the guard is a thin plate where his picture shows a chunky band (his camera looks
      down on it), and its front edge is a little blocky close up.
- **All six were accepted at the first hand-back.** None was sent back.
- **Rebuilt all six from their scripts** with `run_all.sh` (3 minutes 44 seconds). All six files came out byte for byte
  the same as the helpers'.
- **Read the manifest:** the parts are named `blade`, `hilt` and `charm` as the effects need, and the numbers match the
  table above. Not re-measured: the sculpt triangle counts, which are the scripts' own, and the sizes inside each
  knife (blade widths, thicknesses), which are the helpers' measurements.
- **Shot the effects page** for all fourteen weapons in the four looks: no page errors, every weapon in frame on a
  phone screen, effects on the `blade` part only, charms hanging. The page is 14.2 MB.
- **A live page** on claude.ai (private to him) was updated as each knife passed this check; it is the same viewer
  with a list of the round's knives. Its 3D view could not be checked from here, only that the page and its files
  load.
- **Questions for Christopher from this batch:**
    - Do the two daggers (P5, R10) and the messer (R3) count as knives for the next round?
    - Four grips are thick at the proposed lengths, as painted: Lantern Hanger 3.9 cm at 45 cm, seax 4.6 to 5.6 cm at
      45 cm, kukri 4.9 to 5.6 cm at 45 cm, camp knife 4.4 cm at 38 cm. Are these knives bigger, or should the grips be slimmed?
    - The Owl-Hush Knife's grip is thin (1.8 to 2.1 cm at 27 cm). Longer knife, or thicker grip?
    - The Faire Cutler's blade is 12.1 cm at 24 cm overall; his prompt says 13 cm.
    - The Lantern Hanger's mark is on one side only. Should the back have it too?
- All sizes, origins and grip points are proposals until he confirms them.

# Fantasy Weapons, batch 4, second round: report (three more knives, five changes)

Made Dec 8, 2026, with Opus 5.5 at high effort, after Christopher saw the six knives and answered the coordinator's
questions (his words are in `docs/decisions.md`): the two daggers and the messer count as knives; grips and ratios may
be adjusted "if you think that's appropriate"; for the Owl-Hush Knife, "what do you think? Looks better do that"; "The
lantern hanger lantern Mark should be on both sides"; and the hanging parts must dangle (that part is in
`effects/README.md`, and the coordinator's check of it is at the end of this section). Three new helpers built the
three new knives, and the five helpers who built the earlier knives each changed their own. The scripts are in
`tools/fantasy_weapons_04/`. `models-sheet-4.jpg` now shows the first six knives as changed, and `models-sheet-4b.jpg`
the three new ones (nine on one sheet is too tall to open).

![The three new knives: his pictures beside the game models](models-sheet-4b.jpg)

## What the coordinator chose for the grips (proposals)

- Nothing Christopher painted is reshaped: every outline stays as in his picture.
- A grip that was built round becomes oval: as wide as painted, thinner front to back, because his picture cannot show
  that depth. New knives are built that way from the start (about three quarters as deep as wide).
- Where the grip was still too big for a hand, the whole knife is smaller, with his proportions kept.

| Knife | Before | Now |
|---|---|---|
| Owl-Hush Knife | 27 cm; grip 1.8 to 2.1 cm across; feathers set back behind the knife | 32 cm; grip 2.2 to 2.5 cm; feathers beside the head as painted; back of the head repainted |
| Plain Lantern Hanger | lantern mark on the front only | lantern mark on both sides; size and grip unchanged (45 cm, grip 3.9 x 3.1 cm) |
| The Broken-Back Seax | 45 cm; round grip 4.6 to 5.6 cm | 36 cm; oval grip 3.6 to 4.5 cm wide, 2.7 to 3.3 cm deep |
| The Ironwood Camp Knife | 38 cm; grip 4.4 x 3.6 cm; guard 3.5 cm deep | 38 cm; grip 4.4 x 3.0 cm; guard 3.0 cm deep |
| The Mountain Kukri | 45 cm; round grip 4.9 to 5.6 cm | 40 cm; oval grip 4.4 to 5.0 cm wide, 3.1 to 3.5 cm deep |

## What was made

The five changed knives (these rows replace the ones in the first-round table above):

| Item | Sculpt | Game model | File | Size (proposal) | Origin |
|---|---:|---:|---:|---|---|
| Owl-Hush Knife | 2,792,704 triangles | 7,800 (blade 1,300, hilt 5,116, charm 1,384) | 808 KB | 32 cm from the point to the bottom of the owl's head; the feathers are extra. Blade 17.3 cm long, 2.7 cm wide at the guard, 5.2 mm thick. Wings 8.1 cm across and 8.4 mm thick. Grip 2.2 to 2.5 cm across the bark. Owl head 3.4 cm. Feathers 5.7 cm. | On the grip's centre line halfway between the bronze ferrule and the neck wrap. The point is up (+Y). His painted side faces +Z. The cords, beads and feathers (`charm`) hang from where the cords leave the knot on the neck. |
| Plain Lantern Hanger | 2,442,924 triangles | 7,898 (blade 2,000, hilt 5,898) | 618 KB | Unchanged: 45 cm from the point to the end of the pommel cap. Grip 3.9 x 3.1 cm (oval). | Unchanged. |
| The Broken-Back Seax | 2,745,560 triangles | 6,190 (blade 3,198, hilt 2,992) | 607 KB | 36 cm from the point to the end of the iron cap, his proportions kept. Blade 21.8 cm long, 3.8 cm wide, 4.5 mm thick at the back. Oval hilt, 0.73 as deep as wide: antler grip 3.6 to 4.5 cm wide and 2.7 to 3.3 cm deep; collar 3.8 x 2.8 cm; cap 4.8 x 3.5 cm. | On the grip halfway between the collar and the cap, the middle of the hand. The point is up (+Y). The cutting edge faces +X. His painted side faces -Z. |
| The Ironwood Camp Knife | 2,897,880 triangles | 8,032 (blade 1,998, hilt 4,824, charm 1,210) | 648 KB | 38 cm from the point to the end of the pommel; the lanyard is extra. Blade 22.8 cm long, 3.8 cm wide, 5 mm thick at the spine by the guard. Guard 8.5 cm end to end and 3.0 cm deep. Grip 9.6 cm long, 4.4 x 3.0 cm (a flat oval; width as painted). Cord 6 mm. | Unchanged. |
| The Mountain Kukri | 2,162,058 triangles | 5,442 (blade 2,326, hilt 3,116) | 494 KB | 40 cm from the point to the end of the brass cap, in a straight line, with his picture's proportions. Blade 24.3 cm from the bolster to the point (24.8 cm along its middle), 4.0 cm wide at the bolster and 6.5 cm across the belly, 7 mm thick at the spine. Oval grip 4.4 to 5.0 cm wide (as painted) and 3.1 to 3.5 cm deep. | On the grip's centre line halfway between the two horn rings. The oval grip's wider way lies in the plane of the blade. The cutting edge faces +X. His painted side faces -Z. |

New blade points (metres): Owl-Hush Knife blade_base -0.0003, 0.0638, 0; tip -0.0003, 0.2364, 0; feathers hang from
-0.0165, -0.0428, 0. Seax blade_base -0.0021, 0.0767, 0; tip 0.0023, 0.2945, 0. Kukri blade_base 0.0022, 0.0839, 0;
tip 0.0555, 0.3214, 0 (0.248 m along the middle). The Lantern Hanger's and the camp knife's are unchanged.

The three new knives:

| Item | Sculpt | Game model | File | Size (proposal) | Origin |
|---|---:|---:|---:|---|---|
| Plain Jester Rondel | 2,918,208 triangles | 8,416 (blade 664, hilt 7,752) | 573 KB | 32 cm from the point to the far edge of the pommel disc. Blade 16.1 cm long, 1.7 cm wide below the neck and 1.0 cm thick. Guard disc 6.9 cm across and 0.5 cm thick. Grip 8.4 cm long, 2.9 x 2.2 cm (oval), as painted. Pommel disc 4.2 cm across and 0.8 cm thick. | On the grip's centre line halfway between the steel ring and the bottom collar, the middle of the hand. The point is up (+Y). There is no single cutting edge, so the model isn't turned: his painted side (the pommel's masks) faces +Z. |
| The Bladesmith's Messer | 2,468,688 triangles | 5,868 (blade 3,372, hilt 2,496) | 532 KB | 95 cm from the point to the far end of the hilt cap (straight line). Blade 74 cm from the guard to the point (74.3 cm along its middle), 4.2 cm wide, 5.5 mm thick at the spine. Guard 14.9 cm, a 1.1 cm square bar. Grip 16.1 cm long, 4.3 x 3.0 cm (width as painted, depth three quarters of it). Nail head 2.2 cm. | On the grip's centre line halfway between the guard and the cap, by the middle rivet. The grip is upright (+Y), point at the top. The cutting edge faces +X. His painted side, with the nail, faces -Z. |
| The Shell-Guard Main-Gauche | 2,921,044 triangles | 9,746 (blade 1,500, hilt 8,246) | 807 KB | 50 cm from the point to the end of the pommel button. 22.7 cm across the quillons. Blade 34.1 cm with its ricasso, 2.5 cm wide there. Shell 9 cm wide. Side ring 3.7 cm. Grip 6.9 cm long, 3.0 x 2.2 cm (oval; width as painted). | The middle of the leather grip, on the blade's line: the middle of the fist inside the shell. The point is up (+Y). The one sharp edge faces +X. |

## What changed on the five knives

- **Owl-Hush Knife.** Bigger by the same amount everywhere (32 cm), thicknesses scaled with it (blade 5.2 mm, wings
  8.4 mm at the root).
    - **Feathers:** back where he painted them, in the knife's own middle plane beside the head. Two cords leave the
      knot, each into a gold bead, its caps and the feather's quill, all one connected piece. They were set back behind
      the knife in the first round only so that a stiff turn-to-hang would not pass through the head; the new dangling
      keeps them off the head instead.
    - **Back of the owl's head:** repainted in rings of barred brown feathers that close at the middle of the back. The
      old swirl and the plain dark cap are gone.
    - **Still doesn't match:** the back of the head is a mirrored pattern copied from his painted front, and a faint
      four-fold symmetry shows looking straight at it. The cords touch the knot within 4 mm of their origin. Beads are
      faceted. The knot is one lump. The beak's relief is shallow.
- **Plain Lantern Hanger.** The same stamp is struck again on the back of the bolster, right behind the front one, cut
  0.7 mm in and dark, and it reads the right way round from the back (not a see-through mirror image). His picture
  shows only the front mark; the back one is a copy with the same wear round it.
- **The Broken-Back Seax.** 36 cm, and the collar, antler grip and cap are oval, 0.73 as deep as wide, with the wide
  sides facing the flats of the blade. Blade 4.5 mm thick at the collar; chevrons raised 0.25 mm. The rims are still
  painted from his angle. **Still doesn't match:** the oval's depth is a choice, not read from his picture; on the
  grip's narrow side the join between painted front and copied back shows as a faint mirror pattern.
- **The Ironwood Camp Knife.** The grip, collar, spacers and pommel are a flat oval 4.4 x 3.0 cm, and the guard is
  3.0 cm deep, flush with the grip (it no longer stands out past it edge-on). The guard's blocky front edge is fixed.
  The lanyard hole still goes straight through, open and dark. **New:** the flatter pommel's dome reads slightly
  rounder straight-on than in his picture.
- **The Mountain Kukri.** 40 cm, and the grip, rings, bolster, lip and cap are oval, 0.7 as deep as wide. They are
  painted while round, exactly as before, then flattened; the cap's two pins are moved, not squashed. The seam where
  the lip met the collar is smoothed (a very faint colour line remains from the back three-quarter view), and the
  streaky band at the foot of the blade is repainted from the steel just above. **Still doesn't match:** the oval's
  depth is a choice; a small pale patch at the bottom rim of the bolster is his highlight copied round.

## Each new knife

### P5 Plain Jester Rondel

Blade points: blade_base 0, 0.066, 0 (top of the steel collar); tip 0, 0.2274, 0. The blade is 0.161 m long and straight. Half-width at the base 0.0104.

**How the picture was read.** The picture was turned 120.7 degrees so the grip stands upright, with the point at the top. Its background is solid black, not see-through. Then each part was built:
- **Viewpoint:** a close three-quarter view from the point's end and a little above.
    - The guard disc shows its blade-side face as a wide ellipse, about 18° off edge-on.
    - The rings on the grip sag about 10°.
    - The pommel's face is squashed to 0.9, about 25°.
    - The camera is close, so the angle grows along the dagger. The dagger is built straight and true, and each part is painted from where that view shows it.
- **Cut-out:** along the blade's shadowed side the usual cut took a stepped dark fringe. There the edge is taken where the steel is brighter, and smoothed.
- **Blade:** a stiff spike with no cutting edge, built as an eight-sided bar: a flattened diamond with narrow bevels on its two side corners.
    - A ridge runs down the middle, with a dark facet on one side and a light one on the other, and a thin bright strip along each side corner, as painted.
    - Its depth can't be seen, so it is 0.62 as deep as it is wide.
    - It tapers evenly to a needle point and flares into a short thicker neck at its base.
    - The game blade has eight flat faces with crisp edges.
    - The painted blade leans 1.5° off the grip's line (the close camera); it is built straight.
- **Collar:** a short steel collar where the neck meets the guard. In his picture it seems to float above the disc; it is built sitting on the disc, with the blade as long as painted.
- **Guard:** a round copper disc 6.9 cm across, square to the blade, with flat faces and a fully rounded rim.
    - It is 5 mm thick: the painted ends of the disc are that tall, thinner than the brief's guess of 1 cm.
    - The fine, even hammering is raised from the picture.
    - The hidden grip-side face copies the blade-side face.
- **Ring:** a plain steel ring between the disc and the grip. Its top is hidden behind the disc, as painted.
- **Grip:** a dark-brown leather strap wound in a real spiral, with its scaly surface raised from the picture.
    - Each turn's upper edge is a raised lip, 0.7 mm proud.
    - The edges are where he painted them on the front: seven of them, unevenly spaced, then a last flat band above the collar. The strap carries on round the back.
    - It swells from 2.3 cm by the ring to 2.9 cm in the middle and narrows to 2.0 cm by the collar, as painted.
    - It is oval, 0.75 as deep as it is wide (2.2 cm).
- **Bottom collar and neck:** a plain steel collar, then a short flat neck into the pommel disc.
- **Pommel:** a wheel pommel. It faces sideways (+Z), not along the blade: his picture shows its face nearly round while the guard, square to the blade, is a thin ellipse.
    - It is a thick steel disc, 4.2 cm across and 0.8 cm thick, with a raised rim and a stippled ground.
    - The laughing and weeping masks are traced from his picture and raised 0.3 mm, with their outlines and features sunk from his light and dark.
    - They get the most texture of any part.
- **Grip point (proposal):** halfway along the leather.
- Nothing hangs and nothing glows.

**What still doesn't match.**
- **Viewpoint:** the same-angle view uses one tilt, but his camera's angle grows along the dagger. So from his angle the guard ellipse is a little fatter and the pommel face a little flatter than his. His collar floats above the disc; the model's sits on it.
- **Wrap edges:** his painted strap edges are too steep for one continuous strap. The model's spiral slopes less, with the paint following it. Seen from the side, the grip's paint is smeared.
- **Steel colour:** under the viewer's warm light the steel reads tan beside his cool grey, and the copper a little redder.
- **Guesses (not seen):**
    - the blade's depth (0.62 of its width);
    - the pommel's thickness;
    - the grip-side face of the guard (it copies the blade side);
    - the masks on the pommel's back, copied and mirrored so they read the right way round from behind.
- **Pommel rim:** its lower half is hidden in his picture and copies the upper half, so it is slightly streaky. A small ragged pale line shows on the bottom collar's top edge (his highlight).
- **Blade line:** the painted blade leans 1.5° off the grip's line; the model's is straight.
- **Grip size:** at 32 cm the grip is 2.9 cm wide and the blade only 16 cm. At about 35.4 cm overall the grip would be 3.2 cm wide. His call.

**Weakest three:** the single-tilt match to his close camera, the warm-tinted steel, and the flatter wrap edges.

**In the three looks.** No page errors. The whole dagger is in frame, opening on his painted side with the masks showing. Shadow's smoke and Fate's veins, arcs and ring sit on the steel spike only and are sized to it. Nothing hangs.

**Time.** About 40 minutes reading the picture (the viewpoint, the wrap's edges, the masks); about 45 minutes building and checking. The model builds in about 21 seconds.

### R3 The Bladesmith's Messer

Blade points: blade_base −0.0005, 0.0922, 0 (the middle of the blade at the guard); tip −0.0578, 0.830, 0. 0.740 m straight, 0.743 m along the middle of the blade (16 points). Half-width at the base 0.0211.

**How the picture was read.** His picture was turned 121.8 degrees so the grip stands exactly upright. Laid out like that, the knife is 1,665 px from the point to the far end of the cap, so 1 px is 0.57 mm at 95 cm. The background is solid black (not see-through) and the edges are clean.
- **Blade:** one long piece of worn grey steel, its outline read straight off the picture (smoothed a little, with the point kept as cut).
    - **Shape:** 4.2 cm wide at the guard and 74 cm long. It curves gently back toward the spine, so the point sits 5.8 cm to the spine side of the grip's line.
    - **Cutting edge:** the long outward-curving edge (the lower edge in his picture).
    - **Clip:** 13 cm from the point the spine stops at a small corner, and a short, slightly hollow clip runs to the point. The clip is a thin false edge with a narrow bevel, not sharpened.
    - **Fuller:** a round-bottomed groove 9 mm wide and 1 mm deep on each side, 5 to 6 mm from the spine. It runs from 1.4 cm above the guard to 50 cm above it, and ends in a rounded end well short of the clip, as painted.
    - **Thickness:** 5.5 mm at the spine by the guard, 5 mm at the middle, 3 mm at the clip's corner, under 1 mm at the point. The flats taper to a crisp line 2 mm from the edge (his bright bevel line). Below that line a steeper bevel runs to a sharp edge. The spine's corners are rounded, where his picture shows a bright band.
    - **Finish:** the scratches and pitting are his paint, with a little relief raised from the picture's own light and dark.
- **Guard:** a straight bar of dark iron, 1.1 cm square, 14.9 cm end to end. It reaches 5.5 cm past the blade on the edge side and 5 cm on the spine side, a little longer toward the edge as painted. His picture looks at it slightly from the point's side and the edge side: its front shows under a strip of its top face, leaning 1.9 degrees, with its edge-side end as a narrow strip. The bar is built square and level, and each face is painted from where that view shows it.
- **Nail:** the picture differs from the brief here.
    - **What his picture shows:** the peg lies along the guard, just below it, coming out of the grip's edge side. Its round head is seen almost edge-on. A peg pointing at the viewer would show its head nearly as a circle.
    - **How it was built:** as painted. It is set into the tang's edge just under the guard and sticks out 4.9 cm toward the cutting-edge side. It is tipped 12 degrees toward his painted side, because that is how much of the head's face shows.
    - **Size:** the shaft is 9 mm thick at the root and 6.5 mm by the head, then flares like a trumpet into a head 2.2 cm across.
- **Grip:** two slabs of dark walnut either side of a flat iron tang 5 mm thick. The tang shows as a grey strip along both long edges, as on the edge side of his picture.
    - **Size:** 16.1 cm long and 4.0 cm across the wood (4.3 cm with the tang), as painted. Its depth can't be seen, so it is 3.0 cm deep, three quarters of its width.
    - **Shape:** one block with well-rounded corners, not a turned round.
    - **Top end:** the wood is deeper than the 1.1 cm guard, so its top end rounds over in a short shoulder where it meets the bar.
    - **Grain:** his paint, with a little relief.
- **Rivets:** three domed bright iron rivets, 1.2 cm across. They go through, so the back has three too.
    - **Where they sit:** in his picture they sit 5 mm toward the spine of the grip's middle. That comes from the viewpoint (the camera looks a little from the edge side). They are built on the middle line, and the grip's front is painted from where his picture shows it.
- **Cap:** iron, 3.7 cm long, curving over into a beak that bends toward the edge side and back up toward the blade. Its outline is read straight off the picture.
    - **Depth:** full depth over the grip, with a 1 mm rim standing proud of the wood. It thins to 6 mm at the beak's tip, with rounded edges.
- **Turned to face +X:** as painted the edge faces -X. The model is turned half round, so his painted side and the nail face -Z.
- **Texture:**
    - **Blade:** gets about half of the 1024 px picture: each face laid out by hand as two long strips, at 1.35 texture dots per picture pixel. The scratches and fuller stay crisp along all 74 cm, and no seam shows where the strips meet.
    - **Hilt:** shares the rest.
- Nothing hangs and nothing glows.

**What still doesn't match.**
- **Nail:** the brief read it as standing square to the flat of the blade. His picture shows it along the guard, and it is built as painted. A historical nagel stands square to the flat; that is his call.
- **Guard from his angle:** his camera looks down on the bar, so his guard reads as a chunky band (front plus top). The model's bar is a true 1.1 cm square and looks thinner from straight on.
- **Viewpoint:** the model is built straight-on. The guard's top face and its edge-side end, which his picture shows, are painted but can't be seen from his angle.
- **Grip thickness:** at 95 cm the painted grip is 4.3 cm across, thick for a hand. At about 70 cm overall it would be 3.2 cm. Its 3.0 cm depth follows his three-quarter rule, so it is not read from the picture.
- **Grip shoulder:** the rounded top end of the wood under the guard is not in his picture. It is added because the wood is deeper than the bar.
- **Rivets:** they sit on the middle of the grip, where his are painted 5 mm toward the spine. The three on the back are not in his picture; they are added because rivets go through.
- **Cap:** its spine side and underside are hidden in his picture. The side is painted from the light band along its edge, which reads bluish and a little streaky up close. The beak's depth is a guess. The viewer has no light from below, so the cap's end looks dark.
- **Colour:** the viewer's warm light tints his grey steel tan. The guard's rusty top face reads orange from above.
- **Close-up:** right at the cutting edge, the outline wobbles by about half a millimetre.

**Weakest three:** the guard looks thinner than his from his angle; the nail's reading differs from the brief; the cap's guessed spine side and beak depth.

**In the three looks.** No page errors. The whole messer is in frame on a phone screen, opening on his painted side (edge and nail on the left, as in his picture). Shadow's haze and motes, and Fate's veins, arcs and release ring, stay on the steel and follow the curved blade from the guard to the point.

**Time.** About 60 minutes reading and building. The guard was re-read once (its first reading was 1.55 cm and level; the picture shows 1.1 cm and leaning). The nail, the grip's shoulder and the thin-edge bake were each fixed after the first renders. The effects check took about 3 minutes, and the model builds in about 26 seconds.

### R10 The Shell-Guard Main-Gauche

Blade points: blade_base -0.0007, 0.0891, 0; tip -0.0001, 0.4304, 0. Half-width at the base 0.0125. The blade is 34.1 cm long with its ricasso and 2.5 cm wide there.

**How the picture was read**
- **Whole dagger:** turned 111.2° so the blade points up. At 50 cm, one pixel of his picture is 0.28 mm. In his picture the grip is not quite in line with the blade: it sits 4 mm to one side and leans 4.6°, so the pommel is 1.4 cm off the blade's line. A real dagger is straight, so the grip, shell and pommel were built on the blade's line and painted from where he painted them.
- **Blade:** stiff and straight, tapering to a needle point. It has ONE sharp edge (the lower edge in his picture). The other edge is a square, blunt spine. A real ridge runs a quarter of the way in from the spine, so the blade is 6.5 mm thick at the ridge, 4.6 mm at the spine and sharp at the edge.
- **Notches:** NINE round-bottomed notches along the spine near the ricasso, one every 1.1 cm. The brief said about eight.
- **Ricasso:** a thick plain block, 2.5 cm wide and 8.4 mm thick, with narrow chamfers along both long edges and a sloping step where the ground blade starts.
- **Collar and block:** a steel collar, a brass band, then the quillon block, each a block with rounded corners.
- **Quillons:** one eight-sided iron bar, 22.7 cm tip to tip, with a turned knob at each end (brass collar, steel bulb, brass button). In the picture it leans 7°; it is built square to the blade.
- **Shell:** a curved steel plate 2 mm thick with a rolled rim along all its edges.
  - Its base runs under the quillons, 9 cm wide and gently bowed.
  - One edge runs diagonally across the front of the grip. The rest rolls round the cutting-edge (knuckle) side like a sail whose edge curls over, and narrows to a curled strip that ends on the pommel.
  - This is why his picture shows the hammered outer face near the quillons and the inner face near the pommel.
  - The space between grip and plate is real and open: about 0.5 cm at the top of the grip and 1 to 1.5 cm along the rest of it.
  - The shape is read row by row from three painted lines: the near rim, the outline and the far rim.
- **Side ring:** a flat steel ring on the spine side, 3.7 cm across. The brief guessed 5 cm; the picture shows 3.7. Its middle is open, and its face is turned about 24° toward the pommel and the spine. A short flat strap and a domed brass stud join it to the block.
- **Grip:** brown leather, 6.9 cm long, 3.0 cm wide as painted, made oval and three quarters as deep (2.2 cm). A spiral groove runs round it almost seven times, with a fine twisted iron wire lying in it. The wire is painted from the bright strand he painted. There is a brass ferrule at each end.
- **Pommel:** a slightly flattened steel ball 2.7 cm across, with a raised band round its middle, a steel neck with a brass ring above it, and a small brass button at the end.
- **Nothing hangs and nothing glows.**

**What still doesn't match**
- The far half of the shell (under the quillons and round the back) is hidden in his picture, so its curl is my reading. Its back is painted by copying the faces he did paint, and it is smoother and streakier than his hammered front.
- The ring's strap is a short flat bar. In his picture it is a Y-shaped lug with the stud in its fork.
- The steel neck under the quillon block is hidden in his picture and is plain steel copied from the neck by the pommel.
- The grip is straight on the blade's line, while his picture shows it leaning 4.6° (this was done on purpose).
- In the viewer's warm light, the steel looks tan. Without the light the paint is grey, as he painted it.
- The wire is a fine cord (1.5 mm across). Close up it reads as a twisted strand, but at a distance it reads as a dark line more than in his picture.

**Weakest three:** the hidden far half of the shell; the strap/lug at the ring; the plain hidden neck under the block.

**In the three looks:** the whole dagger is in frame with his painted side showing. Shadow and Fate stay on the blade and match its length. No page errors.

**Time:** full build 34 s; a draft build takes about 22 s.

## What the helpers found in the shared tools (second round)

Not fixed in the shared files; each helper worked round it in its own script.
- **A thin blade's edge bakes as a bright fuzz** (`lib17.bake`): each texture dot takes its surface direction from the
  nearest sculpt points of either face, and at the edge the two faces are a fraction of a pixel apart. The messer
  bakes the front faces from the sculpt's front half only, and the back from the back half.
- **A very long blade cannot keep long strips of texture** (`lib17.uv_layout`): one 74 cm piece forces everything
  else small. The messer lays the blade's texture out by hand as long strips and packs only the hilt automatically.
- **A thin block built from a top-down outline** (`lib17.slab`, `kit.plate`) gets side walls of one or two rows of
  stretched triangles, and its normal map shows black stripes. The main-gauche builds its collar, band and quillon
  block from rings of points.
- **`lib17.tube` thins its path in drafts,** so code that counts a tube's points ring by ring picks the wrong ones.
- **The same-angle render uses one tilt** (`render.py`, and none at all when the knife is seen from behind), but his
  close camera's angle grows along the weapon. So guards and pommels look a little different from his on the sheet.
- **The cutout took a stepped dark fringe** along the rondel's shadowed side; the rondel takes the edge where the
  steel is brighter and smooths it.

## Hanging parts that move

Christopher asked that "the dangly bits of each of these pieces dangle and behave appropriately in relation to a
downward gravitational pull or movement", and then made it plainer: "I meant all of the objects that hang from their
weapon. Like those feathers there's ribbons and they should be flowing and acting realistically". One helper wrote
`effects/dangle.js` (how it works is in `effects/README.md`). The page has two new buttons: **Turn** (point up,
level, point down) and **Swing**. Seven weapons have hanging parts. For each there is a strip `dangle-<id>.jpg`
(point up, level, point down, mid-swing) and a short clip of one swing, `swing-<id>.gif`.

| Weapon | What hangs | How it moves | What is still wrong |
|---|---|---|---|
| Faire Cutler's Knife | the knot and two ribbon tails | The tails trail, fly apart, twist and ripple, and settle with a few soft swings. | Nothing seen. |
| The Witching Hour | two ribbon tails, the key on its curl | The tails stream out and swing back for about a second. | The key and curl move as one lump. Held level, the ribbon creeps a little until it comes to rest. |
| Owl-Hush Knife | two feathers on cords with beads | The two fan apart and fall back, and stay stiff. | Each cord, bead and feather is one piece in the model, so a bead doesn't swing apart from its feather. |
| The Heron Queen's Spear | the feather skirt | Hangs neatly in every pose; flaps in a swing. | The model's skirt is one sheet per side, so feathers move in clumps, and mid-swing it crumples like paper. It can shiver against the shaft after a hard snap. |
| Peat-Cutter's Hook Knife | chain and lantern | Each link moves; the lantern swings as a weight. | Nothing seen. |
| The Bell-Ringer's War Hammer | thong, bell, clapper | The thong bends; the bell swings as a weight. | Held point down, the bell lies against the grip and is mostly hidden. |
| The Ironwood Camp Knife | braided loop and knot | Hangs and swings. | Bunches mid-swing, more like soft cord than a stiff braid. |

For all seven: nothing moves unless the weapon moves (no breeze); held still, the parts are brought to rest after
3 seconds; hanging pieces are only roughly kept from passing through each other, though they are kept out of the
weapon. Two weapons needed a setting beyond the automatic rule (the spear's feathers held firmer at the root, the
owl's feathers a little softer); they are in a small table in `tools/effects/build_effects_viewer.py`.

## The coordinator's check of the second round (Dec 8, 2026)

- **Made its own sheet for each changed and each new knife as it was handed back,** and read it at full size beside
  his picture with the helper's close-ups, before putting it on the live page. All eight were accepted at the first
  hand-back.
    - **Seax, kukri, camp knife:** from his angle each is the same knife as before; end-on the grips, collars and caps
      are clean ovals, and the camp knife's guard no longer stands out past the grip.
    - **Lantern Hanger:** the mark shows on the front and on the back, each reading the right way round.
    - **Owl-Hush Knife:** the feathers are beside the head as painted; the back of the head is barred feathers all
      round, patterned and symmetric.
    - **Messer:** reads as his: the long curved blade with its clip and fuller, square guard, walnut slabs with three
      rivets, the beaked cap, the nail. From his angle the guard is a thinner bar than his chunky band. The nail lies
      along the guard as painted, where a real messer's nail stands out from the flat.
    - **Rondel:** reads as his: faceted spike, hammered copper disc, spiral leather grip, wheel pommel with the two
      masks in real relief. From his angle the guard's ellipse is a little fatter than his.
    - **Main-gauche:** reads as his: needle blade with nine notches, long quillons, the sail-shaped shell curling
      round to the pommel with open space behind it, the side ring, the wired grip. From behind, the shell's inner
      face is dark and streaky and the neck under the block is plain (both hidden in his picture).
- **Rebuilt all nine from their scripts** with `run_all.sh` (5 minutes 22 seconds). All nine files came out byte for
  byte the same as the helpers'.
- **Hanging parts:** read the strips, and the swing frames of the ribbon knife, the glaive, the owl knife and the
  spear, at full size. The table above is what was seen. The helper's own list of weak spots matched.
- **Shot the effects page** for all seventeen weapons in the four looks, and the seven strips: no page errors, every
  weapon in frame on a phone screen. The page is 16.9 MB.
- **Not re-measured:** the sculpt triangle counts and the sizes inside each knife, which are the helpers' numbers.
- **Questions for Christopher from this round:**
    - The messer's nail: as painted (lying along the guard), or standing out from the flat as on a real messer?
    - Are the oval grips and the new lengths right (seax 36 cm, kukri 40 cm, Owl-Hush Knife 32 cm)?
    - Should the spear's feathers and the owl knife's beads be rebuilt as separate pieces so each moves on its own?
    - Should hanging parts stir in a light breeze when the weapon is still?
- All sizes, origins and grip points are proposals until he confirms them.

# Fantasy Weapons, batch 5: report (the faceted ones)

Made Dec 8, 2026, with Opus 5.5 at high effort. Christopher said: "I want to do some of the faceted ones. I want to
see what those look like". The faceted pictures are his own designs X4 to X13, in a low-poly style: crystal and metal
cut into flat planes that meet at crisp edges. He named none, so the coordinator picked four of different kinds (a
proposal he can add to or swap): **X4 The Starfold Greatsword** (one view), **X7 The Cosmic Voidhammer** (a
turnaround sheet: front, side, back and three-quarter views), **X11 The Crimson Cleaver** and **X13 The Crescent Moon
Sickle** (two views each on a grey background). Four helpers built them at the same time, one each. Each wrote its
own part of this report; the coordinator saved it here, and the coordinator's check is at the end. The scripts are in
`tools/fantasy_weapons_05/`.

![His pictures beside the game models](models-sheet-5.jpg)

## What the faceted style showed

- **The facets are real shape, not paint.** In every one of the four, each plane he painted is a truly flat face and
  the faces meet in sharp edges, in the game model too, so the light breaks on them from any side.
- **Four helpers found four ways to do it,** all starting from the same idea: decide the flat faces first, make the
  game model from those faces, and make the million-triangle sculpt by finely dividing the same faces. Thinning a
  sculpt down, as the painted and realistic weapons do, would round every edge.
    - The hammer is built from solid blocks and cut stones measured off the views.
    - The sickle's 79 crystal facets were traced from his painted lines, then solved so each is exactly flat.
    - The cleaver's 16 blade faces are straight-edged planes whose tilt comes from how light or dark he painted each.
    - The greatsword's border is laid out by hand on his main fold lines, and its guard, pommel and gold are raised
      automatically from their outlines into ridges and pyramids.
- **Several views help a great deal.** The hammer's turnaround sheet gave every depth and the back's own paint: it is
  the first model here whose back is painted from his picture and not copied from the front. The two-view pictures
  gave real depths for the blade, guard and grip. The one-view greatsword had to guess every depth.
- **What the style does not get from one picture:** his finest painted facets stay paint on top of bigger real
  planes; where his lines are faint the facets are a best guess; and a crystal doesn't look deep or see-through,
  because the models have one plain material.

## What was made

| Item | Sculpt | Game model | File | Size (proposal) | Origin |
|---|---:|---:|---:|---|---|
| The Starfold Greatsword | 2,799,726 triangles | 6,486 (blade 2,404, hilt 4,082) | 1,140 KB | 150 cm from the point to the end of the pommel. Blade 89 cm from the guard, 30 cm wide, 2.2 cm thick at its border and 1.6 cm at the panel. Guard 69 cm tip to tip. Grip 22.6 cm long, 6.6 to 6.8 cm wide with its studs, three quarters as deep. | The middle of the studded grip, on the centre line. The point is up (+Y). Two-edged, so it isn't turned: his painted side faces +Z. |
| The Cosmic Voidhammer | 2,334,722 triangles | 9,044 (blade 5,438, hilt 3,606) | 920 KB | 110 cm from the tip of the top crystal spike to the tip of the pommel crystal. Head 43 cm across, 23 cm tall, 22 cm deep at the striking ends. Haft 5.8 cm across. Grip 18.5 cm long and 5.9 cm across. | The middle of the purple wrapped grip, on the haft's centre line. Head up (+Y), the head along X (striking crystals face +X and -X), the gold star faces +Z (his front view). |
| The Crimson Cleaver | 2,867,258 triangles | 5,624 (blade 1,832, hilt 3,792) | 643 KB | 100 cm from the point to the end of the pommel. Blade 65 cm from the guard to the point, 11.7 cm wide at the guard and 13.1 cm at the shoulder, up to 0.9 cm thick. Guard 21.2 cm wide. Grip 20.7 cm long, 3.9 x 3.5 cm. | The middle of the spiral-bound grip, halfway between the two gold collars. The point is up (+Y), the cutting edge faces +X, his painted side faces +Z. |
| The Crescent Moon Sickle | 2,499,005 triangles | 5,694 (blade 1,892, hilt 3,802) | 753 KB | 90 cm from the top of the crescent to the point of the butt knob. Crescent 28.9 cm across and up to 2.0 cm thick. Hoop bar 1.3 cm. Red orb 3.8 cm. Faceted haft 4.0 cm wide and as deep. | The middle of the cloth wrap, on the haft's centre line. The crescent is up (+Y), its sharp inner curve faces +X, his painted side faces +Z. |

All the files are in `collections/fantasy-weapons/models/`:
- **Game models:** `x4-the-starfold-greatsword.glb`, `x7-the-cosmic-voidhammer.glb`, `x11-the-crimson-cleaver.glb` and
  `x13-the-crescent-moon-sickle.glb`. Each has a 1024 px colour picture (JPEG quality 85) and a 1024 px normal map
  (JPEG quality 80). Three have a glow map: the greatsword's galaxy panel and centre amethyst, the hammer's crystals,
  and the tiny stars inside the sickle's crescent.
- **Named parts, for live effects:** `blade` is the business end (the sword blades, the hammer's whole head, the
  sickle's crystal crescent), `hilt` is everything else. Nothing hangs on these four.
- **`manifest.json`:** now twenty-one weapons. Every size is marked "proposal": true.
- **`cutouts/`:** for each, the one view the model is matched to, with a see-through background.
- **`models-sheet-5.jpg`:** for each weapon, that view of his picture beside the model from the same angle, then five
  more views and the numbers.
- **`effects-viewer.html`:** all twenty-one weapons in one offline phone page. Previews: `effects-preview-<id>.jpg`.

## Each weapon

### X4 The Starfold Greatsword

Blade points: blade_base 0, 0.3531, 0 (where the blade comes out of the guard); tip -0.0076, 1.2454, 0. 0.892 m long.
Half-width at the base 0.1511.

**How the picture was read.**
- **Viewpoint:** one view only, treated as straight-on. In his painting the blade leans 8.9 degrees and the hilt 7.0, so the sword is straightened at the guard, and each half is painted from its own straightened copy of his picture. At 150 cm, 1 px is 0.84 mm.
- **Blade:** 89 cm from the guard to the point and 30 cm wide.
  - The outline is his: a raised pyramid shoulder at each corner by the guard, straight edges, a small wing on each side near the end, then a blunt angular point.
  - The crimson border is real flat faces laid out by hand on his facet lines: one row of big triangles meeting the edge every 19 to 21 cm, and a steeper narrow row up to the frame. Every other corner is tipped a little, so faces catch the light differently.
  - It is sharp at the edge and 2.2 cm thick at the top of the border.
- **Frame:** a gold strip 7.6 mm wide, ridged along its middle.
- **Panel:** sunken 3 mm (the blade is 1.6 cm thick there), flat, painted with his galaxy, glowing a little.
- **Gold on the panel:** his stars (the large eight-pointed one stands 1.2 cm high), the star by the guard, the star in the chevron near the point, and the branches from the guard are cut from his gold and raised as faceted ridges. The tiny sparkle stars are paint only.
- **Guard:** 69 cm from tip to tip, cut from his outline as one faceted piece whose faces slope up to a ridge along every arm and spike, so the arrowhead ends are real points. Up to 6.3 cm thick. Its gold straps and the small gold spikes are faceted ridges on top.
- **Gems:**
  - The centre amethyst is a cut stone 12.5 cm across, with an eight-sided girdle, six-sided table and crown facets. Its table is 1.7 cm above the girdle, about 1 cm proud of the guard. It glows a little.
  - The two small purple diamonds on the arms and the pommel's square gem are low cut stones.
- **Grip:** as wide as painted, 6.6 to 6.8 cm with its studs, and 0.75 as deep (4.6 cm, or 5.8 cm over the studs).
  - It is six-sided, matching the three rows of studs he painted, with every face covered in 6 mm four-sided pyramid studs.
  - A small tooth at each stud along the sides follows his serrated outline.
  - Its two ends run inside the pommel and the guard.
- **Pommel:** a faceted gold cage with corner points, cut from his outline (6.1 cm thick), with its gem standing proud.
- **Back:** there is no second view, so the back is the front copied straight through (a mirror image). It shares the front's texture.
- **Grip point:** the middle of the studded grip. Point up (+Y), his painted side +Z.

**What still doesn't match.**
- The hilt is straightened to line up with the blade, so the pommel is about 2 degrees off his picture at his angle.
- The gold is cut from colour and comes out fragmented in places: some branch segments and strap pieces are paint only, and tiny sparkle stars are not raised.
- The guard's and pommel's facets are made automatically (sloping from the outline to a ridge). They are the same style as his, but not his exact facet lines; his finer facets show as paint.
- The blade border's facets follow his main lines only; his smaller painted facets are paint.
- Gold and crimson can't shine differently (one material for the whole model), so gold looks flat and the warm viewer light tints everything slightly orange.
- The lower row of grip studs keeps his painted shadow, so the grip looks half in shadow face-on.
- Small dark gaps show where the pommel's edge sits on the grip.
- At 150 cm the grip is 6.6 to 6.8 cm wide, which is thick for a hand. The width is as painted; a smaller sword would fix it.
- Every depth is a proposal: blade 2.2 / 1.6 cm, guard 6.3 cm, pommel 6.1 cm, centre gem 7.1 cm overall.
- The back is a mirror of the front.

**Time.**
- About 90 minutes of helper work, most of it reading the picture and building the faceted method (first faceted weapon).
- 17 to 19 seconds of computer time per full build.

**Weakest three:** the hilt straightened against his bent painting; the gold cut from colour, patchy in places; the
facets matching his in style, not line for line.

**In the three looks.** No page errors. Shadow and Fate stay on the blade. The whole sword is in frame.

### X7 The Cosmic Voidhammer

Blade points: blade_base -0.214, 0.6823, 0 and tip 0.214, 0.6823, 0, the middles of the two striking crystals' flat tops. That is 0.428 m straight; the half-width is 0.117 (half the head's height). On this hammer the effects' line runs across the head from striking face to striking face.

**How the picture was read.** His picture is a turnaround sheet: front, side, back and three-quarter views, a call-out of the head and a grey wireframe, on a dark blue-grey background with a grid, guide lines, a ruler and captions. Only the hammer was used. The three straight views share the same rows, so heights match across them. The front view gave the outline and the front's paint, the side view every depth and the paint of the ends, and the back view the back's paint. The three-quarter views were used to check how the parts join. The background was found by colour, and the purple glow round the crystals was peeled off down to his ink outline.
- **Side blocks:** eight-sided dark iron blocks, 23 cm tall and 22 cm deep, as the side view's octagon shows. Their long edges are cut at 45 degrees (the light strip along each top in the front view) and both ends are bevelled. Two raised gold X marks and a raised purple diamond gem sit on the front face. The back view paints the backs plain, so they are plain.
- **Striking crystals:** a cushion-cut purple gem at each end, set in the block's bevelled iron frame. It has a flat top, eight sloping faces and eight star faces, and stands 3.4 cm proud. It glows a little.
- **Middle block:** a box 17 x 18 cm with all edges cut at 45 degrees. Its depth (17.8 cm) is not shown in any view and is a choice. The front carries a raised gold star with four long points and four short, each a ridge with a light and a dark face. The back carries a raised gold cross strap cut to the back view's gold, with four diamond studs.
- **Gold bands and spikes:** two eight-sided gold bands sit between the blocks. A large purple double-pointed spike on an eight-sided gold plate sits on top. Each side block has a small spike on top and one underneath.
- **Neck:** eight-sided dark iron with its flat faces front, back and sides: a tapering throat, a gold band, a collar with a gold diamond stud on each face, a gold band, an iron length with purple gems, and a gold ring.
- **Haft:** brown wood, eight-sided, 5.8 cm across, with the grain raised a little.
- **Grip:** purple leather with criss-cross brown straps, 18.5 cm long and 5.9 cm across, between two gold rings. The straps are raised where every view paints them brown.
- **Pommel:** a gold collar with four diamond studs, a short iron neck, then an eight-sided purple crystal point. It is 11.9 cm across the front and 10.2 cm front to back, as the narrower side view shows.
- **Faceted style:** every part is real flat faces meeting in crisp edges, in the game model too, because each face keeps its own direction. Each face is painted from the view that sees it most squarely. Tops and undersides copy a seen face of the same part.
- **Grip point (proposal):** the middle of the wrapped grip, where the middle of two hands sits.

**What still doesn't match.**
- **Where the views disagree:**
  - The back view shows the side blocks' backs plain, while the side view shows bumps on both edges and the brief said marks front and back. The back view was followed.
  - The side view shows a gem on the side faces of the neck, but the front view's outline shows no bump there. Those two gems are kept low (3 mm); the front and back gems stand 1 cm proud, as the side view shows.
  - The 3/4 view paints the pommel crystal grey; the other three views paint it purple. It is purple.
- **Striking crystals:** the built facets don't line up exactly with his painted facet lines.
- **Hidden faces:** the middle block's top has a faintly streaked strip across its middle, and the gold bands' hidden faces are streaky. No view shows these faces.
- **Colour:** under the viewer's warm light the gold reads brownish and the iron warmer than his cool grey. The crystals glow less than his painting.
- **Grip thickness:** at 110 cm the grip is 5.9 cm across, thick for a hand. A 75 cm hammer would bring it to 4 cm. His call.
- **Middle block depth:** it is a choice; no view shows it.

**Weakest three:** the striking crystals' facet lines against his painting, the warm-tinted gold and duller glow, and the streaks on the hidden top faces.

**In the three looks.** Shadow's smoke and haze hug the head only. Fate's veins, arcs and sparks cover the blocks and crystals, and the release ring spreads round the head. Nothing runs down the haft. The whole hammer is in frame with the star side facing.

**Time.** About 70 minutes of the helper's work: reading the four views, measuring and checking the outlines, building and checking. One full build takes 21 seconds.

### X11 The Crimson Cleaver

Blade points: blade_base -0.0123, 0.159, 0; tip 0.0898, 0.8005, 0. 0.650 m straight, 0.667 m along the middle of the
blade (16 points). Half-width at the base 0.0583.

**How the picture was read.**
- Views: the left view is flat-on and gives the outline and the paint. The right view gives the depth; it is turned about 40 degrees, not 30.
- Scale: the point is at row 29 and the pommel's end at row 1488. 1,459 px is 100 cm, so 1 px is about 0.685 mm.
- Blade:
  - I traced his facet lines as straight edges between 21 corner points. That gives 16 flat faces: 13 crimson and 3 gold.
  - Each face is a real flat plane. Its tilt (0.1 to 5.3 degrees) comes from its painted tone, light from the upper right.
  - The edge is 0.2 mm thick and the back up to 4.6 mm, so the blade is 0.9 cm through at most.
  - The gold band is 14 px (about 1 cm) wide along the cutting edge and runs up into the swept gold point.
  - The shoulder on the back is at about 28% of the length (row 403), not a third.
  - The point also has a short gold false edge on its back.
- Star design: his fine gold lines, raised 0.35 px, on both faces.
- Guard:
  - The bar is eight-sided in section and sags towards the middle, as drawn. The left end is a block with a band round it. The right end has two thin fins above a cut bar end (three points in all).
  - The boss is six-sided and stands in front of the collar. What looks like a diamond on it is a four-pointed star, raised on both sides.
- Grip:
  - The leather is oval, 3.9 x 3.5 cm, and slightly barrel-shaped. The depth comes from the right view (56 px against 54 px wide).
  - The gold spiral has three strands, 156 px a turn and 52 px between windings. It runs all the way round.
  - There are gold collars at both ends.
- Pommel:
  - An eight-sided block with a crimson strap down the middle and a gold belt round it.
  - A C buckle on the front only (as proposed), with studs and a faceted lower end.

**What still doesn't match.**
- The facet tilts and the blade's thickness are guessed from the tone and the depth view; his picture doesn't give them.
- The back is a mirrored copy of the front. The belt's back is plain strap; the spiral's back is worked out, not drawn.
- The guard fins are plates on the bar, not grown from it; there is a thin dark gap under the lower fin.
- The edges of his facets were curved slightly in places. They were straightened between the corners: flat planes need straight shared edges.
- There is slight stair-stepping on the back edge near the shoulder at very close range.

**Time.** 27 s per full build; the rendering checks took a few minutes.

**Weakest three:** the facet tilts, which are worked out from his light and dark, not shown; the back, which is the
front mirrored, with a worked-out spiral and a plain belt; the guard's fins, which are thin plates laid on the bar.

**In the three looks.** No page errors. Shadow and Fate stay on the blade and follow its curve.

### X13 The Crescent Moon Sickle

Blade points: blade_base 0.0009, 0.2578, 0 (where the neck enters the socket); tip 0.127, 0.51, 0 (the upper horn's point). 0.282 m straight, 0.504 m along the middle of the crescent. Half-width at the base 0.0439. blade_curve_m has 16 points from the socket to the upper horn.

**How the picture was read.**
- **Two views:** the picture holds two views side by side on a flat warm-grey background. The left view is flat-on and upright; it gives the outline and all the paint. The right, turned view is not an exact turn of the left one, so it was used only to judge depths. Because the background is grey, the cutout is made by colour distance from it. 1 px is 0.62 mm.
- **Crescent (the blade):** one piece of violet and deep-blue crystal. Its sharp edge is the inner curve, and its outer rim is blunt, about 3 mm. It is thickest (2.0 cm) nearer the outer rim.
- **Facets:** the lines and tone changes he painted were traced into 79 facets. Each facet is built as one truly flat plane. Neighbouring planes meet along his painted line in a straight, crisp crease (flat to within about 0.15 mm on average). Each facet has its own corner points in the game model, so it is shaded flat. The normal map carries only the fine relief.
- **Crystal paint:** the nebula and the tiny stars are paint. The 553 tiny white stars glow faintly; nothing else glows. The gold constellation is paint with a little relief.
- **Hoop:** an eight-sided bronze bar, 1.3 cm thick. It leaves the socket on the right and swings up round the opening. It ends in a point set into the crystal at the root of the upper horn, so crescent and hoop make a ring round a really open space. There are three eight-sided clamps on the bar.
- **Orb:** a cut red stone 3.8 cm across, built as a ball of 80 flat faces. It sits in a bronze cup ring round its lower-left half.
- **Socket:** a bronze block with a shield-shaped front plate (raised rim, eight-pointed star) and a peaked top. A riveted eight-sided band goes round the top of the haft. The block's hidden top and sides are painted from the shield's plain rim.
- **Haft:** rough-hewn wood in nine long chisel planes, so it is faceted, not round. It is as wide as painted on each row and a little crooked as painted.
- **Wrap:** dark-blue cloth wound a little over two turns going up, each turn over the one below. The gold stitching, star and sprigs are paint.
- **Butt:** an eight-sided bronze cap with four rivets and a faceted knob ending in a point.
- **The back:** a mirrored copy of the front, so the constellation, the socket's star and the wrap's star are on both sides (a proposal). The wrap's back is painted from the same place on the band in front. Nothing hangs.

**What still doesn't match.**
- **Back:** the back is not in his picture. It is the front mirrored, with the same facets and marks.
- **Facets:** where his lines are faint (the dark-blue middle), the facets are a best guess of the same size.
- **Crystal depth:** with the game model's one material, the crystal doesn't look deep or see-through.
- **Haft paint:** the wood grain is blocky in close-ups, because it is at the limit of the picture's pixels.
- **Wrap:** the cloth's ends make a straight seam visible from the side and back. Its turns are evenly spaced, where his vary slightly.
- **Socket:** tiny tan flecks show just under the shield's lower corners.
- **Bar tip:** the hoop's end is built as a point set into the crystal; in the picture it may only touch.
- **Haft depth:** a choice (equal to its width), not something the picture shows.
- **Bronze colour:** under the viewer's warm light it reads more orange than painted.
- **Release flash:** in Fate's release, the ring of light spreads through the open hoop.

**Weakest three:** the blocky haft wood in close-ups, the guessed facets in the dark middle, and the wrap's seam.

**In the three looks.** Shadow's smoke and motes hug the crystal crescent only. Fate's veins cover the crescent, arcs crackle along its edges, and the release ring spreads in its plane. Nothing reaches along the haft.

**Time.** The helper's work was long; the session ran out of notes once. Most of it went into tracing the facets and measuring the hoop's path. The model builds in 21 seconds.

## What the helpers found in the shared tools

Not fixed in the shared files; each helper worked round it in its own script.
- **`cutout.py` expects a black background.** A grey background, or a dark blue one with a glow round the crystals,
  needs its own mask by colour distance from the background. A soft purple glow has to be peeled back to his dark
  outline.
- **`make_sheet.py` finds his picture's edges by distance from pure black.** A near-black background that isn't
  black (the greatsword's is a dark grey) throws the model's size off on the sheet. Saving the view with its
  background painted black (`sheet-picture.png`, new in this batch) fixes it for one-view pictures too.
- **`lib17` gives each corner of the game model one rounded direction,** which melts a crisp edge. All four split
  the corners along the facet edges in their own scripts, and two wrote their own bake.
- **A thin blade's edge still bakes as bright fuzz** (the sickle and the cleaver bake front and back from separate
  halves, the messer's trick).
- **Runs with `python3 -I` leave a `__pycache__` folder** in the tools folder. `run_all.sh` now removes it.
- **Memory:** twice, with four sculpts being built and another helper's pictures being shot, the machine stopped a
  process for lack of memory. No build was lost. The build lock holds one sculpt at a time, but not the picture taking.

## What was used

- python3 with numpy, scipy, scikit-image and Pillow; trimesh, fast-simplification, xatlas, pygltflib and manifold3d.
- Headless Chrome with three.js, read from his Cast of Five repo, which was not changed. No Blender.
- The million-triangle sculpts stayed in memory and in `/home/claude/work/fw05/`.

## The coordinator's check (Dec 8, 2026)

- **Made its own sheet and close-ups for each weapon as it was handed back,** and read them at full size beside his
  picture before putting the weapon on the live page. All four were accepted at the first hand-back.
    - **Voidhammer:** reads as his from the front, side and back: the star, the X marks and gems, the gold cross on
      the back, the cushion-cut end crystals, the spikes, the banded neck, the wrapped grip, the crystal pommel.
      Blocks and crystals are crisp from every side.
    - **Greatsword:** reads as his: the folded crimson border, the galaxy panel in its gold frame, the raised gold
      stars, the spiked cross guard with the amethyst, the studded grip, the caged pommel. In the viewer's light the
      crimson is browner and darker than his, most on the lower half. Edge-on it is a real blade, thin at the edges.
    - **Sickle:** reads as his: the faceted crescent with its constellation, the hoop with three clamps and the red
      orb, the really open ring, the shield socket, the chisel-cut haft, the blue wrap, the butt cap. The crystal is
      paler and more lilac than his deep blue in the viewer's light.
    - **Cleaver:** reads as his: the slanting crimson facets, the gold edge and swept point, the star design, the
      guard with its block and fins, the spiral grip, the belted pommel. The back is a believable mirror.
- **Rebuilt all four from their scripts** with `run_all.sh` (1 minute 55 seconds). All four files came out byte for
  byte the same as the helpers'.
- **Shot the effects page** for all twenty-one weapons in the four looks: no page errors, every weapon in frame on a
  phone screen, effects on the `blade` part only. The page is 21.6 MB.
- **Not re-measured:** the sculpt triangle counts and the sizes inside each weapon, which are the helpers' numbers.
- **Questions for Christopher from this batch:**
    - Sizes: at 110 cm the hammer's grip is 5.9 cm across, and at 150 cm the greatsword's is 6.6 to 6.8 cm with its
      studs. Both are thick for a hand. Giant weapons, or smaller ones (the hammer at 75 cm has a 4 cm grip)?
    - The backs of the greatsword, cleaver and sickle are the front mirrored, with the same marks. Is that right?
    - Which faceted ones next? Left: X5, X6, X8, X9, X10, X12.
- All sizes, origins and grip points are proposals until he confirms them.
