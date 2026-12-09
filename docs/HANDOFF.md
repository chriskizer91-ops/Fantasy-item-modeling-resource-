# Handoff: where things stand

Read this first, then `CLAUDE.md`. Update this page at the end of every session (keep it one page).

## Last updated: December 9, 2026 (the objects page started: three lanterns modeled)

### New on December 9: the objects page, and three lanterns
- He handed this session the weapons page work and asked for a **partner page for objects**: candles, charms, books,
  lanterns and the props (his words are in `docs/decisions.md`). Do not change `collections/ritual-items/` or its
  `items-viewer.html`: that set is already in his game. Buildings (tents, ruins) are another conversation's work, on
  branch `claude/ecstatic-gauss-9phwpg`; its models sit in `collections/altar-pieces-and-places/models/`, so prop
  models go in the sub-folder `models/props/`.
- **Modeled, on his word "model the three lanterns first":** U1-p3 Signal Lantern, U5-p3 Foxfire Lantern, N1-p3 Faire
  Lantern (`tools/props_01/`, `models/props/REPORT.md`, `models-sheet.jpg`). The method changes for things that are
  not flat are in `docs/technique.md` ("What the lanterns taught") and `docs/modeling-brief.md`.
- **The objects page:** `collections/altar-pieces-and-places/models/props/objects-viewer.html` (6.1 MB): Plain, Shadow,
  Fate, a Light button, and a Sway button for the two lanterns that hang. Built by
  `tools/effects/build_objects_viewer.py`; proof strips `objects-preview-<id>.jpg` by `tools/effects/objects_strip.py`.
- **Its live page:** private on claude.ai, "Fantasy 3D Resources: Ritual Items",
  https://claude.ai/artifact/KvzBoi9xLn1HXCSrzLjkyT (slug `994e2872-9a17-4d6e-875b-2add1aaff4f6`). The name is a
  working one: the old collection in his game is also called Ritual Items. Its 3D view was checked in a headless
  browser here, not inside the Claude app.
- **The weapons pair** is merged into this branch: the 21.6 MB `collections/fantasy-weapons/models/effects-viewer.html`
  and the live page "Fantasy Weapons: 3D models" (below), both with the same 21 weapons.
- **Pictures on hand for objects:** 27 props, 3 now modeled. The 12 tent props' pictures (N1 to N4) are only on the
  buildings branch; only the Faire Lantern's picture and catalog row were copied here. Candles C1 to C6, charms H1 to
  H3 and books K1 to K5 have prompts but no pictures.
- **PAUSED on his word (Dec 9, evening): "Actually, can you just pause".** All four helpers below had also stopped on
  the 5-hour usage limit. Do not resume them until he says to go on. What is on disk is unfinished and unchecked: the
  first parts of three item scripts in `tools/props_01/` (candlestick, ward, ledger; no models yet) and the start of
  `tools/lod/`. No distance versions exist yet.
- **What was in progress (Dec 9, evening), on his word** "we probably should have a distance version of each of these ...
  significantly smaller and attached like already made" and "continue building the rest of the models. Just slowly
  working through them": (1) a tool for distance versions, `tools/lod/make_far.py`, writing `models/props/far/<id>.glb`
  and a Near/Far button on the objects page; (2) the next props, three helpers at a time with the brief in
  `/home/claude/work/props01/BRIEF2.md` (scratch; its rules are also in `docs/modeling-brief.md`): first the Altar
  Candlestick, the Fen Witch Ward and the Observation Ledger. The order for the other 21 and the helpers' ids are in
  `/home/claude/work/props01/agents.md` (scratch). All 27 prop pictures are now on this branch (the 11 tent ones copied
  unchanged from the buildings branch). A model is marked `yes` in the catalog only after the coordinator's check.
- **When the buildings branch and this one meet,** `catalog.csv` merges with `python3 -I tools/merge_catalog.py
  altar-pieces-and-places`; `tools/build_index.py` and the root `README.md` table differ on both and need joining by
  hand (this branch already counts a shared model once and links `ruins-viewer.html`, as that branch does).

