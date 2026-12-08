# Handoff: where things stand

Read this first, then `CLAUDE.md`. Update this page at the end of every session (keep it one page).

## Last updated: December 8, 2026 (after the knives round, batch 4)

### Done
- **Ritual Items** (`collections/ritual-items/`): 17 pictures, 17 models, phone viewer. Finished.
- **Fantasy Weapons** (`collections/fantasy-weapons/`): 62 rows in `catalog.csv`, 24 of them with his pictures, 14
  modeled (see `models/REPORT.md`, batches 1 to 4):
    - Batch 1: R1 The Highland Claymore, 02 Peat-Cutter's Hook Knife (`tools/fantasy_weapons_01/`).
    - Batch 2, one of each type that had no model: 18 The Heron Queen's Spear, M7 The Witching Hour (glaive),
      P1 Plain Bearded Axe, R19 The Gnarled Oak Staff (`tools/fantasy_weapons_02/`, `models/models-sheet-2.jpg`).
    - Batch 3, the experiment he asked for, two weapons built from words with no picture: D1 The Comet-Tail Falchion,
      D2 The Bell-Ringer's War Hammer. The designs are the coordinator's (`descriptions.md`, version 2 of each); scripts
      in `tools/fantasy_weapons_03/`, `models/models-sheet-3.jpg`. What it showed is at the top of the batch 3 report
      and in `docs/technique.md`.
    - Batch 4, "the rest of the knives": 01 Faire Cutler's Knife, 04 Owl-Hush Knife, P4 Plain Lantern Hanger,
      R4 The Broken-Back Seax, R5 The Ironwood Camp Knife, R6 The Mountain Kukri (`tools/fantasy_weapons_04/`,
      `models/models-sheet-4.jpg`). Six helpers at once; all accepted at the first hand-back.
    - `models/effects-viewer.html`: all fourteen, each in Plain, Shadow and Fate, fitted to a phone screen.
- **A live page for him** (he asked for one he can look at "without downloading anything"): a private page on
  claude.ai, "Fantasy Weapons: 3D models", https://claude.ai/artifact/TE6EG6Ew1HQwuDXPRZn5PH (slug
  `d4617f15-9dfe-4317-ab11-fc6e205ba424`). It is the effects viewer with a button listing the round's models. Only he
  can see it. The 3D view could not be checked from here (the checker has no 3D drawing), so ask him if it shows.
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
- **His word on the experiment.** Both described weapons have been shown to him. He hasn't said what he thinks, whether
  to keep them, or whether he wants more made this way. They are the coordinator's designs, all proposals.
- **His hand-drawn blades.** He said he is "hand drawing a few blades to have those 3D modeled". Not sent yet. They
  are pictures like any other: add catalog rows, then model the ones he names.
- **What comes after the knives.** He said "Let's continue starting with The rest of the knives first". The six knives
  are done. Next, on his word: do the two daggers (P5, R10) and the messer (R3) count as knives? Pictures without
  models: 13, 14, P2, P3, P5, R2, R3, R7, R8, R9, R10, R17.
- **Sizes from the knives.** Grips are as thick as painted, and four are thick at the proposed lengths: Lantern Hanger
  3.9 cm at 45 cm, seax 4.6 to 5.6 cm at 45 cm, kukri 4.9 to 5.6 cm at 45 cm, camp knife 4.4 cm at 38 cm. The Owl-Hush
  grip is thin (1.8 to 2.1 cm at 27 cm). Bigger or smaller knives, or change the grips? Also: the Faire Cutler's blade
  is 12.1 cm (his prompt says 13); the Lantern Hanger's mark is on one side only.
- **"Three different levels of power".** Read as the three looks (Plain, Shadow, Fate). If he meant three strengths of
  each effect, that is new effect code. Not confirmed.
- **Sizes from batch 2:** the axe's haft is 4.6 to 5.6 cm thick at 80 cm (bigger axe, or painted chunky?); the spear's
  shaft is 4.2 cm and the staff's 6 to 8 cm, as painted. All sizes and grip points are proposals.
- **The spear and the staff were the coordinator's pick** (18 over P2, R19 over R17). He hasn't said they were his.
- **More pictures.** He makes them in ChatGPT from `prompts.md` and sends them in batches.
- **The license.** Not chosen ("we will come back to that"). Suggested: CC BY 4.0 for art and models, MIT for code.
- **The Bog Oak Knife variants (B1 to B6):** his "make more of the first io knife" was read as same-shape colour
  variants; he hasn't confirmed that reading.

### Known weak spots to fix if he asks
- **Every weapon:** the viewer's warm light makes steel, iron, bronze, pearl and pale wood look tan or orange.
- **Every weapon:** metal is matte. The models are saved with one material, so nothing shines more than anything else.
  A real fix is a roughness and metal map in `lib17.write_glb_nodes` plus a sky reflection in the viewers. Offered to
  him, not done.
