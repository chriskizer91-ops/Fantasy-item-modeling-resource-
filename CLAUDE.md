# Notes for Claude working in this repo

Christopher made this repo to keep the item-modeling method, every picture he brings, and every 3D model made from them.

## How to talk to him

- He doesn't code. Explain in plain words, and prove each step with pictures (sheets, screenshots) and simple numbers.
- He works mostly on a Pixel 7a. Anything he looks at should be uncluttered on a phone.
- A size, an origin or a reading of his picture is a proposal until he confirms it. Write down what he decides, in his
  words, in `docs/decisions.md` (make it when the first decision comes).

## How models are made here (his standing rules)

- The helper that models items is Opus 5.5 at high or extra-high effort.
- Every model starts as a highly detailed sculpt, a million triangles or more, baked onto a simpler game model.
- The model is painted from his picture, not from invented colours.
- Follow `docs/technique.md` and `tools/items_01_17/README.md`. Reuse `kit.py` and `lib17.py`; write one script per item
  that says in plain words how its picture was read.

## Where things go

- His pictures: `assets/2d/<batch>/<number>-<name>.png`. Never edit or overwrite them; work on copies.
- Models and proof sheets: `assets/3d/<batch>/`, with a `manifest.json` and a `REPORT.md` (what was made, the honest
  list of what doesn't match, his picture beside the model).
- Scripts: `tools/<batch>/`. The `items_01_17` scripts find the repo from their own folder and read
  `assets/2d/item-art-01-17/`, writing to `assets/3d/items-01-17/`. For a new batch, copy the folder and change those
  batch paths at the top of `kit.py`, `cutout.py`, `make_manifest.py`, `make_sheet.py` and `build_viewer.py`.
- Scratch work and the million-triangle sculpts stay out of the repo (they go in `/home/claude/work/`).
- Update the batch's list in `catalog/` when a picture arrives or a model is done.

## Things it needs

- `pip install --break-system-packages trimesh fast-simplification xatlas pygltflib manifold3d`
- three.js for the renders and the viewer: read from `chriskizer91-ops/The-cast-of-five-on-thariea-` (`lib/three`),
  cloned to `/home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-/`. His other repos are read only.
- Each viewer page must stay under 100 MB if it is to go into his Hyperdot Arcade.
