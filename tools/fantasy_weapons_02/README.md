# Fantasy weapons, batch 2: the scripts

One of each weapon type that had no model yet: a spear, a glaive, an axe and a staff. These scripts turn four of
Christopher's pictures in `collections/fantasy-weapons/art/` into 3D game models in `collections/fantasy-weapons/models/`.
The folder is a copy of `tools/fantasy_weapons_01/` (same five steps, same named parts for live effects), with four
changes so that several helpers can build at the same time:

- **The manifest is added to, not rewritten.** `make_manifest.py` keeps the entries of earlier batches and adds this
  batch's. Each item script passes its own notes (catalog id, kind, origin, size note) with its numbers.
- **Glow is noted per item.** An item that glows saves `glow_note` (what glows).
- **Checks don't collide.** `check.py` names its scratch pictures after the item.
- **His picture keeps its shape on the sheet.** `make_sheet.py` pads it to a square with black instead of squashing it.

## Files

| File | What it does |
| --- | --- |
| `item18_heron_queens_spear.py` | 18 The Heron Queen's Spear: pearly head, pearl collar, heron feathers that hang. |
| `itemM7_witching_hour.py` | M7 The Witching Hour: curved glaive blade, clock with glowing hands, ribbon and key. |
| `itemP1_plain_bearded_axe.py` | P1 Plain Bearded Axe: iron head with beard and poll, oak haft, rope wrap. |
| `itemR19_gnarled_oak_staff.py` | R19 The Gnarled Oak Staff: woven root crown with an open ring, twisted shaft, iron shoe. |
| `kit.py`, `lib17.py`, `cutout.py`, `render.py`, `montage.py` | Shared tools, as in batch 1. |
| `make_manifest.py` | Adds this batch to `manifest.json`. |
| `make_sheet.py` | The proof sheet: his picture beside the model from the same angle, then five more views. |
| `check.py`, `phone_picture.py` | Quick checks and one phone-shaped picture per model (into the scratch folder). |
| `run_all.sh` | Rebuilds the four models, the manifest, the sheet and the phone pictures. |

## Run them

```
pip install --break-system-packages numpy scipy scikit-image pillow trimesh fast-simplification xatlas pygltflib manifold3d playwright
cd tools/fantasy_weapons_02
./run_all.sh
```

Numbers are saved to `/home/claude/work/fw02/<id>.json`. The million-triangle sculpts are never saved in the repo.
three.js is read from his Cast of Five repo (`lib/three`), read only.
