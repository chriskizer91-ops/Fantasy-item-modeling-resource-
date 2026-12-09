# Handoff: where things stand

Read this first, then `CLAUDE.md`. Update this page at the end of every session (keep it one page).

## Last updated: December 9, 2026

### Done
- **Altar Pieces and Places** (`collections/altar-pieces-and-places/`): 59 items, 45 with pictures (4 tents and 5 ruins,
  outside and inside, each with a reference pack and 3 props: 27 props in all), 3 buildings modeled (U3 house, U1 tower, U4 gatehouse):
    - **U3 The Old Stone House** (`models/`, see `models/REPORT.md`): the first building. He left the pick to Claude
      ("pick one that you think would be easiest"); it took two passes. One GLB with the parts `house`, `roof`, `door`,
      `props`, `ground`.
    - **Walking is built in** (his rule, Dec 8): `models/ruins-viewer.html` has an outside view and a walk view, made
      by `tools/ruins_01/` for any building (`walk.py`, `viewer_template.html`, `shoot_viewer.py`).
    - **In the Claude app:** an artifact of the same viewer, "Ruins · walk-through" (all three buildings; the name at the top is a picker)
      (`https://claude.ai/artifact/JqmZktBvDtPNZbQ59MFGo1`, private to him), made with `build_artifact.py group:ruins`.
      The tents have their own: "Tents · walk-through" (`https://claude.ai/artifact/QB1di6QGmNa249mcdPj7KZ`, private to
      him; both tents so far), made with `build_artifact.py <folder> group:tents`. Add later tents to it
      as new versions.
      Slug `907a85ae-8920-40b9-babd-23f0be611078`; live version after the gatehouse went in: `1796834136-ef7d`. Its
      files: index.html, four three.js files, and each model as `.model.js` pieces of 20 MB (an artifact file may not
      pass 32 MB; one publish may not pass 64 MB, so send only the files that changed).
    - **One page per group.** `build_viewer.py out.html group:ruins` (and `group:tents`), the same for
      `build_artifact.py`: the ruins page is 67 MB with three buildings, so the tents get `models/tents-viewer.html`
      and their own artifact.
- **Ritual Items** (`collections/ritual-items/`): 17 pictures, 17 models, phone viewer. Finished.
- **Fantasy Weapons** (`collections/fantasy-weapons/`): 60 designs in `catalog.csv` and `prompts.md`, 24 of them with
  his pictures, 2 modeled:
    - R1 The Highland Claymore and 02 Peat-Cutter's Hook Knife (`models/`, see `models/REPORT.md`).
    - `models/effects-viewer.html`: both, with Plain, Shadow and Fate effects.
- **Effects** (`effects/weapon-effects.js`): Shadow and Fate (purple-black energy charging up), live on any model.

### Note for whoever merges weapons batch 2 (Dec 8 morning)
- Dec 9: `index.json` was rebuilt on the branch `claude/ecstatic-gauss-9phwpg` to add the Old Stone House, so it now
  lists the 74 weapon rows of this branch's catalog. The weapons gallery, its contact sheet and the weapons counts in
  the root README were left alone, as below. After any merge just run `python3 tools/build_index.py` again.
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
- **The Broken Watchtower (U1) is modeled** (he said "let's do the tower next", Dec 9; two passes). A 2.31 million
  triangle sculpt baked onto a 41,598 triangle game model, 20.3 MB, walk check passed, stair climbable to 9.1 m. It is
  in `models/` with its sheet `u1-the-broken-watchtower-sheet.jpg`, its section in `REPORT.md`, the catalog rows, the
  viewer (the name at the top picks the building) and the artifact. Proposals for him to confirm: room 5.0 m across
  inside (his roomier-rooms wish), tower 6.4 m across and 16.1 m tall, a person-sized double door, the walk starting
  1.8 m from the foot of the steps. Weak spots are in the report (breach narrower than his, chunky blossom, dark stair
  underside). A usage limit stopped the helper twice; a helper stopped that way is resumed with a message once the
  limit resets. To rebuild: `sh tools/ruins_01/run_all.sh u1` (about 4 minutes; needs the scratch folder
  `/home/claude/work/ruins01/`).
- **The Castle Gatehouse (U4) is modeled** (Dec 9; three passes; section in `models/REPORT.md`). 51,962 triangles,
  22.3 MB, parts `house`, `portcullis`, `banner`, `props`, `ground`; no door, a passage you walk straight through
  (`inside.through`). Sizes are proposals: passage 4.0 m wide, 3.8 m long; towers about 4 m across, 10.3 m tall;
  18 m wide with the wall stubs. Weak points he may raise: foxgloves, thin portcullis bars, columns' repeating paint,
  the passage shorter than his passage pictures. The great hall (his U4 inside pictures, catalog row U4-in) is a
  separate building with no outside pictures and is NOT modeled: he was asked how he wants it, no answer yet.
  Lesson for every building: the helper's sheet did not show the wall stubs from behind or above, where they were
  missing faces. Take your own pictures from above and from behind every free-standing wall before accepting.
- **The Herders' Round Tent (N3) is modeled** (Dec 9; one pass, accepted after the coordinator's own check; section
  in `models/REPORT.md`). 32,026 triangles, 16.4 MB, parts `house`/`roof`/`door`/`props`/`ground`, `group: "tents"`
  in the manifest, its own page `models/tents-viewer.html` (23 MB, `build_viewer.py ... group:tents`) and its own
  artifact (see "Artifacts" below). Sizes are proposals: room 6.0 m across inside, 6.3 m across outside, 4.7 m to the
  pipe's cap, door opening 1.47 m wide by 2.15 m. Weak points he may raise: plain cone tassels, thin ropes and small
  pegs, a ceiling darker and more purple than his, a 12 m ringed ground disc, smooth horns. His saddle, barrel and
  bundles outside are not made (he did not name them). Script `tools/ruins_01/n3_herders_round_tent.py`; the round
  tools it added (`Rev`, `CropPic`, `even_light`) are at the end of `bld.py` for the next round tent.
