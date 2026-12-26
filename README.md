# The Twentieth Face

A story for one player and one die. Talk, trick, sneak or fight your way through, or type your own idea. The dice decide, and the world remembers.

**Play it:** https://mchoi95.github.io/the-twentieth-face/

Works in an up-to-date Safari or Chrome, on a phone held upright or on a laptop. Turn the sound on. Your place is saved in the browser you play in.

*Where it is now: the opening scene (about eight minutes). It is a test of the look, the sound and the dice, not the finished adventure.*

## Please don't read the code before you play

The story is written out in `src/story`. Playing first is much better.

## Changing it

You need [Node](https://nodejs.org). Then:

```bash
npm install
```

```bash
npm run dev
```

and open http://localhost:8130. `npm run publish-game` puts the current version online.

| Folder | What's in it |
| --- | --- |
| `src/story` | every line, choice and rule of the adventure |
| `src/game` | the places, the poses, the camera angles |
| `src/engine` | light, dice, sound, typed ideas |
| `assets-src` | the programs that sculpt the figures, play the orchestra and speak the lines |
| `public/assets` | what those programs made |
| `tools` | building, publishing, and the robot that plays the game to test it |

Nothing paid and no AI service runs while you play. See [CREDITS.md](CREDITS.md) and the honest log, [EASY_VS_HARD.md](EASY_VS_HARD.md).
