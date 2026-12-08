# Fantasy weapons, batch 1: the scripts

These scripts turn Christopher's pictures in `collections/fantasy-weapons/art/` into 3D game models in
`collections/fantasy-weapons/models/`. They are a copy of `tools/items_01_17/` (the same five steps: cut out, sculpt
in fine detail, paint from the picture, thin to a game model and bake, save and check), with two additions for live
effects:

- **Named parts.** Each GLB keeps the blade as its own node `blade`; everything else is `hilt`; a hanging charm is
  `charm`, with its own origin where it hangs so it can swing. All parts share one texture.
- **Glow by amount.** A part can glow more or less at each point (the lantern's flame glows fully, its glass a
  little), read from how green and bright the picture is there.

## Files

| File | What it does |
| --- | --- |
| `itemR1_highland_claymore.py` | The Highland Claymore: how its picture was read, its parts, its size. |
| `item02_peat_cutters_hook_knife.py` | The Peat-Cutter's Hook Knife, with its chain and glowing lantern. |
| `lib17.py` | Shared tools: part builders, painting, thinning, baking, GLB writing (`write_glb_nodes` for named parts). |
| `kit.py` | Shortcuts: turn a picture upright, read widths row by row, turned parts, shaped plates, `finish_nodes`. |
| `cutout.py` | Cuts a picture out of its black background (into `models/cutouts/`). |
| `render.py` | Draws a model from set views with headless Chrome and three.js. `--back=1` looks from behind. |
| `make_manifest.py` | Writes `manifest.json`: sizes, origins, triangles, parts, and the blade points for effects. |
| `make_sheet.py` | The proof sheet: his picture beside the model from the same angle, then five more views. |
| `phone_picture.py` | One phone-shaped picture per model from his picture's angle (into the scratch folder). |
| `check.py`, `montage.py` | Quick checks while working. |
| `run_all.sh` | Rebuilds both models, the manifest, the sheet and the phone pictures (about 45 seconds). |

## Run them

```
pip install --break-system-packages trimesh fast-simplification xatlas pygltflib manifold3d   # once
cd tools/fantasy_weapons_01
./run_all.sh
```

The item scripts save their numbers to `/home/claude/work/fw01/<id>.json`, which `make_manifest.py` reads. The
million-triangle sculpts are never saved in the repo; only their triangle counts are kept. three.js is read from his
Cast of Five repo (`lib/three`), read only. For a new batch, copy this folder and change the paths at the top of
`kit.py`, `cutout.py`, `make_manifest.py`, `make_sheet.py`, `phone_picture.py` and `check.py`.
