# Easy vs hard: an honest log

Kept as the work went. No spoilers. Last updated for the whole adventure.

## Numbers I have not verified

| Claim | What I actually know |
| --- | --- |
| It takes about an hour and a half | **Nobody has been timed.** It is an estimate from robot games: the real length of every spoken line, plus 6 seconds a choice and 9 seconds a roll. A robot that looked into everything took 85 to 88 minutes. One that wandered at random took 65 to 76. If you read faster than the voices speak, it is shorter. |
| It is a two-hour adventure | **It is not, by that estimate.** Two hours was the brief. I stopped at about an hour and a half because the next thing to add would have been padding. |
| It runs smoothly on your phone | **Not tested on any phone.** I only have a slow software renderer. The game lowers its own picture quality if it runs slowly, but I have not seen that happen on real hardware. The heaviest places draw about two million triangles, which I believe a recent phone can manage. |
| The fights are fair | Robots choosing at random: in the first fight the player was knocked out in 14 of 32 games, and in the big night fight in 4 of 24. A knock-out leads to a different scene, never to a game over. That says nothing about how it *feels*. |
| Bad luck never spoils it | Two robot games were rigged so that almost every roll failed. Both reached a proper ending. That proves it cannot get stuck, not that it is fun. |
| Every voice line is clear | A speech recogniser listened to every line. About three in four came back word for word, and most of the rest were very short or differed only in spelling. One deep voice was hard to follow, so I remixed it, and its unclear lines fell from 24 to 4 out of 82. This cannot tell me whether a voice is *good*. |
| How much it downloads | The whole thing is about 85 MB, mostly voices. It arrives in pieces as you play. On the live site, 2.3 MB came before the title appeared and about 7 MB in the first few minutes. I have not measured a whole game, or tried a slow phone connection. |
| The names are original | A few web searches found nothing that clashed. That is not a trademark search. |

## Easy

- **A fair die.** The number comes from the browser's secure random source. 200,000 test rolls came out even.
- **Saving.** One small note in the browser after each scene. A robot quit and came back 14 times in one game, and still reached the end.
- **Moving a game without a server.** A whole game squeezes into a link of about 900 characters halfway through.
- **Publishing.** It is a folder of files. There is no server, no account and nothing to pay for.
- **Remembering what you did.** The game keeps a short list of facts, and later scenes look at it. The hard part is writing something worth remembering.

## Hard

- **A die that feels physical *and* is fair.** I work out the whole tumble first, then label the faces so that the already chosen number lands on top. Because the ending is known, time can slow at the last tip.
- **"Try anything", without AI.** The box looks for words it knows. It handles many ideas and gives a decent answer to the rest, but it does not understand you. "Don't hit him" reads as "hit him".
- **Making failure as good as success.** Every failed roll needed its own outcome, and every outcome had to make sense three chapters later. That was most of the writing.
- **Cold streaks.** Failing once is a story. Failing nine times running is a chore. In the big night fight, two misses now earn you a second die, and after a third a friend steps in.
- **Judging things I can't sense.** I cannot hear, so I cannot tell you whether a voice is *good*, or whether the music moves you. I checked loudness, timing and clear speech with tools. You were the only real ear on this project.
- **Light, as a drawing style.** Lines have to stay the same thickness on screen at any distance, or they shimmer.
- **Seeing one broken pixel.** One bad sum in the lighting code spread into a black smudge.
- **Sound after you leave and come back.** The first real player found this one: switch to another app, return, and the game was silent. My robots never left the game, so they never noticed. Phones can refuse to resume sound, or claim that it is playing when it is not. The game now rebuilds its sound at your first tap after you return. I tested that by imitating those failures, **not on a real iPhone**.
- **A pause that really pauses.** Opening the settings used to leave the story talking behind them. Now every timer, voice, animation and die stops on the spot, and starts again from there.
- **Taps going missing.** After you drag to throw the die, a test phone browser swallowed the next tap. The game now acts when your finger lifts.
- **Continuity.** Reading whole games from end to end found things no test would: a number of years that didn't add up, a wedding cake nobody could see, an enemy who left without saying so.

## Where the rules are simpler than real D&D

- A 20 always succeeds and a 1 always fails, on every roll. In the real rules that is only for attacks and death saves.
- You roll to dodge. At a real table, the monster rolls to hit you.
- The "spark" is a simplified Heroic Inspiration. Here you see whether you failed before you spend it.
- Typing your own idea always gives you two dice (advantage). A real Dungeon Master would decide.
- Some enemies do a fixed amount of damage and never roll. That is part of the story, not a D&D rule.
- Damage is rolled for you, and there is no list of spells, classes or equipment.
- A bad roll never just ends the story. In real D&D, characters can die for good. Here, friends can.

## What I would not trust in a real product

- **Saves live in one browser.** Clear its data or use a private window, and they are gone. Safari can also delete them by itself if you don't open the game for about a week. You can carry a game to another device, or keep a copy, with a link. That is a **copy, not a sync**: two devices do not keep up with each other. Real syncing would need accounts and a server.
- **The save link is not secret or sealed.** Anybody who has it can open your game, and somebody clever could edit it to cheat. The game throws away anything in a link that looks odd. The camera square was read back by a program, **not by a real phone's camera**.
- **Testing by robot.** It finds crashes and dead ends. It does not find boredom or confusion. I read the robots' games as a beginner would, but I wrote them, so I am not one. Watch one person play before you trust it.
- **Browsers.** Tested only in Chromium. Safari on an iPhone is the one that matters most, and I have not run it.
- **Computer-made voices.** Clear, but they are not actors.
- **Accessibility.** There is a text size control, captions for every line, keyboard play and a "no shaking or flashes" switch. Nobody who relies on those things has tried them.
- **The legal side.** The required credit is included word for word, as copied from other published works because the official page was blocked from here. Nobody qualified has reviewed it.
- **The code.** It was written fast, by one author, for one story. It has robot players but no proper unit tests, and a second story would need parts of it rebuilt.
