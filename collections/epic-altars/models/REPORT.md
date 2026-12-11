# Epic Altars: report

Ten large altars, each a whole dressed scene: carved stone, candles, flowers, cloth, bells, bones and lights. They run from
romantic (01) to creepiest (10). Each is one GLB, about 5 to 6 metres across, Y up, 1 unit = 1 metre, the altar's
centre at the origin on the ground.

![The ten altars at night](../night-sheet.jpg)

## The models

| # | Name | Land | Mood | Game triangles | Detailed stone | Candle lights | File |
|---|---|---|---|---:|---:|---:|---|
| A01 | The Lovers' Bower | Home Isle | Romantic | 203,372 | 14.9 million | 8 | [GLB](01-lovers-bower.glb) |
| A02 | The Moonmere Mirror | Mirrormere | Dreamy | 126,294 | 17.8 million | 7 | [GLB](02-moonmere-mirror.glb) |
| A03 | The Bell of Vows | The Heartwood | Tender and solemn | 136,148 | 35.2 million | 8 | [GLB](03-bell-of-vows.glb) |
| A04 | The Hourglass Reliquary | Glass Desert | Mysterious | 102,738 | 16.8 million | 10 | [GLB](04-hourglass-reliquary.glb) |
| A05 | The Sun Shrine of the Mesas | Red Mesas | Fierce and grand | 106,916 | 20.8 million | 11 | [GLB](05-sun-shrine-of-the-mesas.glb) |
| A06 | The Reaping Hearth | Harvest Downs | Warm, turning uneasy | 211,177 | 18.8 million | 8 | [GLB](06-reaping-hearth.glb) |
| A07 | The Frostcrown Oracle | Frostcrown Peaks | Lonely and cold | 88,350 | 21.0 million | 7 | [GLB](07-frostcrown-oracle.glb) |
| A08 | The Wrecklight Shrine | The Stormwall | Mournful | 90,622 | 21.5 million | 8 | [GLB](08-wrecklight-shrine.glb) |
| A09 | The Midnight Rookery | Northwood | Creepy | 124,073 | 14.8 million | 14 | [GLB](09-midnight-rookery.glb) |
| A10 | The Drowned Lamp of the Fen | Bogmire Fen | Creepiest | 146,905 | 13.4 million | 12 | [GLB](10-drowned-lamp-of-the-fen.glb) |

- **The stone** is a light game model (2,700 to 11,300 triangles) carrying a 2048 x 2048 texture baked from a very
  detailed version of the same stone (13 to 35 million triangles: carved stars, runes, joints, chips and moss). Each GLB
  has its colour, normal (surface detail), roughness and metal, and glow textures.
- **The dressing** (candles, flowers, cloth, props) is plain geometry with vertex colours. Things that shine (candle
  flames, lantern glass, glowing runes, the star-galaxy hearts) are glowing materials.
- **Lights:** each altar carries its candle lights as glTF point lights (`KHR_lights_punctual`). Apps that don't read
  them just leave them out.
- **The phone viewer:** [`items-viewer.html`](items-viewer.html) is one 15 MB file with all ten, the game's own night
  look, turn with a finger, Night/Day and Close/Far. Download it, then open it.

## Pictures

- `models-sheet.jpg`: all ten GLB files as a plain 3D app shows them (daylight, no game shaders). This is the check
  that the GLB files are right.
- `shots/`: three pictures of each altar in the game's look (night close, night far, day), made with the game's
  shaders rebuilt in a stand-alone renderer.

![The GLB files](models-sheet.jpg)

## What doesn't match, honestly

- No pictures of his yet. The prompts are written (`../prompts.md`); the altars were built from the look of his
  existing altars and his lore art. When his pictures come in, they go in `../art/` and can be used to repaint.
- The game's candle flame has one colour (white to violet), so orange fire, blue flames and the sun-bowl fire are
  glowing shapes, not real flames. In the GLB files every flame is a plain glowing shape.
- Smoke is left out of the GLB files (it is a moving see-through effect in the viewer). Glass, mist and the moonbeam
  are solid in the GLB, see-through only roughly in the viewer.
- The star-galaxy hearts (01, 02) are animated in the viewer and plain glowing purple in the GLB.
- The Drowned Lamp of the Fen comes with its peat bank, about 50 m across, so whole-model views look far away.
- The Frostcrown scythe is hard to see from the usual camera. The horned skull is lilac on every altar that has one.
- The viewer page has not been opened in a real browser yet (none was available where it was built).

## How it was made

`tools/epic_altars/` (see its README). The ten were planned in `tools/epic_altars/altars.json`; one helper per altar
wrote the stone shapes and the dressing (the first altar was built directly and set the method), the stone was baked from the detailed model, and every
altar was checked in pictures before it was kept.

## Check (Dec 11, 2026)

All ten GLB files written and opened again with a separate reader: textures land on the right faces (gold star floors,
carvings and inlays where they belong), colours match the game pictures, nothing missing but the smoke. Sizes 5.6 to
11.4 MB, 88,350 to 211,177 triangles each.
