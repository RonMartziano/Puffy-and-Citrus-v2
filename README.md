# Puffy & Citrus 2

A cosy 3D aquarium that grows into a city. Raise Puffy the goldfish, build homes from lost human things
(a teapot townhouse, a teacup café, a pocket-watch tower), tend a strange tree, and meet Citrus.

## Run it
Tools live in `.tools/` (Node and Blender 5.3 as a Python module), so nothing is installed system-wide.

    export PATH=$PWD/.tools/node/bin:$PATH
    npm run dev        # http://localhost:5173, plus a Network address for phones on the same Wi-Fi
    npm run build      # static site in dist/

On iPhone: open the Network address in Safari, then Share > Add to Home Screen for full screen.
Add `?dev&night=1` to the address to preview night. To start over, clear the site's data.

### From a fresh clone
`.tools/` is not in the repo. With Node 22 or newer installed:

    npm install
    npm run dev

The finished models are included, so Blender is only needed to change the art: make a Python 3.13 environment
in `.tools/blender` and install `bpy numpy scipy pillow` into it. The browser tests also need `npx playwright install chromium`.

## Things to preview
Add these to the address with `?dev`: `night=1` for night, `season=0` to `3` for snow, blossom, fireflies or leaves.

## Where things are
| Path | What |
|---|---|
| `src/data.js` | All balance and content: prices, tiers, fish, helpers, skins, goals |
| `src/game.js` | Rules only, no graphics. Safe to simulate |
| `src/world.js` `actors.js` `materials.js` `post.js` | Tank, characters, water/caustics shaders, bloom and depth of field |
| `src/main.js` | Camera, touch input, cinematics, main loop |
| `src/songs.js` `audio.js` | The eight tunes, and the instruments and effects that play them |
| `src/ui.js` `style.css` `sketches.js` | Interface, and Belle's pencil drawings |
| `art/*.py` | Blender models and the path-traced room |

## Change the art
    .tools/blender/bin/python art/characters.py   # or buildings.py, extras.py, treasures.py
    node art/pack.mjs                             # compress into public/models
    .tools/blender/bin/python art/room.py day     # or night

## Check it
    node test/economy.mjs    # simulates the whole game and prints pacing
    node test/play.mjs       # plays the opening with real input (dev server must be running)
    node test/life.mjs       # neighbours, sleep, paint, journal, photo mode
    node test/new.mjs        # tricks, favours, letters, moving the tree, the orange, landmark scenes
    node test/visits.mjs carousel bath_house bakery library   # neighbours using each place
    node test/music.mjs      # every tune stays in harmony, and they vary
    node test/feed.mjs       # Puffy always reaches his food
    node test/sound.mjs      # iPhone sound rules
    node test/perf.mjs       # frame cost at iPhone resolution
