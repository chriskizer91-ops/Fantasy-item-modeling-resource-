# Fantasy Item Modeling Resource

Christopher's workshop for fantasy weapons and items: his pictures, the prompts that make them, the 3D models made from
them, and the method that turns a painted picture into a game model. Anything here can go into any of his games
(Altars of Thariea, The Cast of Five on Thareia, Coven of the Moon Faire and the rest).

## What's here

| Folder | What it holds |
| --- | --- |
| `prompts/` | Picture prompts for ChatGPT. `weapons-batch-01.md`: 20 blades and 10 magic weapons. |
| `catalog/` | One list per batch: name, who carries it, land, size, and whether the picture and model are done. |
| `assets/2d/` | His pictures, one folder per batch. `item-art-01-17/` is the first 17 (from Altars of Thariea). |
| `assets/3d/` | The game models (GLB files), proof sheets and a one-file phone viewer, one folder per batch. |
| `tools/` | The scripts that make the models. `items_01_17/` is the method used for the first 17. |
| `docs/technique.md` | The method in plain words, and what was learned. |

## The method in one breath

His picture is cut out of its black background, built as a very detailed sculpt (1 to 4 million triangles) from its
real parts, painted from the picture itself, then baked onto a light game model of about 5,000 triangles with a
1024 px colour picture and a 1024 px surface-detail picture. Each item builds in under 20 seconds once its script is
written. See `docs/technique.md`.

## What's done

- **Items 01 to 17** (Dec 7, 2026): six blades, bangles, a bell, necklaces, a ring and five altar pieces. All 17 are
  modeled. Open `assets/3d/items-01-17/items-viewer.html` on a phone to turn them with a finger.
- **Weapons batch 01** (Dec 7, 2026): 30 prompts written. No pictures or models yet.

The first 17 came from `chriskizer91-ops/Altars-of-thariea-` (commit 5266a3e), where they were made.
