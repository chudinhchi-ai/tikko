# Drumstone Isle Implementation Plan

> Carried out in one session by the author of the plan, task by task.

**Goal:** Add Drumstone Isle (map region, run level `run4`, boss `b6`, gun, two music tracks) and release it as v30.

**Architecture:** New data and classes plug into the existing systems in `index.html`: `MAPN/MAPE/SPOTS`, `RUNS`, `class Boss6 extends Boss`, `updEnemies`, `TRACKS`. Backgrounds are built on first use, like `buildSea`.

**Tech Stack:** HTML5 Canvas, vanilla JS, Playwright for checks, Python + NumPy + ffmpeg (outside the repo) to render the music.

**Spec:** `docs/superpowers/specs/2027-01-02-drumstone-isle-design.md`

## Global Constraints
- Old levels, bosses, prices, timings and save keys do not change. New save key: `runCoins4` only (plus `own.coco`, `clear.run4`, `clear.b6`, `paid.b6`).
- New boss state that the guest needs goes in `reset()`; drawing-only state starts with `_`.
- Every wind-up is told by animation and its own sound; "!" and red lanes only with Extra warnings on.
- Cache name for this release: `tikko-v30`.

## Review Focus
1. Save from v29 with `b5` cleared and `allDone: true`: bridge is up at once, coins array exists, nothing resets.
2. Steps sink under a hero: the hero falls, loses 1 HP and comes back to solid ground, never to a step.
3. Guest behind a pillar: a bullet P1's phone already stopped must not hit the guest.
4. Wide phone: the strip left of the 16:9 area is not a free safe spot from floor bombs.
5. Prize wheel with every shop gun owned: it must not hand out Coco Popper.

## Tasks
- [ ] 1. Shared lists: `LEVELS`, `STAGE` used by `start`, `guestSetup`, `guestApply`, `toMap`, title. Check: old levels still start, guest accepts `run4`/`b6`.
- [ ] 2. Map: `MAPW`, nodes `ib, run4, tg, b6`, roads with locks `b5` and `run4`, `SPOTS`, static isle in `buildMap`, live parts in `drawIsle`. Check: walkable only after the right level; screenshots locked/open.
- [ ] 3. `RUN4`: platform kind `'d'` (st 1 up, 2 sunk, 3 rising, 4 sinking), entities `drum, monk, totem, rock`, shots `coconut, dart`, `buildJungle`, `drawJungleWorld`. Check: a scripted player finishes the level; co-op guest sees steps rise and sink.
- [ ] 4. `Boss6`: states from the spec, pillars (`cover`, `chip`, `smash`), shots `slug, gren, bomb, boom, tile, rwave`, `buildTemple`, `WARN[6]`, `TELLS[6]`, sounds. Check: all states reached in all modes without `pageerror`; each move dodged by a scripted hero.
- [ ] 5. Coco Popper: `WEAPONS[6]`, `fireWeapon`, `updBullets`, drawing, gift in `onWin` and for guests. Check: granted once, never in shop or wheel.
- [ ] 6. Music: two tracks, `TRACKS`, loaded only when the isle is open, `playMusic` also for run levels. Check: loudness close to `ballroom-brawl.mp3`, loop points on the beat.
- [ ] 7. Texts: toasts, win/lose, tips, `CLAUDE.md`, `README.md`.
- [ ] 8. Full test pass from `CLAUDE.md`, `CACHE` bump, push to `main` and `redesign`, check Pages, republish the artifact.
