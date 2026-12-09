# Handoff: where things stand

Read this first, then `CLAUDE.md`. Update this page at the end of every session (keep it one page).

## Last updated: December 9, 2026

### New on December 9: the objects page (nothing built yet)
- He handed this session the weapons page work and asked for a **partner page for objects**: candles, charms, books,
  lanterns and the props (his words are in `docs/decisions.md`). A viewer file plus a live claude.ai page, like the
  weapons pair. Working name: "Fantasy 3D Resources: Ritual Items". Do not change `collections/ritual-items/` or its
  `items-viewer.html` (that set is already in his game).
- **Where the weapons pair is:** the 21.6 MB `collections/fantasy-weapons/models/effects-viewer.html` (21 weapons) is
  on branch `claude/dreamy-meitner-0cq7pr`, not merged to `main` (main has the old 2-weapon page). The live page is
  "Fantasy Weapons: 3D models", slug `d4617f15-9dfe-4317-ab11-fc6e205ba424`, same 21.
- **Pictures on hand for objects** (`collections/altar-pieces-and-places/`): 27 props, none modeled. U1 to U5 props
  (15) are on `main`; N1 to N4 tent props (12) are only on the buildings branch `claude/ecstatic-gauss-9phwpg`, which
  another conversation is still working on. Candles C1 to C6, charms H1 to H3 and books K1 to K5 have prompts but no
  pictures.
- **Waiting on him:** which of the 27 to model first.

### Done
- **Ritual Items** (`collections/ritual-items/`): 17 pictures, 17 models, phone viewer. Finished.
- **Fantasy Weapons** (`collections/fantasy-weapons/`): 60 designs in `catalog.csv` and `prompts.md`, 24 of them with
  his pictures, 2 modeled:
    - R1 The Highland Claymore and 02 Peat-Cutter's Hook Knife (`models/`, see `models/REPORT.md`).
    - `models/effects-viewer.html`: both, with Plain, Shadow and Fate effects.
- **Effects** (`effects/weapon-effects.js`): Shadow and Fate (purple-black energy charging up), live on any model.

### Note for whoever merges weapons batch 2 (Dec 8 morning)
- 13 more pictures were added on `main` while batch 2 (spear 18, glaive M7, axe P1, staff R19) was being built on its
  own branch: 19, 20, M1, M2, M3, B1, B4, B5, B6, a second picture of 18 (row `18b`), and three of his own designs
  (X1 The Wren's Nest Sword, X2 The Lantern Crook, X3 The Falcon Scimitar). Only `art/` and `catalog.csv` were
  changed, so the gallery, contact sheet, `index.json` and the root README counts were NOT rebuilt (to avoid clashing).
- Later the same morning, 10 more of his own designs, made with several different image generators: X4 to X13. Four
  of them (X7 Cosmic Voidhammer, X8 Jester's Eclipse Scythe, X9 Eldritch Witch Staff, X10 Voidreaver Greatsword) are
  turnaround sheets with front, side, back and three-quarter views, the best kind of picture for modeling; X11 to X13
  show two views on a grey background (the cutout step expects black, so check it).
- **Merging the batch-2 branch (`claude/dreamy-meitner-0cq7pr`) into `main`:** `catalog.csv` will stop with a clash
  (neighbouring rows were edited on both sides). Don't settle it by hand: run `python3 -I tools/merge_catalog.py
  fantasy-weapons`, which merges row by row and cell by cell. Tested Dec 8, 10:55: 76 rows, the branch's 4 new models
  and D1/D2 kept, all of main's pictures kept, nothing doubled. Then `git add` it, finish the merge, run
  `python3 tools/build_index.py` and update the root README counts (47 pictures and 8 models of 76 designs).
- The B1, B4, B5 and B6 pictures share one shape with each other (a curled guard and an eight-sided pommel), but not the
  Bog Oak Knife's shape. One modeling script could make all four.

### Waiting on Christopher
- **Which pictures to model next.** He names them; don't start one he hasn't named. Pictures without models so far:
  01, 04, 13, 14, 18, M7, P1 to P5, R2 to R10, R17, R19 (see the `picture` and `model` columns of `catalog.csv`).
- **More pictures.** He makes them in ChatGPT from `prompts.md` and sends them in batches.
- **The license.** Not chosen ("we will come back to that"). Suggested: CC BY 4.0 for art and models, MIT for code.
- **The Bog Oak Knife variants (B1 to B6):** his "make more of the first io knife" was read as same-shape colour
  variants; he hasn't confirmed that reading.

### Known weak spots to fix if he asks
- Hook knife: braided cords are flat relief, darker than his picture.
- Claymore: the wheel pommel faces straight out where his is turned; the steel looks tan under the viewer's warm light.

## How to resume

1. Setup (a fresh machine):
   ```
   pip install --break-system-packages trimesh fast-simplification xatlas pygltflib manifold3d
   GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/chriskizer91-ops/the-cast-of-five-on-thariea- \
       /home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-     # three.js only; read only
   ```
2. **New pictures arrive:** match each to its catalog row (or add a row: `P6`, `R20` ...), copy it to `art/` with the
   row's `art_file` name (keep his file format), set `picture` to `yes`, run `python3 tools/build_index.py`, update the
   counts in the root `README.md`, commit.
3. **He names pictures to model:** send a helper (Opus 5.5, high or extra-high effort) with the brief in
   `docs/modeling-brief.md`, filled in. When it hands back: look at its sheet yourself, save its `REPORT.md` (helpers
   can't write that file; it comes in their hand-back text), add your own check at the end, set `model` to `yes`,
   rebuild the index and the effects viewer, commit, and show him pictures.
4. **Effects viewer:** `python3 -I tools/effects/build_effects_viewer.py collections/fantasy-weapons/models/effects-viewer.html fantasy-weapons:<id> ...`
   (ids from `models/manifest.json`). Check it with `python3 -I tools/effects/shoot.py <viewer.html> <out_prefix> <index> <none|shadow|fate> <seconds>`.
5. **New prompts:** edit `prompts.md` and `catalog.csv` by hand. Painted items end with the painted style line, realistic
   ones with the realistic style line; copy them from an existing prompt. Also add them to his prompts doc if he uses it
   (a claude.ai doc titled "Fantasy Weapons — Picture Prompts"; the repo is the source).
