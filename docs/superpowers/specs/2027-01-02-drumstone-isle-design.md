# Drumstone Isle: new map region (v30)

Status: approved by the game's author on 2027-01-02.

## Intent
A new region after the last boss: a monkey island with an old ruin. One run & gun level, one three-phase boss, new music, one new gun.
It must feel like part of the same game, run well on phones, work in co-op and keep every old save.

Not wanted: anything copied from another game, a second map screen, changes to old levels, bosses, prices or timings.

## Approaches looked at
1. **Extend the current map, run-level and boss systems (picked).** Saves, co-op and the map code keep working; only new data and new classes.
2. A separate second map screen: cleaner picture, but new walking, saving and co-op code.
3. Only add the boss next to Sunken Bay: cheap, but no region and no run level.

## Map
- The sea grows to the east. Old node positions do not change.
- Sunken Bay (`b5`) -> stone bridge -> beach -> **Ruin Rumble** (`run4`) -> temple gate -> **Drumstone Temple** (`b6`).
- The bridge rises once Mawrick (`b5`) is beaten, also for saves that beat him before v30. The gate opens once `run4` is cleared.
- Before that the isle lies in mist.

## Ruin Rumble (`run4`)
- Shoot a **stone drum** and its steps rise out of the pit, hold for a few seconds, shake, then sink. A drum can be hit again at any time.
- New foes: coconut-throwing monkey, dart-spitting stone statue, rolling boulder (can't be shot).
- 5 hidden coins (`runCoins4`).

## General Mossjaw (`b6`, stage 6)
A giant, moss-covered ape with half a stone mask and crossed ammo belts. HP 1.3 x the mode's boss HP. KO text "TEMPLE TOPPLED!".

**Stone pillars**: two pillars give cover from bullets. They crack with every bullet and break at once under a bomb or grenade; they rise again after a while. Every move can be dodged without them. Hero shots pass through.

| Phase | Move | How he tells it | What to do |
|---|---|---|---|
| 1 | Low rifle burst | kneels, barrel by the floor, low cocking sound | jump |
| 1 | High rifle burst | stands tall, gun level, high cocking sound | stay down |
| 1, 3 | Grenades (some golden) | bites the pin, winds his arm back, "ting" | leave the landing spot / parry |
| 2 | Bomb swing | hangs on a vine, lit fuse hisses | stand between the blasts |
| 2 | Ground pound | drops, beats his chest, drum roll | jump the rock waves |
| 2 | Slanted rifle bursts | hangs by one hand, barrel follows you, click-clack | move or take cover |
| 3 | Gatling | barrels spin up and glow, rising whine | read low / high blocks, or take cover |
| 3 | Floor bombs | raises a detonator, floor tiles glow, beeps speed up | stand on a dark tile |
| 3 | Overheat | gun smokes, he pants, steam hiss | free hits |
| 2, Hard | Grenade Rain | throws a whole belt up | dodge, then slanted bursts |
| 3, Hard | Firestorm | gatling and detonator together | dodge both |

Hard moves use the same "every 3rd turn from phase 2, does not use up a turn" rule as the other bosses.

## Rewards
- 5 coins in the run level, 3 coins for the first win over the boss.
- **Coco Popper**, a new gun that only this boss gives: lobs a coconut that pops and hits everything nearby. Not in the shop, not on the prize wheel. A co-op guest who is in the winning fight gets it too.

## Music
Two new tracks composed for this game and rendered to MP3: `music/ruin-rumble.mp3` (marimba and hand drums, 128 BPM) and `music/temple-topple.mp3` (war drums, bass, brass, 150 BPM, faster each phase). They are only downloaded once the isle is open.

## Constraints
All hard rules in `CLAUDE.md`: original work, phones first, whole screen is play area, save keys kept, `TELLS`, `bossKeys` sync, `g.zone` / `g.zoneC` for direct hits, guest judges its own hits.
