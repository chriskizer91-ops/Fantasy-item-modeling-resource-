# Epic altars: the scripts

How the ten altars in `collections/epic-altars/` were made. The method is written out in full in
[`epic/GUIDE.md`](epic/GUIDE.md).

These scripts are not stand-alone. They plug into the altar game they were made for (the `game/` folder of
`chriskizer91-ops/io-and-kore-lighting-the-alters-`), because they use its stone baker, its stone shader and its
kit of candles, flowers and props. To rebuild anything, copy the `epic/` folder here to `game/src/epic/` in that repo,
then, from `game/`:

| Step | Command | What it does |
| --- | --- | --- |
| 1. Bake the stone | `node src/epic/bake/run.mjs <key> <out dir>` | builds the 13 to 35 million triangle detailed stone and bakes it onto the light game model (2048 x 2048 atlas) |
| 2. Pack it | `python3 src/epic/bake/pack.py <key> <out dir>` | writes `src/epic/baked/<key>.js` (the baked texture planes and the game model) |
| 3. The viewer | `node src/epic/viewer/build.mjs`, then `node src/epic/viewer/build_single.mjs <out.html>` | the phone viewer as one HTML file |
| 4. Export a scene | `node src/epic/tools/export.mjs <dir> epic:<key>` | every mesh and light of one dressed altar, for the next two steps |
| 5. GLB | `python3 src/epic/tools/to_glb.py <dir> <out.glb>` | the standard 3D model file |
| 6. Check it | `python3 src/epic/tools/glb_preview.py <out.glb> <out.png>` (under `xvfb-run`) | a picture of the GLB as a plain 3D app shows it |
| Pictures | `xvfb-run -a python3 src/epic/tools/render.py <dir> <out.png> [--day] [--view far]` | night and day pictures close to the game's look |

The keys are `bower, mirror, bells, hourglass, sunshrine, reaping, frost, wreck, rookery, fen`. `altars.json` is the
plan for all ten (land, mood, shape, what stands on each, light, stone); `make_prompts.py` wrote the picture prompts
page from it.

The baked `src/epic/baked/*.js` files (about 14 MB) are left out here: step 1 and 2 make them again, and the finished
models are the GLB files in the collection.
