# Ruins, batch 1: the scripts

These scripts turn Christopher's pictures of a building in `collections/altar-pieces-and-places/art/` (the main
painting, and the reference pack in `art/refs/<building>/`) into a 3D game model in
`collections/altar-pieces-and-places/models/`. They are the item method of `tools/fantasy_weapons_01/` (cut out,
sculpt in fine detail, paint from his pictures, thin to a game model and bake, save and check), stretched to a
building. The first one is U3 The Old Stone House.

What is new for buildings:

- **Rulers, not one camera.** His straight-on views (front, rear, left, right, inside walls) are not drawn to one
  scale, so each gets its own ruler from metres to pixels, set by the wall ends, the ground and the eaves.
- **Walls with thickness.** Each wall is an outer and an inner face, painted from the outside and inside
  pictures; the hidden sides of each opening and the wall tops are painted by folding the two faces round the
  edge and blending in the middle; where two views meet at a corner the colours are evened out.
- **Timbers from swatches.** Each beam is painted from a straight stretch of timber in one of his pictures.
- **Texel painting.** Flat faces remember how they were painted, so the bake paints every texel straight from
  his picture (sharper than the sculpt's points) and makes the normal map from the same relief heights.
- **Walking.** Every building can be walked through from a camera's point of view (his rule, Dec 8, 2026). The
  model is made for it: the doorway is a real opening, the door its own part, and the floor, the step and the
  ground real surfaces. See `walk.py` and `shoot_viewer.py` below.
- **Named parts and two materials.** The GLB has the nodes `house`, `roof`, `door` (its own origin on the hinge,
  so it can swing), `props` and `ground`; an `outside` and an `inside` texture set.

## Files

| File | What it does |
| --- | --- |
| `u3_old_stone_house.py` | The Old Stone House: how each picture was read, its size, every part, the bake. |
| `u1_broken_watchtower.py` | The Broken Watchtower, the first round building: the four views wrapped round the wall, the breach, the climbable stair, the double door, trees and fallen blocks. Uses the round-wall functions at the end of `bld.py`. `sh run_all.sh u1` rebuilds it (about 4 minutes); `sh run_all.sh u3` the house. |
| `bld.py` | Building tools: pictures with relief, rulers, flat faces with holes, strips, beams, swatch paint, thatch slabs that taper at their edges, material-only copies of a picture (`OnlyFrom`: every pixel that is not straw, or not rose, replaced by the straw or rose next to it, so a part can only be painted with its own material), corner levelling, the texel bake, the GLB writer with nodes and two materials. |
| `lib17.py`, `kit.py` | The item tools, copied from `fantasy_weapons_01` (paths changed in `kit.py`). |
| `cutout.py` | Cuts his pictures out of their plain backgrounds (small copies go in `models/cutouts/`). |
| `render.py` | Draws the model from set views (front, rear, left, right, top, three-quarter, inside, or any `name=az,el`, e.g. `fr=40,25`) with headless Chrome and three.js. `--door=95` opens the door; `--size=1100` sets the picture size. Textures are filtered at the screen's best anisotropy (`--noaniso` turns that off), so faces seen at a slant stay sharp instead of smearing into stripes. |
| `make_manifest.py` | Writes `manifest.json`: sizes, origin, nodes, door hinge, inside floor, window glow point, and the `walk` entry. |
| `make_sheet.py` | The tall proof sheet for a phone: his main painting beside the model at about the same angle, then the model from its four corners (the angles a player sees), then each of his straight-on pictures beside the model from the same side. |
| `walk.py` | Walking, built in for every building: works out the eye height, the walker's width, the tallest step it climbs and a spot to stand outside and inside, from the building's door and floor. `make_manifest.py` saves them as the manifest's `walk` entry. |
| `viewer_template.html`, `build_viewer.py` | The phone viewer, packed into one offline file. Two views: **outside** (one finger turns the building, a pinch comes closer) and **walk** (a camera at eye height: the left thumb's ring walks, a drag looks round, walking into the door pushes it open, "Go inside" jumps into the room). The walker bumps into the model's own triangles, so nothing is set up by hand for a building. With more than one building in the page, the name at the top becomes a picker. Double doors (`door` and `door_2`, from the manifest's `door.second_leaf`) both swing; a round room is known from `inside.floor_circle_m`; `size_label` is the line under the name. `?size=1.2` shows the building 1.2 times bigger against the same walker and `?try=1,1.2,1.4` adds size buttons, for choosing a size by walking it (the saved model is not changed). |
| `shoot_viewer.py` | Walks the built viewer at phone size (412 x 915): turns the building, walks up the path, pushes the door open, goes in through the doorway, looks round, is stopped by a wall, and comes out. Saves a picture of each step and ends with WALK CHECK PASSED or what failed. A building with no door (an open gateway) skips the door-pushing, and one whose inside is a passage open at both ends (`inside.through` in the manifest) must let the walker in at the front and out at the back. `python3 -I shoot_viewer.py viewer.html shots [id]`. |
| `build_artifact.py` | Lays the same viewer out as a folder of files for a claude.ai artifact, so he can open a building in the Claude app (the model travels as a script of text, because an artifact does not serve `.glb` files). With no id it packs every building, each model loaded when picked (`group:ruins` or `group:tents` in place of ids packs one group, and `build_viewer.py` takes the same: the ruins and the tents each get their own page); a model over 15 MB travels in pieces, because an artifact file may not be over 32 MB. `RUINS_TRY_SIZES=1,1.2,1.4` in front adds the size buttons. |
| `run_all.sh` | Rebuilds everything (about 2 minutes). |

## Run them

```
pip install --break-system-packages trimesh fast-simplification xatlas pygltflib manifold3d   # once
cd tools/ruins_01
./run_all.sh
QUICK=1 TEX=1024 python3 u3_old_stone_house.py      # a fast, coarse check while working (about 15 s)
```

The building script saves its numbers to `/home/claude/work/ruins01/<id>.json`, which `make_manifest.py` reads,
and some check pictures (the thatch outline, the painted ground plan) to the same folder. The 2-million-triangle
sculpt is never saved in the repo; only its triangle count is kept. three.js is read from his Cast of Five repo
(`lib/three`), read only. For a new building, copy `u3_old_stone_house.py`, set its pictures and rulers, and add
its pictures to `PAIRS` in `make_sheet.py`.
