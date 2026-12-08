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
