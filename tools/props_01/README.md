# Props, batch 1: the three lanterns

Christopher said: "model the three lanterns first using the same script as the swords though I know that these are
not as flat as the weapons have been, so you may have to adjust the script". These are the first models of the props in
`collections/altar-pieces-and-places/` (catalog ids U1-p3, U5-p3 and N1-p3), built by three helpers at the same time.
The models go to `collections/altar-pieces-and-places/models/props/` and the honest report is that folder's `REPORT.md`.

The folder is a copy of `tools/fantasy_weapons_05/`: the same sculpt, paint, thin and bake. What is different for an
object that is not flat:

- **It is built all the way round.** Each script first works out, from the picture, how many sides the lantern has,
  the angle the picture looks from, and the radius at each height, and says so at the top in plain words.
- **The sides the picture can't see are painted from the sides it can,** turned round the middle of the lantern.
- **Lit glass or paper is solid paint with a glow map,** not see-through. The fire he painted is on the pane.
- **The parts have other names:** `body` (metal and frame), `glow` (the lit panes), `charm` (a tassel that hangs loose),
  `mount` (a wall bracket a game can leave out). A standing lantern's origin is the middle of its base; a hanging
  lantern's is the point it hangs from.
- **His pictures are in sub-folders** (`art/refs/...`), so `make_sheet.py` finds a prop's picture through its
  catalog row.

What was learned is in `docs/technique.md` ("What the lanterns taught").

## Files

| File | What it does |
| --- | --- |
| `itemU1p3_signal_lantern.py` | U1-p3 Signal Lantern: six-sided iron lantern with violet glass, standing on three feet, a ring on top. |
| `itemU5p3_foxfire_lantern.py` | U5-p3 Foxfire Lantern: six-sided bronze lantern with green fire, hanging by two rings from a wall bracket. |
| `itemN1p3_faire_lantern.py` | N1-p3 Faire Lantern: round paper globe on twelve brass ribs, with a bead and tassel that swing. |
| `kit.py`, `lib17.py`, `cutout.py`, `render.py`, `montage.py` | Shared tools, as in weapons batch 5. |
| `make_manifest.py` | Writes `models/props/manifest.json` from the numbers each script saved. |
| `make_sheet.py` | The proof sheet: his picture beside the model from the same angle, then five more views. |
| `check.py`, `phone_picture.py` | Quick checks and one phone-shaped picture per model (into the scratch folder). |
| `run_all.sh` | Rebuilds all three lanterns, the manifest, the proof sheet and the objects page. |

## Run them

```
pip install --break-system-packages numpy scipy scikit-image pillow trimesh fast-simplification xatlas pygltflib manifold3d playwright
cd tools/props_01
./run_all.sh
```

Several helpers at once: run every item script through the lock,
`flock /home/claude/work/props01/build.lock python3 -B item<...>.py`. Use `python3 -I -B` for the shared tools (`-I`
alone still writes `__pycache__` into the repo). Numbers are saved to `/home/claude/work/props01/<id>.json`. The
million-triangle sculpts are never saved in the repo. three.js is read from his Cast of Five repo (`lib/three`),
read only.

## Known gaps in the shared tools

- `render.py` has no perspective view and no way to dim the glow; a helper who needs either writes a small render page
  in scratch.
- `lib17.uv_layout` wastes texture on a lantern's many small parts. The Faire Lantern script unrolls each part and
  packs the pieces itself; copy that for the next round object.
- `lib17.write_glb_nodes` gives every part one non-metal material.
