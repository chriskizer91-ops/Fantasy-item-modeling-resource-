# Fantasy weapons, batch 3: models built from words

An experiment Christopher asked for: two weapons designed in words only, with no picture, and built by helpers from
the description alone. The descriptions are in `collections/fantasy-weapons/descriptions.md` (catalog rows `D1` and
`D2`); the models go to `collections/fantasy-weapons/models/` like every other weapon.

The folder is a copy of `tools/fantasy_weapons_02/` (same sculpt, thin, bake and save steps, same named parts for
live effects). What is different when there is no picture:

- **Shapes come from numbers.** Each item script lists the description's sizes at the top and builds every part from
  them. Nothing is traced.
- **Colours come from rules.** Each point of the sculpt gets its colour from the description's colour codes (base
  colour, wear on edges, dark in hollows, grain), the same on every side. Nothing is painted from a picture.
- **The proof sheet shows two sides.** With no picture to put beside the model, `make_sheet.py` shows the model from
  one side and from the other, then the usual five views.
- **The check is against the numbers.** Each helper measured its finished model against the description's sizes; the
  lists are in `collections/fantasy-weapons/models/REPORT.md`.

## Files

| File | What it does |
| --- | --- |
| `itemD1_comet_tail_falchion.py` | D1 The Comet-Tail Falchion: pierced curved blade, brass S-guard, glowing crystal pommel. |
| `itemD2_bell_ringers_war_hammer.py` | D2 The Bell-Ringer's War Hammer: bronze bell head, iron beak and spike, hanging bell. |
| `kit.py`, `lib17.py`, `cutout.py`, `render.py`, `montage.py` | Shared tools, as in batch 2. |
| `make_manifest.py` | Adds this batch to `manifest.json`. |
| `make_sheet.py` | The proof sheet; works with or without a picture. |
| `check.py`, `phone_picture.py` | Quick checks and one phone-shaped picture per model (into the scratch folder). |
| `run_all.sh` | Rebuilds both models, the manifest, the sheet and the phone pictures. |

## Run them

```
pip install --break-system-packages numpy scipy scikit-image pillow trimesh fast-simplification xatlas pygltflib manifold3d playwright
cd tools/fantasy_weapons_03
./run_all.sh
```

Numbers are saved to `/home/claude/work/fw03/<id>.json`. The million-triangle sculpts are never saved in the repo.
three.js is read from his Cast of Five repo (`lib/three`), read only.
