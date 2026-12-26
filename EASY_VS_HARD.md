# Easy vs hard: an honest log

Kept as the work goes. No spoilers. Last updated for the opening scene.

## Numbers I have not verified

| Claim | What I actually know |
| --- | --- |
| It runs smoothly on your phone | **Not tested on any phone.** I only have a slow software renderer. The game lowers its own picture quality if it runs slowly, but I have not seen that happen on real hardware. |
| The scene takes about 8 minutes | A robot listened to every line to the end and took 3 seconds per choice: 51 games, 5.5 to 11.3 minutes, usually 8 to 8.5. **No person has been timed.** |
| The fight is fair | In the same robot games the player was knocked out in 12 of 46 fights, and fights lasted 1 to 8 rounds. The robot chooses at random. That says nothing about how it *feels*. |
| The full adventure will be about 2 hours | A plan, not a measurement. |
| The names are original | One web search for the monster's name and the title found nothing. That is not a trademark search. |

## Easy

- **A fair die.** The number comes from the browser's secure random source. 200,000 test rolls came out even.
- **Saving.** One small note in the browser after each scene.
- **Making failure interesting.** This was writing, not code. Every bad roll has its own outcome.

## Hard

- **A die that feels physical *and* is fair.** I work out the whole tumble first, then label the faces so that the already chosen number lands on top. Because the ending is known, time can slow at the last tip.
- **"Try anything", without AI.** The box looks for words it knows. It handles many ideas and gives a decent answer to the rest, but it does not understand you. "Don't hit him" reads as "hit him".
- **Light, as a drawing style.** Lines have to stay the same thickness on screen at any distance, or they shimmer.
- **Judging things I can't sense.** I cannot hear. A speech recogniser transcribed every spoken line: 236 of 299 came back word for word, most of the rest differed in spelling or invented names, and it caught "Shh" being read out as letters. It cannot tell me whether a voice is *good*.
- **Seeing one broken pixel.** One bad sum in the lighting code spread into a black smudge. After the fix, 160 test frames had none.
- **Taps going missing.** After you drag to throw the die, a test phone browser swallowed the next tap. The game now acts when your finger lifts.

## Where the rules are simpler than real D&D

- A 20 always succeeds and a 1 always fails, on every roll. In the real rules that is only for attacks and death saves.
- You roll to dodge. At a real table, the monster rolls to hit you.
- The "spark" is a simplified Heroic Inspiration. Here you see whether you failed before you spend it.
- Typing your own idea always gives you two dice (advantage). A real Dungeon Master would decide.
- Damage is rolled for you.
- Running out of life never ends the story. In real D&D, characters can die.

## What I would not trust in a real product

- **Saves live in one browser.** Clear its data, change phone, or use a private window, and they are gone.
- **Testing by robot.** It finds crashes and dead ends. It does not find boredom or confusion.
- **Computer-made voices.** Clear, but they are not actors.
- **Accessibility.** There is a text size control, captions for every line, keyboard play and a "no shaking or flashes" switch. Nobody who relies on those things has tried them.
- **The legal side.** The required credit is included word for word, as copied from other published works because the official page was blocked from here. Nobody qualified has reviewed it.
- **Browsers.** Tested only in Chromium. Safari on an iPhone is the one that matters most, and I have not run it.
