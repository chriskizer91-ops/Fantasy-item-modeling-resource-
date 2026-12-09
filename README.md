# Fantasy Item Modeling Resource

Painted fantasy weapons and items, and the 3D game models made from them. Each model is a light game mesh (about 5,000
triangles) with colour and surface detail baked from a 1 to 4 million triangle sculpt, saved as GLB.

![Fantasy Weapons](collections/fantasy-weapons/contact-sheet.jpg)

## Collections

| Collection | What's in it | Pictures | 3D models |
| --- | --- | ---: | ---: |
| [Fantasy Weapons](collections/fantasy-weapons/) | Knives, daggers, swords, axes, spears and magic weapons; realistic swords, knives, spears, pikes and staffs; Bog Oak Knife variants | 24 of 60 | 2 |
| [Ritual Items](collections/ritual-items/) | Ritual knives and scythes, bangles, necklaces, a ring, a bell, altar pieces | 17 of 17 | 17 |
| [Altar Pieces and Places](collections/altar-pieces-and-places/) | Candle arrangements, charms and books for altars; the outsides and insides of nomad tents and ruins, with reference packs and props. Five building models so far: the Old Stone House, the Broken Watchtower, the Castle Gatehouse, the Herders' Round Tent and the Fortune Tent; all can be walked through | 45 of 59 | 5 |

Each collection folder has the same layout:

```
collections/<collection>/
  README.md          picture gallery with what's done
  contact-sheet.jpg  every picture on one sheet
  catalog.csv        one row per item: name, kind, size, picture and model paths, lore
  art/               the painted pictures (the source for every model)
  models/            GLB game models, proof sheets, a phone viewer, REPORT.md
  prompts.md         the picture prompts, where there are any
```

## Finding things

- **Every item in one file:** [`index.json`](index.json) lists every item in every collection with its picture and
  model paths. Agents and scripts should start there.
- **How the models are made:** [`docs/technique.md`](docs/technique.md), with the scripts in
  [`tools/items_01_17/`](tools/items_01_17/) (ritual items), [`tools/fantasy_weapons_01/`](tools/fantasy_weapons_01/)
  (the first weapons) and [`tools/ruins_01/`](tools/ruins_01/) (buildings).
- **Decisions so far:** [`docs/decisions.md`](docs/decisions.md). **Where the work stands:** [`docs/HANDOFF.md`](docs/HANDOFF.md).
- **After adding pictures or models:** update the collection's `catalog.csv`, then run
  `python3 tools/build_index.py` to rebuild `index.json`, the galleries and the contact sheets.

## Effects: one model, many looks

[`effects/weapon-effects.js`](effects/) draws live effects on top of any weapon model in three.js (Shadow, and Fate:
purple-black energy charging up). The models stay plain; the looks are code, so one GLB has many looks.

## Buildings you can walk through

A building is one GLB with named parts (`house`, `roof`, `door`, `props`, `ground`), a doorway that is a real opening
and a door that swings on its hinge. Its viewer has an outside view (turn the building) and a walk view (a camera at
eye height that goes in through the door and looks round); the walker bumps into the model's own walls. The first one
is [the Old Stone House](collections/altar-pieces-and-places/models/REPORT.md); download
[`ruins-viewer.html`](collections/altar-pieces-and-places/models/ruins-viewer.html) and open it on a phone.

## Using the models

GLB files open in any glTF viewer, Blender, three.js, Godot, Unity (with a glTF importer) and Unreal. Sizes are real
world metres. Blades have their origin at the middle of the grip with the blade pointing up (+Y). Buildings have their origin at
the middle of the floor plan at ground level, with the door wall facing +Z, and their manifest gives the door hinge,
the inside floor and the walking numbers. Each collection's
`models/manifest.json` and `REPORT.md` give the size, origin and triangle counts of every model. Fantasy Weapons GLBs
keep the blade as its own node (`blade`, the rest `hilt`, a hanging charm `charm`) for live effects; their manifest
gives the blade's base and tip points.

## License

Not chosen yet.
