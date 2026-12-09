# Notes for Claude working in this repo

Christopher made this repo to keep the item-modeling method, every picture he brings, and every 3D model made from them.

**Start every session by reading `docs/HANDOFF.md`** (where things stand, what's waiting on him, how to resume), and
update it before you finish.

## How to talk to him

- He doesn't code. Explain in plain words, and prove each step with pictures (sheets, screenshots) and simple numbers.
- He works mostly on a Pixel 7a. Anything he looks at should be uncluttered on a phone.
- A size, an origin or a reading of his picture is a proposal until he confirms it. Write down what he decides, in his
  words, in `docs/decisions.md`, newest first.

## How models are made here (his standing rules)

- The helper that models items is Opus 5.5 at high or extra-high effort.
- Every model starts as a highly detailed sculpt, a million triangles or more (he said "1 to 3 million ish"), baked onto a
  much lighter game model.
- The model is painted from his picture, not from invented colours.
- Follow `docs/technique.md`. For weapons, start from `tools/fantasy_weapons_05/` (the faceted ones: the same tools,
  and it also takes a picture with several views of the weapon) or `tools/fantasy_weapons_04/` (the knives: named
  `blade`/`hilt`/`charm` parts for effects; finds `.png` or `.jpg` pictures; several helpers can build at once, through
  a build lock); `tools/fantasy_weapons_02/` is the spear, glaive, axe and staff, `tools/fantasy_weapons_01/` the first
  weapons batch and `tools/items_01_17/` the ritual items. Reuse `kit.py` and `lib17.py`; write one script per item that says in plain
  words how its picture was read.
- A weapon can also be built from words with no picture (an experiment he asked for): the description goes in the
  collection's `descriptions.md`, the scripts are in `tools/fantasy_weapons_03/`, and the catalog row has `picture` set
  to `described` with an empty `art_file`. Check a description like a drawing before sending it (`docs/technique.md`).
- Send the modeling to a helper with the brief in `docs/modeling-brief.md`. Helpers can't write `REPORT.md`: they put its
  text in their hand-back; check their sheet yourself, save the report with your own check at the end.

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
- Several sessions often work at once on their own branches. If a merge stops on `catalog.csv`, run
  `python3 -I tools/merge_catalog.py <collection>` (row-by-row merge) instead of settling it by hand.
- `catalog.csv` and `prompts.md` are edited by hand (the script that first wrote them was scratch work and is not
  kept). Copy the painted or realistic style line from an existing prompt.
- Effects: `effects/weapon-effects.js` (see its README). After a new weapon model, rebuild the collection's
  `models/effects-viewer.html` with `tools/effects/build_effects_viewer.py` (every weapon, all three looks), then
  make and look at the preview strips with `tools/effects/preview_strip.py` (one shot: `tools/effects/shoot.py`).
- What hangs from a weapon (the `charm` part: feathers, ribbons, cords, chains, bells) moves on its own under gravity
  and the weapon's movement: `effects/dangle.js`. In writing to him, name the things ("the feathers", "the ribbons").
  After a model with hanging parts, shoot and look at `tools/effects/dangle_strip.py` and `tools/effects/dangle_frames.py`.
  A model's hanging things should be separate pieces (each feather, each bead) so each can move.
- Objects that are not weapons (lanterns, candles, books, charms, other props): scripts start from `tools/props_01/`,
  models go in the collection's `models/props/`, and the brief gets the "not flat" rules in `docs/modeling-brief.md`.
  Their page is built by `tools/effects/build_objects_viewer.py` and checked with `tools/effects/objects_strip.py`.
  Don't change `collections/ritual-items/`: that set is already in his game.
- He likes a live page he can open without downloading: `tools/effects/build_live_page.py` writes the effects viewer as
  a folder to publish privately on claude.ai and update as each model passes its check (`docs/HANDOFF.md` says how).
  Still send him the HTML file at the end of a round.

## Things it needs

- `pip install --break-system-packages numpy scipy scikit-image pillow trimesh fast-simplification xatlas pygltflib manifold3d playwright`
- three.js for the renders and the viewers: read from `chriskizer91-ops/The-cast-of-five-on-thariea-` (`lib/three`),
  cloned to `/home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-/` (the clone command is in `docs/HANDOFF.md`).
  His other repos are read only.
- Headless Chrome at `/usr/bin/google-chrome` with Python Playwright, for renders and screenshots.
- Each viewer page must stay under 100 MB if it is to go into his Hyperdot Arcade.
