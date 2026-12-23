# Puffy & Citrus 2

A cosy 3D underwater world that grows into a city. Raise Puffy the goldfish, build homes from lost human things
(a teapot townhouse, a teacup café, a pocket-watch tower), tend a strange tree, and meet Citrus.

## Run it
Tools live in `.tools/` (Node and Blender 5.3 as a Python module), so nothing is installed system-wide.

    export PATH=$PWD/.tools/node/bin:$PATH
    npm run dev        # http://localhost:5173, plus a Network address for phones on the same Wi-Fi
    npm run build      # static site in dist/

On iPhone: open the Network address in Safari, then Share > Add to Home Screen for full screen.
Add `?dev&night=1` to the address to preview night.

## Accounts and saving (Supabase)
1. Make a project at supabase.com and copy `.env.example` to `.env.local`.
2. Fill in `VITE_SUPABASE_URL`, `VITE_SUPABASE_PUBLISHABLE_KEY` and `SUPABASE_ACCESS_TOKEN`.
3. Stop and start `npm run dev`. The first start creates the tables and settings (`npm run setup:supabase` does it by hand).

Without an access token: paste `supabase/migrations/*.sql` into the SQL editor and turn off "Confirm email" for the Email provider.
Until the keys are there the game plays as a preview and says that nothing is kept.

- Everything is saved in the database, about every ten seconds and when the page closes. The browser keeps
  only the sign-in, so players stay signed in on their device until they sign out. No game data is stored there. A town from before accounts moves over on first sign-up.
- Supabase needs an email per account, so a username is stored as `name@<project host>`. No mail is ever sent, which also means
  a forgotten password can't be recovered by the player; reset it in the Supabase dashboard.
- The newest screen wins: opening the town elsewhere stops the older page from saving.
- Saves come from the player's device, so pearls could be edited by a determined player. Fine for a single-player game;
  don't build leaderboards or trading on them.

## Telling players about a new version
Nothing to do: every build publishes its own id in `version.json`. Open games look at it once a minute and when somebody returns
to the page, and show "There’s a new version of the game" with a Refresh button that saves first.

## Hosting on GitHub Pages
`.github/workflows/pages.yml` builds and publishes the game on every push to `main`. The keys come from the repository's secrets
(Settings > Secrets and variables > Actions > New repository secret):

| Secret | What it does |
|---|---|
| `VITE_SUPABASE_URL` | Required |
| `VITE_SUPABASE_PUBLISHABLE_KEY` | Required. Ends up inside the public page, which is what it's for; the database rules protect the data. Never use the `service_role` or secret key here |
| `SUPABASE_ACCESS_TOKEN` | Optional. Creates and updates the tables on each deploy. Used only by that step, never part of the page |

Turn it on once: Settings > Pages > Source > GitHub Actions. GitHub's free plan needs a public repository for Pages, and the
site is public either way. Until both required secrets exist, the workflow stops with a warning and publishes nothing.

## Add a chapter
Copy `src/campaign/shore.js`, change the content, and add it to `PACKS` in `src/data.js`. A chapter is plain data: town sizes,
buildings, fish, letters, quest steps, guests and an ending. It needs a models file in `public/models`, two backdrops in
`public/env`, sketches in `src/sketches.js`, and a run of `node test/economy.mjs` to check the pacing.

## Adverts and the club
`Game.canBoost` holds the rules and `BOOSTS` in `data.js` the numbers. Adverts only play when a player taps a button that says
what they get: finish a building, double the pearls from while they were away, ten minutes of double earnings, or call the boat
back. Four a day, three minutes apart, only after meeting Barnaby. Nothing in the story needs one. The public web build has none;
development shows a stand-in.

## iPhone release
`npm run ios` builds the game into `ios/`. It needs a Mac with Xcode, and then:
1. Change `appId` in `capacitor.config.json` and the bundle id in Xcode. Add the app icon.
2. AdMob: put the app id in `ios/App/App/Info.plist` (Google's test id is there now), add the full `SKAdNetworkItems` list from
   Google's guide, set `VITE_ADMOB_REWARDED_IOS`, and make a consent message in AdMob.
3. RevenueCat: an entitlement called `club`, a current offering, `VITE_REVENUECAT_IOS_KEY`, and a webhook to
   `https://<project>.supabase.co/functions/v1/revenuecat` using the same text as `REVENUECAT_WEBHOOK_AUTH`.
4. Terms and privacy pages: `VITE_TERMS_URL`, `VITE_PRIVACY_URL`.
5. Set `SHORTEST` in `src/cloud.js` to 8. While testing, a password can be any length.
6. Sign in with Apple: turn on the Apple provider in Supabase, add a native Apple sign-in plugin, and pass its token to
   `Cloud.signInApple` in `src/cloud.js`.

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
| `src/campaign/` | The story: neighbours, guests, the boat, and one file per chapter |
| `src/data.js` | Balance and content for the kitchen; joins the chapters together |
| `src/cloud.js` `ads.js` `club.js` | Accounts and saves, adverts, subscription |
| `supabase/` `scripts/` | Database, membership webhook, setup |
| `src/game.js` | Rules only, no graphics. Safe to simulate |
| `src/puffy.js` | Puffy and Citrus: springs, tail, expressions, gestures and tricks |
| `src/materials.js` | Shaders: water, light, and the drawn faces |
| `src/world.js` `actors.js` `post.js` | Sea floor and scenery, the other residents, bloom and depth of field |
| `src/main.js` | Camera, touch input, cinematics, main loop |
| `src/songs.js` `audio.js` | The eight tunes, and the instruments and effects that play them |
| `src/ui.js` `style.css` `sketches.js` | Interface, and Belle's pencil drawings |
| `art/*.py` | Blender models |

## Change the art
    .tools/blender/bin/python art/characters.py   # or reef.py, buildings.py, extras.py, treasures.py
    node art/pack.mjs                             # compress into public/models

## Check it
    node test/phone.mjs      # iPhone browser bars and the new-version notice; no dev server needed
    npm test                 # rules, pacing, database, setup and accounts; no dev server needed
    node test/cards.mjs      # screenshots of the title, cards, letters and tricks on phone and desktop
    node test/places.mjs     # later chapters, stall, boat, guests, optional adverts (dev server running)
    node test/economy.mjs    # simulates the whole game and prints pacing (PACE=30 for a slower player)
    node test/play.mjs       # plays the opening with real input (dev server must be running)
    node test/life.mjs       # neighbours, sleep, paint, journal, photo mode
    node test/new.mjs        # tricks, favours, letters, moving the tree, the orange, landmark scenes
    node test/visits.mjs carousel bath_house bakery library   # neighbours using each place
    node test/music.mjs      # every tune stays in harmony, and they vary
    node test/feed.mjs       # Puffy always reaches his food
    node test/sound.mjs      # iPhone sound rules
    node test/perf.mjs       # frame cost at iPhone resolution