- **The Fortune Tent (N2) is modeled** (Dec 9; one pass by the helper, then the coordinator re-read the floor;
  section in `models/REPORT.md`). 47,459 triangles, 14.2 MB, parts `house`/`roof`/`beads`/`props`/`ground`, no
  door leaf, `walk.pass_through: ["beads"]`. On `models/tents-viewer.html` (42 MB, both tents) and in the tents
  artifact. Sizes are proposals: room 6.0 m across inside, 6.2 m across at the foot, 4.7 m to the moth. Weak points
  he may raise: chunky bead glass, a jagged patch on the roof above the door, tassels, a squarer doorway than his,
  darker velvet. The brazier by the door is not made (it is prop N2-p1).
- **STOP before another model.** On Dec 9 he said: "I think we may be doing a different modeling technique going
  forward. I'm checking some things." Do not start the Long Tent, the Cutler's Stall or anything else until he says
  how he wants to go on.
- **Tents after that.** He wants "some of the tents" next. On December 9 he brought a reference pack for each of the
  four (`art/refs/n1-...` to `n4-...`: outside four views, inside four walls, empty inside, three props; the 12 props
  are catalog rows N1-p1 to N4-p3). He has not said which next. Proposed order and sizes are in `docs/decisions.md`
  ("December 9, 2026 (night)"): the Herders' Round Tent (done), the Fortune Tent (done), then the Long Tent, the Cutler's Stall. Do not run a tent helper while the gatehouse helper is
  running: they would edit the same scripts and `manifest.json`, and two helpers use his allowance twice as fast.
  For tents: cloth doorways with no door leaf work already ("No door"), and hanging things you walk through (bead
  strings, cloth flaps) are their own node named in the manifest's `walk.pass_through` (tested on the round tent).
  The Cutler's Stall pictures disagree with each other (see decisions); ask him before modeling it.
  `ruins-viewer.html` was already 63 MB with the gatehouse's first pass in it (GitHub warns above 50 MB and refuses
  100 MB; his Hyperdot Arcade limit is also 100 MB), so the tents need their own viewer page (for example
  `tents-viewer.html`, built by the same `build_viewer.py` from the tent entries only), not more buildings in this one.
- **The Old Stone House's size is settled: it stays as it is** (walls 5.8 x 3.25 m, 1.9 m door). He tried the size
  buttons and kept size A; the buttons are out of the artifact again. He wants ROOMS drawn bigger in future pictures
  instead; the paragraph for the image session is in the collection's `prompts.md` ("Roomier rooms"). If he brings
  roomier pictures of the house, model them as a second, regular-sized house and keep this one as the tiny one.
- **Still for him to confirm** (proposals): the
  floor 0.3 m up with a step, the part names, the building budget (about 17,000 triangles, 2048 px textures), and how
  walking is steered (a ring under the left thumb walks, a drag looks round, 1.6 m eye height). Also whether the 3D
  view shows in the artifact on his phone (the artifact check here cannot draw 3D).
- **Which building or prop next.** The tents come next (above). Two ruins are left: the chapel with a tree through the roof (a box like the
  house) and the round thatched hut (which can reuse the tower's round-wall tools in `bld.py`). The props (U1-p1 to
  U5-p3 and N1-p1 to N4-p3) are item-sized.
- **Which pictures to model next.** He names them; don't start one he hasn't named. Pictures without models so far:
  01, 04, 13, 14, 18, M7, P1 to P5, R2 to R10, R17, R19 (see the `picture` and `model` columns of `catalog.csv`).
- **More pictures.** He makes them in ChatGPT from `prompts.md` and sends them in batches.
- **The license.** Not chosen ("we will come back to that"). Suggested: CC BY 4.0 for art and models, MIT for code.
- **The Bog Oak Knife variants (B1 to B6):** his "make more of the first io knife" was read as same-shape colour
  variants; he hasn't confirmed that reading.

### Known weak spots to fix if he asks
- Old Stone House: the thatch is darker, shorter and neater than his long pale straw; the chimney is narrower and
  plainer than his; the roses look like crumpled leaves close up; the ground away from the door is soft. Full list in
  its `REPORT.md`.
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
4. **A building:** start from `tools/ruins_01/` and the buildings part of `docs/modeling-brief.md`. `./run_all.sh`
   rebuilds the model, manifest, sheet and viewer and must end with WALK CHECK PASSED. Check the model from its four
   corners and both ends yourself. For the Claude app: `python3 tools/ruins_01/build_artifact.py <folder>`, then publish
   that folder's files to the artifact above (a new version, not a new artifact). Also needs
   `pip install --break-system-packages scipy scikit-image playwright`.
5. **Effects viewer:** `python3 -I tools/effects/build_effects_viewer.py collections/fantasy-weapons/models/effects-viewer.html fantasy-weapons:<id> ...`
   (ids from `models/manifest.json`). Check it with `python3 -I tools/effects/shoot.py <viewer.html> <out_prefix> <index> <none|shadow|fate> <seconds>`.
6. **New prompts:** edit `prompts.md` and `catalog.csv` by hand. Painted items end with the painted style line, realistic
   ones with the realistic style line; copy them from an existing prompt. Also add them to his prompts doc if he uses it
   (a claude.ai doc titled "Fantasy Weapons — Picture Prompts"; the repo is the source).
