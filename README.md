# The Twentieth Face

A story for one player and one die. Talk, trick, sneak or fight your way through, or type your own idea. The dice decide, and the world remembers.

**Play it:** https://mchoi95.github.io/the-twentieth-face/

**Trailer (no spoilers):** https://mchoi95.github.io/the-twentieth-face/trailer.mp4

One complete adventure in six chapters, with seven endings. About an hour and a half, by estimate. You don't need to know any rules.

- Works in an up-to-date Safari or Chrome, on a phone held upright or on a laptop.
- Turn the sound on. Every line is spoken, and every line is also written down.
- Your place is saved in the browser you play in. You can go back to the start of any chapter you've reached.
- Two small bars in the top corner pause everything: the story, the voices, the music, even a die in the air. The game also pauses by itself when you leave it. Sound, text size and a switch for no shaking or flashes are in there too.
- To carry on somewhere else, pause and choose **Play on another device**. Your game becomes a link, or a square for a camera to scan. There is no account, and nothing is uploaded.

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
| `tools` | building, publishing, filming, and the robot that plays the game to test it |

If you change a spoken line, its voice has to be made again: see the note at the top of `assets-src/voice/build_voice.py`.

Nothing paid and no AI service runs while you play. This is a fan-made story, not an official Dungeons & Dragons product. See [CREDITS.md](CREDITS.md) and the honest log, [EASY_VS_HARD.md](EASY_VS_HARD.md).
