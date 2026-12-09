# Fantasy weapons, batch 4: the knives

Christopher asked for "the rest of the knives". These are the nine knife pictures that had no model yet. Six were built
first: three painted ones (`.png`) and three realistic ones (`.jpg`), by six helpers at the same time, one knife each.
After he saw them, five were changed (two made smaller with oval grips, one given a flatter grip, one made bigger, one given its
mark on both sides) and the two daggers and the messer were added, by three more helpers. The models go to
`collections/fantasy-weapons/models/` like every other weapon, and the honest report is in that folder's `REPORT.md`
(batch 4 and its second round).

The folder is a copy of `tools/fantasy_weapons_03/` (same sculpt, thin, bake and save steps, same named parts for live
effects). What is different in this batch:

- **The sheet and the quick check find a `.png` or a `.jpg` picture,** and pad a picture that isn't square instead of
  squashing it.
- **Six helpers shared one machine.** Each ran its script through a lock so only one million-triangle sculpt was in
  memory at a time: `flock /home/claude/work/fw04/build.lock python3 item<...>.py`.
- **A grip's depth can't be seen in a picture.** In the second round every grip is oval: as wide as painted and about
  three quarters as deep (a choice, written in `docs/decisions.md`). The seax and the kukri are painted while round,
  then flattened, so the paint doesn't smear.
- **Each item script works round the shared tools' weak spots itself** (they are listed in `REPORT.md` and in
  `docs/technique.md`), so the shared files are unchanged from batch 3 apart from the first point above.

## Files

| File | What it does |
| --- | --- |
| `item01_faire_cutlers_knife.py` | 01 Faire Cutler's Knife: wavy patterned steel, plum handle, lilac ribbon that hangs. |
| `item04_owl_hush_knife.py` | 04 Owl-Hush Knife: owl-wing guard, birch grip, owl-head pommel with glowing eyes, two feathers that hang beside the head. 32 cm (was 27). |
| `itemP4_plain_lantern_hanger.py` | P4 Plain Lantern Hanger: curved blade, brass bolster with a lantern mark on both sides, knuckle bow. |
| `itemP5_plain_jester_rondel.py` | P5 Plain Jester Rondel: steel spike, round copper guard disc, spiral leather grip, wheel pommel with two masks. |
| `itemR3_bladesmiths_messer.py` | R3 The Bladesmith's Messer: 74 cm curved blade with a fuller, square cross-guard with a nail, walnut slabs, beaked cap. |
| `itemR4_broken_back_seax.py` | R4 The Broken-Back Seax: chevron-patterned blade, brass collar, oval antler grip. 36 cm (was 45). |
| `itemR5_ironwood_camp_knife.py` | R5 The Ironwood Camp Knife: clip-point blade, brass guard, flat-oval stacked leather grip, braided lanyard that hangs. |
| `itemR6_mountain_kukri.py` | R6 The Mountain Kukri: forward-bent blade, brass bolster and cap, oval ringed horn grip. 40 cm (was 45). |
| `itemR10_shell_guard_main_gauche.py` | R10 The Shell-Guard Main-Gauche: notched needle blade, long quillons, sail-shaped shell guard, side ring, wired grip. |
| `kit.py`, `lib17.py`, `cutout.py`, `render.py`, `montage.py` | Shared tools, as in batch 3. |
| `make_manifest.py` | Adds this batch to `manifest.json` (keeps the other weapons). |
| `make_sheet.py` | The proof sheet: his picture beside the model from the same angle, then five more views. |
| `check.py`, `phone_picture.py` | Quick checks and one phone-shaped picture per model (into the scratch folder). |
| `run_all.sh` | Rebuilds all nine models, the manifest, the two sheets (`models-sheet-4.jpg`, `models-sheet-4b.jpg`) and the phone pictures. |

Each item script says at the top, in plain words, how its picture was read.

## Run them

```
pip install --break-system-packages numpy scipy scikit-image pillow trimesh fast-simplification xatlas pygltflib manifold3d playwright
cd tools/fantasy_weapons_04
./run_all.sh
```

Numbers are saved to `/home/claude/work/fw04/<id>.json`. The million-triangle sculpts are never saved in the repo.
three.js is read from his Cast of Five repo (`lib/three`), read only.
