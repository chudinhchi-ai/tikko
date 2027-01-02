# CLAUDE.md: notes for working on Tikko and the Harvest Grudge

An original mobile boss-fight game in **one file**, `index.html` (HTML5 Canvas plus vanilla JS, no build step, no image files).
The game world is 1280x720 and is scaled to fit the screen. It is made for phones in landscape and also works with a keyboard.

- Live game: https://chudinhchi-ai.github.io/tikko/. GitHub Pages serves the `main` branch.
- Co-op relay server: https://tikko-coop.onrender.com. The code is in `server/` and Render deploys it with `render.yaml`.
- The same page is also published as a public claude.ai artifact called "Tikko and the Harvest Grudge" (slug `c1cfd57f-8653-46f2-8096-7f0d3de65199`).

## Hard rules

1. **Everything stays original.** Never recreate Cuphead or any other existing game: no characters, art, music, levels, moves or overall look.
   The game is "a cartoon run-and-gun boss game" in genre only. A redesign is a chance to move even further from that look.
2. **The redesign changes the look, not the game.** Keep:
   - boss attacks, phases, HP and timings
   - hitboxes (`hitTest`) and level order
   - map unlocks (the third item of a `MAPE` road locks it until that level is cleared)
   - shop stock, prices and the rest of the economy
   - co-op behaviour
3. **Saves must keep working.** Do not rename the keys in `this.save`:
   `coins, own, charm, items, bring, clear, paid, runCoins* (runCoins, runCoins2, runCoins3, runCoins4), mapCoin, mx, my, allDone, fairBest`.
   Do not rename the localStorage keys either: `tikko-save`, `tikko-best`, `tikko-settings`, `tikko-autoq`.
   If the map is redrawn with new node positions, a saved `mx/my` that is no longer walkable is already reset to the cottage by `toMap()`.
4. **Co-op sync depends on field names.** These lists are sent over the network, so their names and order must stay in step between host and guest:
   - `PK` (player fields)
   - `bossKeys()`, which reads every non-object field of a boss's `reset()`
   - the enemy-shot snapshot `[kind,x,y,r,ang,golden,tel,tel0,st,vx,vy,…]`

   New visual-only state should live in fields that start with `_` or are set outside `reset()`. That way it is not synced.
   Hits on a guest hero are judged on the **guest's** phone (`guestJudge`), against the world as that screen shows it, and reported to P1 in the guest's input (`N.rep` → `takeReport`).
   P1's phone never hurts a guest hero itself (`Player.hurt` returns early for `_remote` heroes; pits are the one exception).
   So a new boss attack that touches heroes directly must go through `g.zone(...)` / `g.zoneC(...)`, not `Q.hurt(g)`; shots in `eb` and run foes are already covered.
   Both phones must run the same version: bump the cache in `sw.js` on every release.
5. **Phones first.** Draw anything static once into an off-screen canvas with `layer(w, h, k, fn)` (see `buildBG`, `buildSea`, `buildFair`, `buildMap`) and blit it each frame.
   Avoid allocating objects per frame. Auto graphics quality lowers the canvas resolution when the game runs under ~50 FPS (`perfTick`).
6. **The whole screen is play area.** On screens longer (or squarer) than 16:9, `EXL/EXR/EYT/EYB` say how far the screen reaches past the 1280x720 world.
   - Right after a level's backdrop is drawn, `edgeFill()` mirrors its edge strips out to the screen edge. Everything drawn after that (heroes, bosses, shots, effects) covers the whole screen.
   - Heroes may walk into the bars: `g.ax` (from `ownArena()`, inside the notch area). In co-op P1 takes the narrowest of all phones and sends it to guests as `s.ax`.
   - Full-screen tints use `fillAll()`, not `fillRect(0, 0, W, H)`. Clips use the wide rect. Shots are dropped only `XM` past the 16:9 area.

7. **Bosses show their moves through animation, not signs.** A boss stage listed in `TELLS` (all seven bosses; a new boss must join it) draws each wind-up in its own body and scenery, and plays its own sound. Its "!" sign, red screen frame and red lanes (`drawWarn`) show only when the player turns Extra warnings on (`settings.warn`, in the Pause menu).
   - The wind-up's progress 0..1 is `1 - B.t / B.t0`. `t0` is in the boss's `reset()`, so guests get it too.
   - Keep each wind-up as long as before: change how a move is told, not its timing.
   - To move another boss over, add its stage to `TELLS` and draw its wind-ups.

## Where things are in `index.html`

