# Fantasy weapons, batch 5: the faceted ones

Christopher said: "I want to do some of the faceted ones. I want to see what those look like". These are his own
designs in a faceted, low-poly style (catalog ids X4 to X13): crystal and metal cut into flat planes that meet at crisp
edges. Four were built first, by four helpers at the same time. The models go to `collections/fantasy-weapons/models/`
and the honest report is in that folder's `REPORT.md` (batch 5).

The folder is a copy of `tools/fantasy_weapons_04/`. What is different:

- **A picture can have several views of the weapon** (two views side by side, or a turnaround sheet). The item
  script cuts the views out of a copy of his picture, and saves the one view the model is matched to, with its
  background painted black, as `/home/claude/work/fw05/<id>/sheet-picture.png`. `make_sheet.py` and `check.py` put
  that beside the model.
- **The facets are real flat faces.** Each script decides its faces first, builds the game model from them with the
  corners split along the facet edges, and makes the million-triangle sculpt by finely dividing the same faces. How
  each one got its faces is in `docs/technique.md` ("What the faceted weapons taught").
- **Each script makes its own cut-out,** because these backgrounds are grey, dark blue with a grid, or not quite black.

## Files

| File | What it does |
| --- | --- |
| `itemX4_starfold_greatsword.py` | X4 The Starfold Greatsword (one view): folded crimson border, galaxy panel, spiked guard and gold raised from their outlines. |
| `itemX7_cosmic_voidhammer.py` | X7 The Cosmic Voidhammer (turnaround sheet): blocks, cut crystals and spikes measured off the front, side and back views. |
| `itemX11_crimson_cleaver.py` | X11 The Crimson Cleaver (two views): sixteen straight-edged blade faces tilted by their painted tone. |
| `itemX13_crescent_moon_sickle.py` | X13 The Crescent Moon Sickle (two views): 79 crystal facets traced from his lines and solved flat; an open bronze hoop. |
| `kit.py`, `lib17.py`, `cutout.py`, `render.py`, `montage.py` | Shared tools, as in batch 4. |
| `make_manifest.py` | Adds this batch to `manifest.json` (keeps the other weapons). |
| `make_sheet.py` | The proof sheet: his picture (or the one matched view) beside the model from the same angle, then five more views. |
| `check.py`, `phone_picture.py` | Quick checks and one phone-shaped picture per model (into the scratch folder). |
| `run_all.sh` | Rebuilds all four models, the manifest, the sheet (`models-sheet-5.jpg`) and the phone pictures. |

Each item script says at the top, in plain words, how its picture was read.

## Run them

```
pip install --break-system-packages numpy scipy scikit-image pillow trimesh fast-simplification xatlas pygltflib manifold3d playwright
cd tools/fantasy_weapons_05
./run_all.sh
```

Several helpers at once: run every item script through the lock,
`flock /home/claude/work/fw05/build.lock python3 item<...>.py`. Numbers are saved to `/home/claude/work/fw05/<id>.json`.
The million-triangle sculpts are never saved in the repo. three.js is read from his Cast of Five repo (`lib/three`),
read only.
