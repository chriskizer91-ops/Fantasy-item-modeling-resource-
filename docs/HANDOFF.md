# Handoff: where things stand

Read this first, then `CLAUDE.md`. Update this page at the end of every session (keep it one page).

## Last updated: December 8, 2026 (after the words-only experiment, batch 3)

### Done
- **Ritual Items** (`collections/ritual-items/`): 17 pictures, 17 models, phone viewer. Finished.
- **Fantasy Weapons** (`collections/fantasy-weapons/`): 62 rows in `catalog.csv`, 24 of them with his pictures, 8
  modeled (see `models/REPORT.md`, batches 1, 2 and 3):
    - Batch 1: R1 The Highland Claymore, 02 Peat-Cutter's Hook Knife (`tools/fantasy_weapons_01/`).
    - Batch 2, one of each type that had no model: 18 The Heron Queen's Spear, M7 The Witching Hour (glaive),
      P1 Plain Bearded Axe, R19 The Gnarled Oak Staff (`tools/fantasy_weapons_02/`, `models/models-sheet-2.jpg`).
    - Batch 3, the experiment he asked for, two weapons built from words with no picture: D1 The Comet-Tail Falchion,
      D2 The Bell-Ringer's War Hammer. The designs are the coordinator's (`descriptions.md`, version 2 of each); scripts
      in `tools/fantasy_weapons_03/`, `models/models-sheet-3.jpg`. What it showed is at the top of the batch 3 report
      and in `docs/technique.md`.
    - `models/effects-viewer.html`: all eight, each in Plain, Shadow and Fate, fitted to a phone screen.
- **Effects** (`effects/weapon-effects.js`): Shadow and Fate (purple-black energy charging up), live on any model.

### Waiting on Christopher
- **His word on the experiment.** Both described weapons have been shown to him. He hasn't said what he thinks, whether
  to keep them, or whether he wants more made this way. They are the coordinator's designs, all proposals.
- **His hand-drawn blades.** He said he is "hand drawing a few blades to have those 3D modeled". Not sent yet. They
  are pictures like any other: add catalog rows, then model the ones he names.
- **His "continue".** He asked for one of each new type, "Show them to me and then I'll say continue". The four have
  been shown. Don't start more until he says so. Pictures without models: 01, 04, 13, 14, P2 to P5, R2 to R10, R17.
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
- Hook knife: braided cords are flat relief, darker than his picture (likely the bake problem below).
- Claymore: the wheel pommel faces straight out where his is turned.
- Spear: feathers are one thin skirt, cage-like from the side. Glaive: the ribbon's curl twists rather than folds; the
  clock's back copies its face. Axe: rope darker and thinner than his. Staff: bark softer than his; wire approximate.
- **Shared tools, found by the batch 2 helpers and not yet fixed in `lib17.py`** (each item script works round it):
  raised detail loses its colour in the bake; thinning can swallow a thin blade. See the end of `models/REPORT.md`.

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
   `docs/modeling-brief.md`, filled in. One helper per weapon, working at the same time, went well for batch 2: copy
   `tools/fantasy_weapons_02/` to a new batch folder first (its manifest step adds to the manifest, so helpers don't
   collide). When each hands back: look at its sheet and close-ups yourself beside his picture and send it back if it
   doesn't read as his picture (the staff needed that). Then run the batch's `run_all.sh`, save the `REPORT.md` text
   (helpers can't write that file) with your own check at the end, set `model` to `yes`, rebuild the index and the
   effects viewer, commit, and show him pictures.
4. **Effects viewer:** `python3 -I tools/effects/build_effects_viewer.py collections/fantasy-weapons/models/effects-viewer.html fantasy-weapons:<id> ...`
   (ids from `models/manifest.json`, all of them, in the order to show). Then the preview strips, which also check for
   page errors: `python3 -I tools/effects/preview_strip.py <viewer.html> collections/fantasy-weapons/models <id> ...`
   (same ids, same order). One shot: `python3 -I tools/effects/shoot.py <viewer.html> <out_prefix> <index> <none|shadow|fate> <seconds>`.
5. **A weapon from words (no picture):** write it in `collections/fantasy-weapons/descriptions.md` (next ids `D3`,
   `D4`), check it like a drawing (`docs/technique.md`, last section), send a helper with the usual brief changed as
   `docs/modeling-brief.md` says at its end, add the script to `tools/fantasy_weapons_03/` and its `run_all.sh`, and add
   a catalog row with `picture` set to `described` and an empty `art_file`. Only when he asks for one.
6. **New prompts:** edit `prompts.md` and `catalog.csv` by hand. Painted items end with the painted style line, realistic
   ones with the realistic style line; copy them from an existing prompt. Also add them to his prompts doc if he uses it
   (a claude.ai doc titled "Fantasy Weapons — Picture Prompts"; the repo is the source).