Search for these names rather than trusting line numbers.

| Part | What to search for |
|---|---|
| Palette, font, sizes | `const C = {` (ink outline colour, plum, pumpkin…), `FONT`, `W, H, GY` (GY = ground line 612) |
| Drawing helpers | `blob` (wobbly "boiling" outline shape), `fs` (fill + ink stroke), `circ`, `rr`, `txt`, `hose`, `limb`, `orb`, `puff`, `ring` |
| Game data | `WEAPONS`, `SHOP`, `SPECIALS`, `DIFF`, `RUN`/`RUN2`/`RUN3`/`RUN4` (run levels), `LEVELS`/`STAGE`/`RUNS`/`COINKEY` (the one list of levels: add a new level here), `WARN` (attack warning bands) |
| World map data | `MAPW/MAPH`, `MAPN` (node positions), `MAPE` (roads + locks), `SPOTS` (what each place is), `RIVER` |
| Hero | `class Player`: `update` (physics) and `drawBody`/`draw` (looks) |
| Bosses | `class Boss` (Lord Gourdon, pumpkin), `Boss2` (Baron Strawbones, scarecrow), `Boss3` (Old Whirlwick, windmill), `Boss4` (Farmer Gloam, ghost farmer with keyframe poses `GPOSE`/`gloamPaint`), `Boss5` (Mawrick the Deep, whale; `whalePaint`, `drawHeart`), `Boss6` (General Mossjaw, stone-masked ape; `pose`, `paint`, `drawPillars`), `Boss7` (Old Stillstone, a statue in the middle of the court that turns out to be Professor Peelwick's robot; `handPose`, `feel`, `arm`, `hand7`, `drawSlabs`, `peelwick`). Each has `update` (logic) and `draw…` methods (looks). |
| Backgrounds | `buildBG` (bosses 1–4 and run levels), `buildSea` (boss 5), `buildJungle` (`run4`), `buildTemple` (boss 6), `buildStill` (boss 7, also the statue's and robot's body parts), `buildFair` (mini-game), `buildMap` (static map), plus live parts in `drawBossWorld`, `drawRunWorld`, `drawSkyWorld`, `drawJungleWorld`, `drawTemple`, `drawStill`, `drawSea`, `drawMini`, `drawMap` (and `drawHollow`, `drawSkyport`, `drawDock`, `drawFair`, `drawBridge`) |
| Shots and enemies | `drawBullet` (hero shots), `drawEnemy` / `drawSeaThing` (boss shots), `drawEnt` (run-level foes) |
| UI | `drawHUD`, `drawWeaponCard`, `drawUI`, `drawMapUI`, `drawShop`, `drawEquip`, `drawTitle`, `drawSetup`, `drawPause`, `drawWin`, `drawLose`, `drawCoop`, `panel`, `button`, `Input.draw` (touch buttons) |
| Music | `Sound.music` (the small synth swing loop used everywhere) and `TRACKS` / `class Track` / `playMusic` (recorded themes in `music/`, one per level key; Lord Gourdon uses `music/ballroom-brawl.mp3`, written by the game's author) `music/ruin-rumble.mp3`, `music/temple-topple.mp3` and `music/clockwork-colossus.mp3` were made for this game by the scripts in `tools/music/`; `isle: true` tracks are only fetched once the isle is open. |
| Effects | `drawSuper`/`drawSuperBanner` (5-card SUPER cinematic), `drawParryFx`, `drawWarn`, `drawFilm` (grain), `drawLeaves` |
| Flow | `Game.start(level)`, `toMap`, `onWin`, `update`, `render` |
| Mini-game | `startMini`, `updMini`, `drawMini`, `updWheel`, `miniPrize` (Fruit Fair + prize wheel) |
| Co-op | `class Net`, `ServerRoom`, `LanRoom`, `hostTick`, `guestTick`, `guestLerp`, `guestApply` |

Levels in play order:
1. Orchard Dash (`run`)
2. Lord Gourdon (`b1`). Beating him fixes the bridge.
3. Farmer Gloam (`b4`), Baron Strawbones (`b2`) and Cornfield Chase (`run2`), across the bridge
4. Old Whirlwick (`b3`). Cornfield Chase opens the mill gate.
5. Cloudhop Heights (`run3`), after Whirlwick
6. Mawrick the Deep (`b5`), after Gloam. Beating him raises the stone bridge to Drumstone Isle.
7. Ruin Rumble (`run4`), on the isle. Clearing it opens the temple gate (`tg`) and clears the vines off the south path, so the next two can be played in any order.
8. General Mossjaw (`b6`). The first win gives the Coco Popper (`save.own.coco`).
9. Old Stillstone (`b7`). Coins only.

The Fruit Fair mini-game (`level 'mini'`) is always open.

Drumstone Isle notes:
- Stone steps are platforms of kind `'d'` in `run.cl` (`st` 1 up, 2 sunk, 3 rising, 4 sinking). Shooting a drum calls `wakeDrum`; `stepClouds` moves them, and the cloud sync sends `st` to guests.
- The temple's two pillars live in the boss (`p1/p2` HP, `r1/r2` how far risen, `h1/h2` hit flash), so `bossKeys()` syncs them. `blocked()` stops shots, and `guestJudge` uses it too.
- Old Stillstone stands in the middle: `wide` is true, the body never hurts, only hands (`lx,ly,rx,ry`) and skills do. `hand` says which hand acts (0 left, 1 right).
- In his phase 3 `pit` is true and there is no floor: `floorAt` asks `Boss7.floorAt`, which knows only the six floating stones. `q0..q5` are the stones (0..1 sinking under a hero, 1..2 falling and coming back), `ct` is their clock. Both are synced, and a guest's phone keeps them moving between snapshots (`slabs(..., false)`). `pits()` takes the 1 HP for a fall. Code that assumes ground at `GY` in boss mode must check `boss.pit`.
- A boss can list extra fields in `glide` (Boss7: the hands): guests move them smoothly between snapshots, like `cx/cy`.
- Boss7's springs (`this._v`) are looks only. Set poses in `handPose`, never move `lx..ry` from drawing code.
- A gun with `gift` in `WEAPONS` is never in the shop or on the prize wheel: only that boss gives it.

## Testing

- Serve the folder with `python3 -m http.server 8765` and open `http://localhost:8765/index.html`.
- For co-op, run `cd server && npm install && node server.js` (port 8080) and open the page with `?server=ws://localhost:8080`.
  One page hosts with `tikkoGame.net.srvOpen('host', code)`. The other sets `state = 'coop'` and calls `srvOpen('guest', code)`.
- Drive the game with Playwright (`require('playwright')`). The game object is `window.tikkoGame`. Useful calls:
  - `g.toMap()`, `g.start('b5')`, `g.start('mini')`
  - set `g.player.I` to a fake input object `{mx, ay, lock, jumpHeld, shoot, q:{}, take(k)}`
  - make the hero immune with `g.player.hurt = function () { this.inv = 1; }`
  - jump to a later phase with `B.hp = B.max * 0.65; B.damage(10, g)`
- Top-level `const`s (`MAPN`, `WEAPONS`, `WHEEL`…) are **not** visible from `page.evaluate`. Use literal values in tests.
- `index.html` line 38 is one huge minified library line. Exclude it from greps (`grep -v "^38:"`).
- Before any release:
  - run `node --check` on each extracted `<script>`
  - play every boss through all 3 phases, the 4 run levels and the mini-game, watching for `pageerror`
  - check the map, a co-op host+guest session, and a phone viewport (for example `devices['Pixel 7 landscape']`)
  - after visual changes, compare render time per frame against the old version

## Release steps

1. Bump `CACHE` in `sw.js` (`'tikko-vNN'`). Without this, phones keep the old version.
2. Commit and push. Pushing to `main` updates GitHub Pages within about a minute.
   Check the build: `gh api repos/chudinhchi-ai/tikko/actions/runs --jq '.workflow_runs[0] | {status, conclusion}'`.
3. Republish the claude.ai artifact from `index.html` if you have access to it (shared publicly, so pass its read mode and title).
4. Zip for offline sharing: `index.html manifest.json icon-192.png icon-512.png sw.js music/ render.yaml server/server.js server/package.json server/package-lock.json`.
   When republishing the artifact, send the `music/` files too.

## Redesign branch

The graphics redesign happens on the `redesign` branch so the live game on `main` keeps working.
Merge it into `main` only when everything is redrawn and tested. Preview work in progress locally, or as a separate private artifact.

Suggested order:
1. Style mock-ups to choose from
2. Style guide: palette, outline, font, UI kit
3. UI screens
4. World map (new layout, same nodes, roads and locks)
5. Level backgrounds
6. Hero, bosses and shots (keep hitboxes)
7. Phone and co-op testing

A good first step is to collect all drawing code behind clear functions, so the game logic is untouched while the look changes.
