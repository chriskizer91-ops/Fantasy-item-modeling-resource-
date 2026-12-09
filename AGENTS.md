# For AI agents

Where the work stands and what comes next: `docs/HANDOFF.md`.

To find items, start with `index.json`: every item in the repo, with its collection, kind, size and the paths to its picture and
3D model (`null` when there isn't one yet). Paths are relative to the repo root.

- Collections live in `collections/<collection>/`, each with `catalog.csv` (the source the index is built from),
  `art/`, `models/` and a gallery `README.md`.
- To find a weapon by look rather than name, open the collection's `contact-sheet.jpg`.
- To add a picture or a model: put the file where the catalog row's `art_file` or `model_file` says, set `picture` or
  `model` to `yes`, then run `python3 tools/build_index.py`.
- A few weapons have no picture: they were designed in words (`collections/fantasy-weapons/descriptions.md`) and
  built from the description. Their catalog rows have `picture` set to `described` and an empty `art_file`.
- How the models are made: `docs/technique.md`. The rules for making new ones (owner's standing rules, where scratch
  files go, what is read-only) are in `CLAUDE.md`; follow them whatever agent you are.
- Live effects (shadow, fate) that layer on any weapon model: `effects/weapon-effects.js` and its README.
- Props (lanterns so far) are in `collections/altar-pieces-and-places/models/props/`, with their own `manifest.json`,
  `REPORT.md` and `objects-viewer.html`. Their GLB parts are `body`, `glow` (lit glass or paper), `charm` (hangs loose)
  and `mount` (a fixed bracket).
- Never edit or overwrite a picture in `art/`. Work on copies.