### Done
- **Ritual Items** (`collections/ritual-items/`): 17 pictures, 17 models, phone viewer. Finished.
- **Fantasy Weapons** (`collections/fantasy-weapons/`): 76 rows in `catalog.csv`, 47 with his pictures, 21 modeled
  (see `models/REPORT.md`, batches 1 to 5):
    - Batch 1: R1 The Highland Claymore, 02 Peat-Cutter's Hook Knife (`tools/fantasy_weapons_01/`).
    - Batch 2: 18 The Heron Queen's Spear, M7 The Witching Hour, P1 Plain Bearded Axe, R19 The Gnarled Oak Staff
      (`tools/fantasy_weapons_02/`).
    - Batch 3, built from words with no picture: D1 The Comet-Tail Falchion, D2 The Bell-Ringer's War Hammer
      (`tools/fantasy_weapons_03/`, `descriptions.md`).
    - Batch 4, the nine knives (`tools/fantasy_weapons_04/`, `models-sheet-4.jpg` and `models-sheet-4b.jpg`): 01, 04,
      P4, R4, R5, R6, then P5 Plain Jester Rondel, R3 The Bladesmith's Messer, R10 The Shell-Guard Main-Gauche. After
      he saw the first six, five were changed on his word (`docs/decisions.md`): oval grips, seax 36 cm, kukri 40 cm,
      Owl-Hush Knife 32 cm, the Lantern Hanger's mark on both sides.
    - Batch 5, the faceted ones (`tools/fantasy_weapons_05/`, `models-sheet-5.jpg`): X4 The Starfold Greatsword,
      X7 The Cosmic Voidhammer, X11 The Crimson Cleaver, X13 The Crescent Moon Sickle. He said "some of the faceted
      ones" and named none; these four were the coordinator's pick. Facets are built as real flat planes with crisp
      edges, and every view on a two-view picture or a turnaround sheet is used (`docs/technique.md`, last section).
    - `models/effects-viewer.html`: all twenty-one, each in Plain, Shadow and Fate, with Turn and Swing buttons.
- **Hanging parts move** (`effects/dangle.js`, see `effects/README.md`): every feather, ribbon, cord, chain and bell
  swings under gravity and the weapon's movement, on the seven weapons that have a `charm` part. Proof pictures:
  `models/dangle-<id>.jpg` and `models/swing-<id>.gif`. What is still wrong is in the report ("Hanging parts that move").
- **The pictures added on `main` are merged into this branch** (X1 to X13, 19, 20, M1 to M3, B1, B4, B5, B6, 18b), with
  `tools/merge_catalog.py`; the index, gallery and counts are rebuilt.
- **A live page for him:** a private page on claude.ai, "Fantasy Weapons: 3D models",
  https://claude.ai/artifact/TE6EG6Ew1HQwuDXPRZn5PH (slug `d4617f15-9dfe-4317-ab11-fc6e205ba424`). It is the effects
  viewer with a button listing the round's models. Only he can see it. Its 3D view could not be checked from here.
- **Effects** (`effects/weapon-effects.js`): Shadow and Fate, live on any model.

### Waiting on Christopher
- **His word on the three lanterns.** The main choice: every lit pane carries his front pane's fire, so each lantern is
  bright from all sides, but from his own angle the side panes of the Signal and Foxfire lanterns are brighter and
  sharper than he painted them. Sizes are proposals: Signal 36 cm tall, Foxfire 34 cm (38 with its bracket), Faire
  globe 30 cm across (55.5 cm ring to tassel). Origins: base centre for the Signal Lantern, the hang point for the
  other two.
- **The page's name** ("Fantasy 3D Resources: Ritual Items" is a working name), and **which objects next** (24 props
  with pictures are left; the candlestick, two ledgers and the ward are the nearest to "candles, charms, books").
- **His word on the four faceted weapons,** and which faceted ones next (left: X5, X6, X8, X9, X10, X12; X6, X8 and
  X12 have bells that hang). Their sizes: at 110 cm the hammer's grip is 5.9 cm across, and at 150 cm the greatsword's
  is 6.6 to 6.8 cm. Giant weapons, or smaller? The backs of the greatsword, cleaver and sickle are the front mirrored.
- **From the knives' second round:** the messer's nail (as painted, lying along the guard, or standing out from the
  flat as on a real messer?); whether the oval grips and new lengths are right.
- **From the hanging parts:** rebuild the spear's feathers and the owl knife's beads as separate pieces so each moves
  on its own? A light breeze when the weapon is still?
