# Notes for Claude working in this repo

Christopher made this repo to keep the item-modeling method, every picture he brings, and every 3D model made from them.

## How to talk to him

- He doesn't code. Explain in plain words, and prove each step with pictures (sheets, screenshots) and simple numbers.
- He works mostly on a Pixel 7a. Anything he looks at should be uncluttered on a phone.
- A size, an origin or a reading of his picture is a proposal until he confirms it. Write down what he decides, in his
  words, in `docs/decisions.md` (make it when the first decision comes).

## How models are made here (his standing rules)

- The helper that models items is Opus 5.5 at high or extra-high effort.
- Every model starts as a highly detailed sculpt, a million triangles or more (he said "1 to 3 million ish"), baked onto a
  much lighter game model.
- The model is painted from his picture, not from invented colours.
- Follow `docs/technique.md` and `tools/items_01_17/README.md`. Reuse `kit.py` and `lib17.py`; write one script per item
  that says in plain words how its picture was read.

## Where things go

The repo is meant to be open source and easy for people and agents to search. Names are neutral: nothing here is
branded with one of his games. See `README.md` and `AGENTS.md`.

- Everything lives in `collections/<collection>/`: `art/` (his pictures), `models/` (GLB, sheets, viewer,
  `manifest.json`, `REPORT.md`), `catalog.csv` (one row per item), `prompts.md` where there are prompts.
- His pictures go in `art/` with the file name in the catalog's `art_file` column. Never edit or overwrite them; work on
  copies. A picture that isn't in the catalog gets a new row (plain realistic ones are `P1`, `P2`, ...).
- Models go in `models/`. Every model batch gets a `REPORT.md`: what was made, the honest list of what doesn't match,
  his picture beside the model.
- Scripts: `tools/<batch>/`. The `items_01_17` scripts find the repo from their own folder and read
  `collections/ritual-items/art/`, writing to `collections/ritual-items/models/`. For a new batch, copy the folder and
  change those paths at the top of `kit.py`, `cutout.py`, `make_manifest.py`, `make_sheet.py` and `build_viewer.py`.
- Scratch work and the million-triangle sculpts stay out of the repo (they go in `/home/claude/work/`).
- After any new picture or model: update `catalog.csv`, then run `python3 tools/build_index.py` (rebuilds `index.json`,
  each gallery `README.md` and each `contact-sheet.jpg`). Update the counts in the root `README.md` table.
- He picks which pictures get modeled. Don't model one he hasn't named.

## Things it needs

- `pip install --break-system-packages trimesh fast-simplification xatlas pygltflib manifold3d`
- three.js for the renders and the viewer: read from `chriskizer91-ops/The-cast-of-five-on-thariea-` (`lib/three`),
  cloned to `/home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-/`. His other repos are read only.
- Each viewer page must stay under 100 MB if it is to go into his Hyperdot Arcade.
