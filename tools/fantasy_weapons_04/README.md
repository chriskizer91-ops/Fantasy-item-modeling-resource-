# Fantasy weapons, batch 4: the knives

Christopher asked for "the rest of the knives". These are the six knife pictures that had no model yet: three painted
ones (`.png`) and three realistic ones (`.jpg`). Six helpers built them at the same time, one knife each. The models
go to `collections/fantasy-weapons/models/` like every other weapon, and the honest report is in that folder's
`REPORT.md` (batch 4).

The folder is a copy of `tools/fantasy_weapons_03/` (same sculpt, thin, bake and save steps, same named parts for live
effects). What is different in this batch:

- **The sheet and the quick check find a `.png` or a `.jpg` picture,** and pad a picture that isn't square instead of
  squashing it.
- **Six helpers shared one machine.** Each ran its script through a lock so only one million-triangle sculpt was in
  memory at a time: `flock /home/claude/work/fw04/build.lock python3 item<...>.py`.
- **Each item script works round the shared tools' weak spots itself** (they are listed in `REPORT.md` and in
  `docs/technique.md`), so the shared files are unchanged from batch 3 apart from the two points above.

## Files

| File | What it does |
| --- | --- |
| `item01_faire_cutlers_knife.py` | 01 Faire Cutler's Knife: wavy patterned steel, plum handle, lilac ribbon that hangs. |
| `item04_owl_hush_knife.py` | 04 Owl-Hush Knife: owl-wing guard, birch grip, owl-head pommel with glowing eyes, two feathers that hang. |
| `itemP4_plain_lantern_hanger.py` | P4 Plain Lantern Hanger: curved blade, brass bolster with a lantern mark, knuckle bow. |
| `itemR4_broken_back_seax.py` | R4 The Broken-Back Seax: chevron-patterned blade, brass collar, antler grip. |
| `itemR5_ironwood_camp_knife.py` | R5 The Ironwood Camp Knife: clip-point blade, brass guard, stacked leather grip, braided lanyard that hangs. |
| `itemR6_mountain_kukri.py` | R6 The Mountain Kukri: forward-bent blade, brass bolster and cap, ringed horn grip. |
| `kit.py`, `lib17.py`, `cutout.py`, `render.py`, `montage.py` | Shared tools, as in batch 3. |
| `make_manifest.py` | Adds this batch to `manifest.json` (keeps the other weapons). |
| `make_sheet.py` | The proof sheet: his picture beside the model from the same angle, then five more views. |
| `check.py`, `phone_picture.py` | Quick checks and one phone-shaped picture per model (into the scratch folder). |
| `run_all.sh` | Rebuilds all six models, the manifest, the sheet and the phone pictures. |

Each item script says at the top, in plain words, how its picture was read.

## Run them

```
pip install --break-system-packages numpy scipy scikit-image pillow trimesh fast-simplification xatlas pygltflib manifold3d playwright
cd tools/fantasy_weapons_04
./run_all.sh
```

Numbers are saved to `/home/claude/work/fw04/<id>.json`. The million-triangle sculpts are never saved in the repo.
three.js is read from his Cast of Five repo (`lib/three`), read only.
