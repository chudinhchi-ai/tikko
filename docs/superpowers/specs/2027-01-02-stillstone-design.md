# Old Stillstone: second boss of Drumstone Isle (v31)

Asked for by the game's author on 2027-01-02. Their choices: in the last phase heroes hop on floating pieces of the broken
floor and a fall costs 1 HP; the boss opens right after Ruin Rumble (a fork: this one or General Mossjaw first); the prize is the usual 3 coins.

## Idea
A huge ancient statue stands in the MIDDLE of the court and fights with its two hands, one on each side. Phases 1 and 2 show nothing but
stone. In phase 3 it smashes the floor, the stone shell bursts and shows a robot, driven by a mad monkey scientist, Professor Peelwick.
Level `b7`, stage 7, HP 1.3 x the mode's boss HP (like Mossjaw).

| Phase | Move | How it tells | What to do |
|---|---|---|---|
| 1 | Palm slam | hand hangs over you, fingers spread, shadow shrinks | step aside, jump the rock wave |
| 1 | Stone faces | head tips back, jaw opens, breathes in | dodge, parry the golden ones |
| 1, 2 | Sweep low / high | fingers brush the floor (deep grind) / hand flat like a spear (thin whistle) | jump / stay down |
| 1, 2 | Clap | both hands open wide round you and shiver | jump over as they meet |
| 2 | Double fists | both fists go up and shake, drum roll | jump the rock waves |
| 2 | Boulder flick | a finger bends behind a boulder, the hand turns to you | move |
| 2 | Digging fingers | both hands sink into the ground, the floor bulges | stand between the bulges |
| 2, Hard | Cross sweep | one hand low and one high, from both sides | jump, then stay down |
| 3 | Rocket fist | fist pulls back, wrist fires up, lines up with you | jump over |
| 3 | Floor smash | hand over your stone | hop to another stone |
| 3 | Banana mortar | chest hatch opens, the Professor pulls a lever | dodge, parry the golden ones |
| 3 | Lightning | sparks between the hands, some stones glow | stand on a dark stone |
| 3, Hard | Overdrive | lightning and rocket fist together | both |

Floating stones: six; each bobs, sinks while stood on, shakes, falls, and comes back after about 3 seconds.

## Animation
Arms are chains of stone blocks on a springy curve, so they whip and settle. Hands have four jointed fingers and a thumb that lag behind the
motion, squash on impact, and wind up before every blow. Body leans with the hands, the head follows the hero.

## Constraints
All hard rules in `CLAUDE.md`. Stones live in boss fields (`q0..q5`, `ct`) so co-op syncs them; direct hits go through `g.zone`/`g.zoneC`.
