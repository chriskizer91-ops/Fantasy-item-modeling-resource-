# Weapon effects

One 3D model, many looks. The models in this repo are plain; the effects here are drawn on top of them by code, live,
so the same GLB can be a plain sword, a shadow sword or a sword charging with fate, and any game can switch between
them.

| Effect | What you see |
| --- | --- |
| `shadow` | Dark violet smoke curling off the blade, a faint violet haze, drifting motes, a cold violet rim on the steel. |
| `fate` | Purple-black energy charging up over about 3 seconds: motes pulled in from the air, black mist, arcs crackling over the blade, sparks coming faster and faster, glowing veins in the steel; then a release flash with a ring of light and a burst, and it charges again. |

## Use it in a three.js game

```js
import * as THREE from 'three';
import { WeaponEffects } from './weapon-effects.js';

const weapon = (await new GLTFLoader().loadAsync('r1-the-highland-claymore.glb')).scene;
const fx = new WeaponEffects(THREE, weapon, { base: m.blade_base, tip: m.tip });  // m = the model's manifest entry
fx.setViewport(renderer.domElement.height, camera.fov);
fx.set('fate');                       // 'none' | 'shadow' | 'fate'
fx.setBackdrop(true);                 // only when the background is light (white): see below
// in the game loop:
fx.update(dt);
```

The effects follow the blade's real surface (the GLB node named `blade` when there is one), so straight swords,
curved knives and hooked blades all work. Sizes scale with the blade's length, so a 26 cm knife and a 140 cm sword
look alike.

Glow and sparks are added as light, which shows nothing against white. On a light background call
`fx.setBackdrop(true)`: they are then drawn as darker coloured motes. Fate still reads weaker on white than on dark.

## See it on a phone

`tools/effects/build_effects_viewer.py` packs models, three.js and these effects into one HTML file that works
offline. Tap Plain, Shadow or Fate; the arrows change weapon. Each collection's `models/` folder has its built viewer.
The page fits each weapon to the screen, so a knife and a 2 m spear both fill it. `tools/effects/preview_strip.py`
shoots each weapon in four looks (Plain, Shadow, Fate charging, Fate releasing) into one strip and reports page errors.

Two buttons change how the weapon is shown, and the page remembers them: **Background** steps through dark plum,
solid black and white; **Light** steps through 1, 2 and 3 (the light on the weapon 1, 1.7 and 2.8 times as strong).
For a still picture, put them in the address: `?still&i=<n>&bg=dark|black|white&light=1|2|3`.

`tools/effects/build_live_page.py` makes the same viewer as a small folder instead of one file (the page, three.js,
and one small file per model), with a list of the models still being built. It is for a page that is published
privately and updated while a batch is being made:
`python3 -I tools/effects/build_live_page.py out_folder status.json fantasy-weapons:<id> ...`

## Hanging parts that dangle

`dangle.js` makes a weapon's hanging part (the GLB node named `charm`: a ribbon, cord, feathers, a bell, a lantern)
hang and swing under gravity, and follow the weapon when it turns or is swung. Each separate piece moves on its own:
two ribbon tails or two feathers are tied where they hang from and swing apart below. Thin parts (cords, cloth)
bend and trail; thick lumps (a bell, a lantern, a bead, a knot) swing as one solid piece; the weapon pushes the
charm out of its blade and grip. It rigs itself from the mesh, so nothing has to be set up by hand.

```js
import { Dangle } from './dangle.js';

const d = new Dangle(THREE, weapon, { pivot: m.charm_pivot, restDirection: m.charm_rest_direction, ...m.charm_dangle });
// in the game loop, after the weapon has been moved:
d.update(dt);
d.reset();     // after teleporting the weapon: the charm starts again, already hanging
```

`m` is the model's entry in `models/manifest.json`: `charm_pivot` (where the charm hangs from, in the model's own
metres) and `charm_rest_direction` (which way it hangs at rest). A few models need a nudge, given as options:
`stiffness` (thin parts stiffer or floppier, default 1), `flat` (stiffness of flat pieces such as feathers, 0 to 1),
`clamp` (how firmly the parts at the root keep their angle, for feathers bound round a shaft), `damping`, `gravity`,
`segments`, `sleep` (seconds the weapon must be still before the charm stops being simulated, default 3). The full
list is at the top of `dangle.js`. Until those numbers go into the manifests as `charm_dangle`, the viewer builder
keeps them in a small table (`DANGLE` in `tools/effects/build_effects_viewer.py`). It costs well under a
millisecond a step for the largest charm here (91 pieces).

On the phone page, **Turn** turns the weapon from pointing up to level to pointing down and back, and **Swing** swings
it once, so you can watch the charm hang and move. For checking: `tools/effects/dangle_strip.py viewer.html out id ...`
shoots each weapon pointing up, level, pointing down and mid-swing in one strip, and
`tools/effects/dangle_frames.py viewer.html out id` shoots 12 frames close on the charm through one swing and its
settling, as JPEGs and a GIF. The page also takes `?still&i=<n>&pose=up|level|down&settle=<s>&swing=<s>` to draw
one exact moment.

## Adding an effect

Add a method like `_shadow(dt)` that emits particles (`this.smoke`, `this.glow`, `this.spark`) from blade points
(`this._pick(edgeOnly)`) and sets the steel's glow (`this._auraSet(intensity, colour, charge)`), then call it from
`update()`.
