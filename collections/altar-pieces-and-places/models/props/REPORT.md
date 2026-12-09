# Props, batch 1: the three lanterns

Made Dec 9, 2026, with Opus 5.5 at extra-high effort, from the three pictures Christopher named: "model the three
lanterns first using the same script as the swords though I know that these are not as flat as the weapons have been,
so you may have to adjust the script". Three helpers built one lantern each at the same time; each section below is
that helper's report, saved here by the coordinator, whose own check is at its end. The method is `docs/technique.md`
("What the lanterns taught") and the scripts are in `tools/props_01/`.

![His pictures beside the game models](models-sheet.jpg)

## What was made

| Lantern | Sculpt | Game model | File | Size (proposal) | Origin (proposal) |
|---|---:|---:|---:|---|---|
| Signal Lantern (U1-p3) | 2,947,206 triangles | 12,538 (metal 11,962, glass 576) | 1,551 KB | 36 cm from the feet to the top of the ring; 18.3 cm wide, 14.1 cm deep | The middle of the base, on the floor |
| Foxfire Lantern (U5-p3) | 2,664,766 | 14,756 (lantern 11,391, glass 975, bracket 2,390) | 1,086 KB | The lantern 34 cm tall and 16 cm across; 38 cm with the bracket | The point it hangs from, in its small ring |
| Faire Lantern (N1-p3) | 2,890,304 | 12,248 (brass 6,840, paper 2,688, bead and tassel 2,720) | 883 KB | The globe 30 cm across; 55.5 cm from the ring to the end of the tassel | The inside top of the hanging ring |

All the files are in `collections/altar-pieces-and-places/models/props/`:

- **Game models:** `u1-p3-signal-lantern.glb`, `u5-p3-foxfire-lantern.glb`, `n1-p3-faire-lantern.glb`. Each has a
  colour picture, a normal map and a glow map (1024 px; the Signal Lantern's colour and glow are 2048 px).
- **Named parts:** `body` is the metal and frame; `glow` is the lit glass or paper; `charm` (Faire Lantern) is the bead
  and tassel, with its own origin where it hangs, so it can swing; `mount` (Foxfire Lantern) is the wall bracket and
  big ring, which a game can leave out.
- **`manifest.json`:** every size marked as a proposal, plus `base_point`, `top_point`, `hang_point`, `glow_center`,
  `glow_radius_m`, `glow_color`, `sides` and the angle the picture looks from.
- **`cutouts/`:** his three pictures with see-through backgrounds.
- **`models-sheet.jpg`:** for each lantern, his picture beside the model from the same angle, then front, side, back,
  top and three-quarter views, then the numbers.
- **`objects-viewer.html`:** all three in one offline phone page (6.1 MB) with Plain, Shadow and Fate, a Light button
  and, for the two that hang, a Sway button. Previews, left to right lit, light off, Shadow, Fate, mid-sway (for the
  Signal Lantern, which stands, the last is lit again): `objects-preview-<id>.jpg`.

![The Signal Lantern on the page](objects-preview-u1-p3-signal-lantern.jpg)
![The Foxfire Lantern on the page](objects-preview-u5-p3-foxfire-lantern.jpg)
![The Faire Lantern on the page](objects-preview-n1-p3-faire-lantern.jpg)

## What all three share

- **Built all the way round.** Each lantern's sides were counted from his picture, and the first reading was wrong
  twice (the two iron lanterns have six sides, not eight; the globe has twelve ribs and seven hoops).
- **Hidden sides are his paint turned round.** Nothing is invented; a hidden side copies a side he painted.
- **Every lit pane carries his front pane.** His side panes are squeezed and soft, and were dull when turned to face
  the viewer. So from his own angle the side panes of the Signal and Foxfire lanterns are brighter and sharper than he
  painted them. This is the main thing for him to accept or change.
- **Glass and paper are solid paint with a glow,** not see-through. Small pierced work is painted dark and pressed in.
- **His painted light is in the colours,** so highlights stay put when a lantern turns.

## Signal Lantern (U1-p3)

**His picture:** `art/refs/u1-the-broken-watchtower/objects/signal-lantern.png` (1254 x 1254 px)
**Script:** `tools/props_01/itemU1p3_signal_lantern.py`
**Model:** `models/props/u1-p3-signal-lantern.glb`

**What was made:** one game model of his Signal Lantern, painted from his picture. It has two parts: `body` (all the metal) and `glow` (the six purple glass panes, which light up).

### Numbers
| | |
|---|---|
| Detailed sculpt | 2,947,206 triangles |
| Game model | 12,538 triangles (body 11,962, glow 576) |
| File | 1,551 KB (colour and glow maps 2048 px, so the paint is as sharp as his picture) |
| Sharpness | about 1.5 texture pixels for each pixel of his picture on everything he shows |
| Size (proposal) | 36 cm from the bottom of the feet to the top of the carrying ring; 18.3 cm wide, 14.1 cm deep |
| Sides | 6 |
| Origin (proposal) | middle of the base on the floor; his painted front (the hinge face) faces forward |
| Hang point | inside top of the carrying ring, 35.4 cm up |

### How his picture was read (proposals until he confirms)
- **Sides:** six, with every corner equal (120°). The front and back faces are wider (8.9 cm) than the four angled faces (6.9 cm). A regular six-sided shape misses his corners by 9.6 px; this one misses by 1.6 px.
- **View:** a perspective picture. His eye is level with the compass roses, so the base is seen a little from above and the dome a little from below, and the lantern is turned 3°. He drew the top with less perspective and slightly right of centre; the model stays straight.
- **From the bottom up:**
  - six blocky feet: two front, one under each side corner, two at the back that the picture can't show
  - a bottom slab 18.4 cm across
  - a band of little pointed arches
  - a mossy top slab
  - the cage's bottom rail
  - six corner posts with bolt heads
  - on each face a door-shaped frame whose arch is round at the sides and comes to a point under the cornice, with two clover holes above it
  - purple glass behind the frame
  - four bars from the arch's feet and the lower corners to the top and bottom of the compass ring, and a level bar through the ring
  - the compass rose: a four-pointed star inside the ring, with four spikes outside it carrying the points on
  - two hinges on the front face's right post only
  - a riveted cornice, wider than the cage
  - an oval dome with nine ribs and a clover hole in each segment
  - a collar and small cap
  - a riveted strap loop holding the big upright carrying ring
- **Where this differs from the coordinator's first reading:** six feet, not four; the bars meet the ring at its top and bottom, they don't cross in an X through the middle; the star has four separate outer spikes; the dome has nine ribs; the arches are round-shouldered with a point, not a simple gothic arch.

### Choices for the parts the picture can't show (all proposals)
- **Every pane carries his front panel:** the glass with his chimney and pink-white fire, the arch, the clover holes, the bars, the compass star, and the glow. The back face has it turned half round. The four angled faces have it turned round and narrowed to their width (70%), so their compass rings are upright ovals and their stars and bars a little slimmer.
- Hidden corners copy the front face's corners. Hidden dome segments copy the front segment. The collar and cap repeat their front sixth all round. Hidden feet copy the front foot on the same side.
- Tops he couldn't see (he looked up at them) borrow his paint from parts he painted well: the cornice's top from the base's top ledge, the collar and cap tops from the dome's plain band.
- Depths are proposals: the bars stand a little in front of the glass, the star's middle is raised, relief is gentle, the painted clover holes are pressed in.

### What doesn't match (honest list)
- **From his own angle, the two side panes show the front's chimney and fire squeezed,** instead of the paler side panes he painted there (his left one warm). Accepted, so that every side is bright when the lantern is turned.
- **Walking round, the same bright panel shows on all six faces.** The back-angled posts are mirror copies of the front-angled ones, so their rust marks mirror.
- Hidden faces with their own paint are a little less sharp (about 0.9 texture pixels per picture pixel against 1.5 on what he shows).
- The hinges are on the front face's right post only, as he painted them.
- The clover holes above the arches and in the dome are painted dark and pressed in, not cut through. The little arches round the base are painted and pressed in, not cut.
- The glass chimney is painted on the glowing pane, not modelled.
- The ring's bright glints are his painted light. They repeat round the ring and stay put when it turns, and there is a thin pale line on the top edge of the strap collar.
- He painted the top (dome, collar, cap, strap, ring) with less perspective than the rest and 6 px right of the middle. The model stays straight, so through a true camera the dome looks a little taller and higher than in his picture.
- Under a game's light the model looks darker than his painted light; the colours are his.
- One hidden bolt tip (about 1 mm across, never seen) is a single colour.

### Coordinator's check
Three hand-backs. The first had the right shape (six sides, six feet, nine dome ribs, counted against his picture) but
blurred paint: 0.6 texture pixels for each pixel of his picture. The second was sharp from his angle, with the gap under
the dome closed and the moss green, but the four angled faces were dull when turned to face the viewer. The third gives
every face his front panel. Looked at full size, beside his picture: the matched view, the 100% crops of the front
face, base and top, the six faces face-on, and the glow-off side-light picture. It reads as his lantern from his angle
and is bright from all six sides. Seen myself: the side panes brighter than he painted them from his angle, and the
dome a little taller than his. Accepted.

---

## Foxfire Lantern (U5-p3)

**His picture:** `art/refs/u5-the-peat-cutters-hut/objects/foxfire-lantern.png` (1254 x 1254 px)
**Script:** `tools/props_01/itemU5p3_foxfire_lantern.py`
**Model:** `models/props/u5-p3-foxfire-lantern.glb`

A bronze lantern with green glass and green fire, hanging by two rings from a forged wall bracket. Modelled from his picture: a 2.66-million-triangle sculpt baked onto a 14,756-triangle game model.

### Numbers
| | |
|---|---|
| Sculpt | 2,664,766 triangles |
| Game model | 14,756 (lantern 11,391 · glass 975 · bracket 2,390) |
| File | 1,086 KB |
| Lantern height | 34 cm (proposal) |
| Width at the bands | 16 cm |
| With bracket | 20 × 38 × 16 cm |
| Sides | 6 |
| Origin (proposal) | the top of the small ring's hole, where it hangs on the big ring; the lantern hangs below; his front toward the viewer |

Parts: the lantern (`body`), the glass (`glow`), the bracket and big ring (`mount`, which a game can leave out).

### How his picture was read
- **Six sides, not eight.** One pane faces you, the two beside it show at half width, and the outer posts stand on the outline.
- **Seen almost level, with a little perspective.** The top band is seen from slightly below and the bottom band from slightly above. Each height was painted from its own small angle. The lantern is turned 4°.
- **The bracket.** A flat forged strap. Its left end is a flat round eye lying level, and the big ring passes down through the eye's hole. The strap arcs down the right side, has a plate with two rivets, and ends in an upturned curl.
- **The big ring** is painted taller (188 px) than wide (168 px), so it is turned about 25°. **The small ring** is turned 38° the other way, which lets it truly hang in the big ring. It passes into the ball knob on the cap.
- **From the top down:** cap, slotted vent, a dome with six ribs and round holes (moss on the right shoulder), and a wide band with ball studs.
- **The panes.** Six riveted posts with two studs each. Each opening is traced from his front pane: straight sides, two cusps each side, a round top lobe, and rounded corners at the foot. A cusped frame runs round the arch, with a sill along the foot and a small stud above each arch.
- **The bottom.** A wide band with studs. The bowl has raised flat leaves with pointed hollows between them; four hollows show in his picture. Then a flange with three ball feet (two show) and a turned finial ending in a ball.

### Choices (proposals for him to confirm)
- Size: 34 cm tall, 16 cm across the bands.
- The bracket reaches to a wall on the right. Its strap is 7 mm thick and sits 9 mm behind the lantern's centre line, where the turned big ring passes through the eye. His picture doesn't show depth.
- The small ring is part of the lantern and doesn't swing on its own.
- Every pane carries his front pane's glass and fire, turned round the axis: the three hidden panes and also the two side panes. He painted the side panes softer and paler, at half width, and turned to face you they were muddy. So the bright fire and the yellow-white glow at its foot repeat on all six panes. The frames, plates and posts beside them keep his own paint. Round parts copy themselves one, two or three panels round, so the posts, ribs, studs and hollows line up all the way round. The back foot copies the left foot, and the back of the bracket copies its front.

### What doesn't match (honest list)
- **From his angle the two side panes show the front pane's fire squeezed to half width,** brighter and sharper than the soft, pale fire he painted there (accepted, so that every pane holds up when the lantern is turned).
- **All six panes carry the same fire;** no pane has its own.
- **Gold highlights on the dome repeat** round the back, because the back copies the front.
- **Vent slots and dome holes** are painted and sunk slightly, not cut through.
- **The bowl hollows** are real in the detailed sculpt (2 mm deep); on the game model they come from the baked shading. Their spacing follows his picture at the front, so the leaves aren't all the same width.
- **The small ring** sits about 1 px higher than painted, and the big ring is 5 px shorter than painted at the bottom. That is needed for one ring to hang in the other without passing through it.
- **The little block where the strap meets the eye is gone:** his picture shows only a seam there.
- **Purple rim light** from his picture shows on the top of the big ring and the back of the eye. On the strap's edges it was swapped for the bronze just inside.
- **Up close the finial ball looks slightly many-sided.**
- **From his angle** the bands curve a little less than in his painting, because the viewer has no perspective.

### Coordinator's check
Looked at the proof sheet, the raking-light pictures and the six-pane grid at full size beside his picture. The first
hand-back read as his lantern from his angle, but the two side panes were muddy when turned to face the viewer; it was
sent back once, and now all six panes are crisp. Counted the sides myself against his picture (front pane full width,
side panes half width): six is right, not the eight in the first reading. Rings open, bracket separate. Accepted at
the second hand-back.

---

## Faire Lantern (N1-p3)

**His picture:** `art/refs/n1-the-cutlers-stall/objects/faire-lantern.png` (515 x 724 px, dark plum background)
**Script:** `tools/props_01/itemN1p3_faire_lantern.py`
**Model:** `models/props/n1-p3-faire-lantern.glb`

### What was made
A hanging festival lantern with:
- a flattened paper globe on a brass frame of 12 ribs and 7 hoops, with small rivets where they cross;
- brass collars above and below, each with a pierced band;
- a hanging ring through a knob on a turned cap;
- a leafy finial under the bottom collar;
- a plum bead and a long tassel.

It started as a 2.9-million-triangle sculpt, baked onto a light game model and painted from his picture. It has three parts:
- the brass (`body`);
- the paper (`glow`), which glows warm, brightest low in the middle as he painted it;
- the bead and tassel (`charm`), which hang from the finial and can swing.

### Numbers
| | |
|---|---|
| Sculpt | 2,890,304 triangles |
| Game model | 12,248 triangles (brass 6,840, paper 2,688, bead and tassel 2,720) |
| File | 883 KB |
| Size (proposal) | globe 30 cm across, 19.4 cm tall between the collars; 55.5 cm from top of ring to end of tassel |
| Other sizes | ring 4.3 cm, top collar 14.2 cm, bottom collar 13.3 cm, bead 3.6 cm, tassel 12.3 cm long |
| Sides | 12 (round) |
| Seen from | a little below: 6° at the middle of the globe, 10° at the ring, 3° at the bottom collar; turned 3° |
| Origin (proposal) | inside top of the hanging ring, where a hook holds it; the lantern hangs below; flower to the front |
| Swing point | bottom of the finial, 37.9 cm below the hook point |

### How his picture was read
- **Seen from below.** Every hoop arches up in the middle and the underside of the bottom collar shows.
- **The globe.** Round from above, about 0.82 as tall as it is wide.
- **The ribs.** Six show at the front, so 12 all round. The flower window is twice as wide as the other panels, so there are two flower windows (front and back) and five sprig panels on each side.
- **The hoops.** 7, with bright rivets where they cross the ribs on the five middle hoops.
- **The top collar.** A rolled rim, a pierced band of linked ovals with a diamond, then a rolled rim and a lip.
- **The bottom collar.** A rolled rim, a pierced band, and a rolled rim whose underside shows.
- **The finial.** Bell-shaped with eight leaves.
- **The tassel.** 16 plum-pink cords round the outside and 8 inside, with gold strands and gold tips, flaring toward the bottom.
- **Halo and background.** The warm halo round the globe is light in the air, not lantern, so it is left out. The plum background is removed by colour.

### Choices that are not in his picture (proposals)
- **The motifs round the back:** flower, five sprig panels, flower, five sprig panels. The back flower is his front flower turned round. The far sprig panels copy the sprig panel beside the flower.
- **Other hidden surfaces copy what he painted:** the paper tucked under the collars is mirrored paper; the top of the top collar is plain turned brass; the back halves of the collars, cap, finial and bead copy their fronts; the hidden cords copy front cords.
- **The pierced bands** are painted dark in the openings and pressed in, not cut through.
- **Size and origin** are proposals for him to confirm.

### What doesn't match
- **The paint is a little softer than his picture,** which is small. The flower, sprigs and pierced bands are softer than his.
- **His lilac edge light** on the globe's upper left is painted on, so from the left side one panel shows a pale lilac sheen.
- **In the viewer's warm light** the paper looks more salmon and the brass browner than in his picture. Without lights the colours match his.
- **Straight down from above,** the paper tucked under the top collar looks a little streaky.
- **His parts are not quite on one line** (the ring, collars, globe and tassel sit up to 5 px apart). The model is built straight, with each part painted from where he put it.
- **The tassel's cord ends** are slightly uneven, as he painted, but the exact lengths are made up.

### Where the picture differed from the coordinator's first reading
- Seen from below, not from above: the hoops arch up in the middle.
- 12 ribs, with a front flower window twice as wide as the others.
- 7 hoops, not about five.
- The top collar has a rolled rim and a lip under its pierced band, not one rim.
- The finial is a bell with eight leaves; the ring threads through a small knob on a turned cap.
- The cords have gold tips as well as gold strands.

### Coordinator's check
Looked at the proof sheet and the all-sides picture at full size beside his picture. It reads as his lantern from his
angle and from the side, back, above and below: the flower, the ribs and hoops, both pierced collars, the bead and the
tassel are all there and in his colours. Accepted at the first hand-back. Seen myself: the pale lilac patch on one
panel from the left, and the streaky paper straight down from above, both as listed.

---

## Changes to the shared tools

- `make_sheet.py` finds a prop's picture through its catalog row (his prop pictures are in sub-folders), and its
  heading says "Fantasy Objects".
- Still open: `render.py` has no perspective view and no way to dim the glow; `lib17.uv_layout` spreads a lantern's
  many small parts thin (the Faire and Signal scripts pack their own textures); `lib17.write_glb_nodes` gives every
  part one non-metal material.