- **His word on the two weapons built from words** (D1, D2): keep them? more made that way?
- **His hand-drawn blades.** He said he is "hand drawing a few blades to have those 3D modeled". Not sent yet.
- **Pictures with no model** (he picks): 13, 14, 19, 20, M1, M2, M3, P2, P3, R2, R7, R8, R9, R17, B1, B4, B5, B6, X1,
  X2, X3, X5, X6, X8, X9, X10, X12. `18b` is a second picture of the spear that is already modeled. The four B
  pictures share one shape with each other (not the Bog Oak Knife's), so one script could make all four.
- **"Three different levels of power".** Read as the three looks (Plain, Shadow, Fate). Not confirmed.
- **Sizes from batch 2:** the axe's haft is 4.6 to 5.6 cm thick at 80 cm; the spear's shaft 4.2 cm; the staff's 6 to
  8 cm, as painted. The Faire Cutler's blade is 12.1 cm (his prompt says 13). All sizes and grip points are proposals.
- **The spear and the staff were the coordinator's pick** (18 over P2, R19 over R17).
- **The license.** Not chosen ("we will come back to that"). Suggested: CC BY 4.0 for art and models, MIT for code.
- **The Bog Oak Knife variants (B1 to B6):** his "make more of the first io knife" was read as same-shape colour
  variants; he hasn't confirmed that reading.

### Known weak spots to fix if he asks
- **Lanterns:** glass and paper are solid paint with a glow, not see-through; pierced work is painted, not cut; his
  painted highlights stay put when a lantern turns; the Signal Lantern's file is 1.55 MB (2048 px paint). Each
  lantern's own list is in `models/props/REPORT.md`.
- **Every weapon:** the viewer's warm light makes steel, iron, bronze, pearl and pale wood look tan or orange.
- **Every weapon:** metal is matte (one material per model). A real fix is a roughness and metal map in
  `lib17.write_glb_nodes` plus a sky reflection in the viewers. Offered to him, not done.
- **Faceted weapons:** his finest facets are paint on bigger real planes; crystal doesn't look deep or see-through
  (one plain material); the greatsword's gold is patchy and its crimson browner than his in the viewer's light.
- **Each model's own list** is in `models/REPORT.md` under "What doesn't match". The ones he is most likely to see:
  rims and rings run straight where his tilted camera curves them; guards look thinner than his from his angle (camp
  knife, messer); the main-gauche's shell is dark and streaky from behind; the owl head's back is a mirrored pattern.
- **Shared tools, found by the helpers and not yet fixed** (each item script works round it): raised detail loses its
  colour in the bake; a thin blade's edge bakes as bright fuzz; thinning can swallow a thin blade; the cutout drops
  very dark parts of a `.jpg`; flat ends and thin blocks get long triangles that paint as streaks; a very long blade
  needs its texture laid out by hand. The lists are in `models/REPORT.md` and `docs/technique.md`.
- **The live page:** a tall weapon's tip can sit under the status pill below the title.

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
   six in batch 4 through a build lock): copy `tools/fantasy_weapons_05/` to a new batch folder first (its manifest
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
   the artifact tools (`publish_files` with the slug and the page's current version, which `get_artifact` gives; only
   `index.html` and the new `models/<id>.json` need sending, plus anything in `lib/` that changed). Update it each
   time a model passes your check, and still send him the HTML file (`models/effects-viewer.html`) at the end of a
   round.
   **Hanging parts:** after a model with a `charm` part, shoot `python3 -I tools/effects/dangle_strip.py <viewer.html>
   collections/fantasy-weapons/models <ids in page order>` (keep the strips of weapons that have something hanging) and
   `python3 -I tools/effects/dangle_frames.py <viewer.html> <folder> <id>` for a clip of one swing, and look at both.
6. **A weapon from words (no picture):** write it in `collections/fantasy-weapons/descriptions.md` (next ids `D3`,
   `D4`), check it like a drawing (`docs/technique.md`, last section), send a helper with the usual brief changed as
   `docs/modeling-brief.md` says at its end, add the script to `tools/fantasy_weapons_03/` and its `run_all.sh`, and add
   a catalog row with `picture` set to `described` and an empty `art_file`. Only when he asks for one.
7. **New prompts:** edit `prompts.md` and `catalog.csv` by hand. Painted items end with the painted style line, realistic
   ones with the realistic style line; copy them from an existing prompt. Also add them to his prompts doc if he uses it
   (a claude.ai doc titled "Fantasy Weapons — Picture Prompts"; the repo is the source).
8. **Objects (props):** copy `tools/props_01/` for a new batch (or add item scripts to it), brief helpers with
   `docs/modeling-brief.md` plus its "not flat" rules, one helper per object, builds through the lock, tools run with
   `python3 -I -B`. Check each hand-back turned round, every lit side face-on. Then `tools/props_01/run_all.sh` steps:
   manifest, `models-sheet.jpg`, and the page:
   `python3 -I -B tools/effects/build_objects_viewer.py collections/altar-pieces-and-places/models/props/objects-viewer.html altar-pieces-and-places/props:<id> ...`
   then `python3 -I -B tools/effects/objects_strip.py <viewer.html> <folder> <ids>` and look at the strips. Live page:
   `python3 -I -B tools/effects/build_live_page.py --objects <folder> <status.json> altar-pieces-and-places/props:<id> ...`
   and publish as in step 5, to the objects page's slug. The folder to publish must be in the session's scratchpad.