- Falchion (D1): brass fairly even; fine engraving about two texture dots wide. Hammer (D2): thong reads as twisted
  cord; Shadow's smoke drifts along the head, not up.
- Knives (batch 4): the Owl-Hush Knife's owl head has a made-up back and its feathers hang a little behind the knife;
  the kukri's horn reads olive and its bolster lip has a seam from behind; the camp knife's guard is a thin plate where
  his tilted picture shows a chunky band; rims and rings run straight where his tilted camera curves them.
- Hook knife: braided cords are flat relief, darker than his picture (likely the bake problem below).
- Claymore: the wheel pommel faces straight out where his is turned.
- Spear: feathers are one thin skirt, cage-like from the side. Glaive: the ribbon's curl twists rather than folds; the
  clock's back copies its face. Axe: rope darker and thinner than his. Staff: bark softer than his; wire approximate.
- **Shared tools, found by the helpers and not yet fixed** (each item script works round it): raised detail loses its
  colour in the bake; thinning can swallow a thin blade or leave slivers; the cutout drops very dark parts of a `.jpg`
  and cuts small dark marks out as holes; flat ends and edge walls are long triangles that paint as streaks. The lists
  are in `models/REPORT.md` (batches 2 and 4) and `docs/technique.md`.

## How to resume

1. Setup (a fresh machine):
   ```
   pip install --break-system-packages numpy scipy scikit-image pillow trimesh fast-simplification xatlas pygltflib manifold3d playwright
   GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/chriskizer91-ops/the-cast-of-five-on-thariea- \
       /home/claude/chriskizer91-ops/the-cast-of-five-on-thariea-     # three.js only; read only
   mkdir -p /home/claude/work
   ```
   (If the clone lands somewhere else, link it: `ln -s <where it is>/chriskizer91-ops /home/claude/chriskizer91-ops`.)
2. **New pictures arrive:** match each to its catalog row (or add a row: `P6`, `R20` ...), copy it to `art/` with the
   row's `art_file` name (keep his file format), set `picture` to `yes`, run `python3 tools/build_index.py`, update the
   counts in the root `README.md`, commit.
3. **He names pictures to model:** send helpers (Opus 5.5, high or extra-high effort) with the brief in
   `docs/modeling-brief.md`, filled in. One helper per weapon, working at the same time, went well (four in batch 2,
   six in batch 4 through a build lock): copy `tools/fantasy_weapons_04/` to a new batch folder first (its manifest
   step adds to the manifest, so helpers don't collide). When each hands back: look at its sheet and close-ups yourself beside his picture and send it back if it
   doesn't read as his picture (the staff needed that). Then run the batch's `run_all.sh`, save the `REPORT.md` text
   (helpers can't write that file) with your own check at the end, set `model` to `yes`, rebuild the index and the
   effects viewer, commit, and show him pictures.
4. **Effects viewer:** `python3 -I tools/effects/build_effects_viewer.py collections/fantasy-weapons/models/effects-viewer.html fantasy-weapons:<id> ...`
   (ids from `models/manifest.json`, all of them, in the order to show). Then the preview strips, which also check for
   page errors: `python3 -I tools/effects/preview_strip.py <viewer.html> collections/fantasy-weapons/models <id> ...`
   (same ids, same order). One shot: `python3 -I tools/effects/shoot.py <viewer.html> <out_prefix> <index> <none|shadow|fate> <seconds>`.
5. **The live page:** build the folder with
   `python3 -I tools/effects/build_live_page.py <folder> <status.json> fantasy-weapons:<id> ...` (the status file is
   described at the top of that script; newest models first), then publish the folder's files to the page above with
   the artifact tools (`publish_files` with the slug and the page's current version; only `index.html` and the new
   `models/<id>.json` need sending). Update it each time a model passes your check, and still send him the HTML file
   (`models/effects-viewer.html`) at the end of a round.
6. **A weapon from words (no picture):** write it in `collections/fantasy-weapons/descriptions.md` (next ids `D3`,
   `D4`), check it like a drawing (`docs/technique.md`, last section), send a helper with the usual brief changed as
   `docs/modeling-brief.md` says at its end, add the script to `tools/fantasy_weapons_03/` and its `run_all.sh`, and add
   a catalog row with `picture` set to `described` and an empty `art_file`. Only when he asks for one.
7. **New prompts:** edit `prompts.md` and `catalog.csv` by hand. Painted items end with the painted style line, realistic
   ones with the realistic style line; copy them from an existing prompt. Also add them to his prompts doc if he uses it
   (a claude.ai doc titled "Fantasy Weapons — Picture Prompts"; the repo is the source).
