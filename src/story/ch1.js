// Chapter one: the bottom of the bridge. Spoken lines are tagged n (the teller) or h (the skerrick) so the voice builder can find them.
const n = (s) => ({ who: 'n', text: s[0] }), h = (s) => ({ who: 'h', text: s[0] });
export const cast = { h: 'Herelies' };
export const beats = {
  // ------------------------------------------------------------------ dying
  async dying(g) {
    const { S } = g; g.black(1); g.music('dying'); await g.wait(1.4);
    await g.say(n`There you are.`, n`Don’t try to move. You fell a very long way.`, n`I’ll be honest with you, because somebody should. You’re dying.`, n`It’s all right. A lot of good stories start worse.`);
    g.dieShow({ away: 1, edge: 5.4 });
    await g.say(n`Here. This is yours.`, n`Twenty sides. When nobody can say what happens next, not even me, you roll it. High is good.`, n`So. Do you keep breathing? Let’s find out together.`);
    await g.rollAway(1); S.first = 1; await g.wait(.7);
    await g.say(n`Ah. It’s gone off the edge. Hold on, I can see it.`); await g.wait(2.1);
    await g.say(n`Eleven.`); await g.wait(.5);
    await g.say(n`Eleven will do. Breathe.`); return 'wake';
  },
  // ------------------------------------------------------------------ waking up
  async wake(g) {
    const { W } = g; g.set('lying'); g.shot('sky', 0); g.dieHide(); g.sfx('gasp'); g.black(0, .5); g.music('title'); await g.wait(1.1); await g.title(); g.shot('boots', 3.2); await g.wait(1.6); g.music('camp', 2);
    await g.say(n`This is the bottom of a bridge. A minute ago you were at the top of it.`, n`There was a battle on it. Then there wasn’t a bridge.`);
    W.act('tug'); await g.say(n`Something is pulling at your foot.`, n`It’s a skerrick. Knee-high, mostly ears. They come out after a battle and tidy up the dead, and they are very thorough.`, n`He’s already wearing one of your boots. He’s come back for the other.`, n`He hasn’t noticed that you’re alive.`, n`What do you do?`); return 'boot';
  },
  async boot(g) {
    const { S, W } = g; g.set('lying'); g.shot('boots', 2); W.act('tug'); g.music('camp');
    const c = await g.choose([
      { id: 'bold', t: 'Grab him.', tag: 'Strength' },
      { id: 'quiet', t: 'Lie still. Steal it back when he blinks.', tag: 'Quick hands' },
      { id: 'strange', t: 'Speak, in the voice of the dead.', tag: 'Trickery' },
      { id: 'warm', t: '“Excuse me. That’s my boot.”', tag: 'Charm' }], { type: BOOT_IDEAS, scene: 'boot' });
    const kind = c.kind || c.id; S.kind = kind; S.did.push(['boot', c.said || c.t]); const T = TYPES[kind];
    if (c.typed) await g.say(c.typed === 'odd' ? n`Well. Nobody has ever tried that.` : n`Oh, I like that. I didn’t see that coming.`, n`You thought of it yourself, so take two dice, and keep whichever is better.`);
    else await g.say(n`That might work. It might not. That’s what the die is for.`);
    await g.say(n`You need twelve or more.`, { bold: n`And since grabbing was your first idea, you must be the bold sort. Add three.`, quiet: n`And since patience was your first idea, you must be the quiet sort. Add three.`, strange: n`And since that was your first idea, you must be the strange sort. Add three.`, warm: n`And since manners were your first idea, you must be the warm sort. Add three.` }[kind]);
    const r = await g.roll({ what: c.said || c.t, need: 12, add: 3, why: T.why, two: !!c.typed }); const res = c.out || BOOT[c.id] || BOOT.odd; S.boot = r.grade; W.act(r.ok ? 'startled' : 'smug');
    g.shot(r.ok ? 'bootsClose' : 'boots', 1.4); await g.say(...res[r.grade] || res[r.ok ? 'good' : 'bad']);
    if (r.grade === 'awful') { S.like += 1; await g.spark(n`That was a one. The worst roll there is, and I enjoyed it more than most twenties. Here. Keep this spark. It buys you a second try, when you really want one.`); }
    else if (r.grade === 'great') { S.like += 2; await g.say(n`That was a twenty, by the way. The eye. It’s the best thing that can happen to anybody.`); }
    else S.like += r.ok ? 1 : 0;
    S.boots = r.ok ? 2 : 0; return 'name';
  },
  // ------------------------------------------------------------------ his name
  async name(g) {
    const { S, W } = g; g.black(1, .5); await g.wait(.6); g.set('camp'); g.shot('camp', 0); g.music('camp'); g.black(0, .8); W.act('chat');
    await g.say(n`You get up. It takes a while, and I’m proud of you.`); g.shot('him', 2.2);
    await g.say(h`You’re the first one who ever complained.`, h`I’m Herelies.`, n`He says it like this: heh, ree, leez. He is terribly proud of it.`, h`I found it on a big stone. The most beautiful letters you ever saw. And it was on the next stone, too! And the next one! Everybody must have loved him.`);
    g.shot('camp', 2.4); await g.say(n`He can’t read. You can.`, n`What do you do?`);
    const c = await g.choose([{ id: 'tell', t: 'Tell him what it really says.' }, { id: 'keep', t: '“It’s a beautiful name.”' }, { id: 'ask', t: '“Can I have my boots back?”', hide: S.boots === 2 }], { type: NAME_IDEAS, scene: 'name' });
    S.did.push(['name', c.said || c.t]); if (!S.saidNoDice) { S.saidNoDice = 1; await g.say(n`No dice for this one. Some things aren’t luck.`); }
    g.shot('him', 1.8); S.name = c.id === 'tell' ? 'told' : c.id === 'keep' ? 'kept' : 'asked';
    if (c.id === 'tell') { W.act('sad'); await g.say(n`You tell him. It says here lies, and then it says who.`, n`His ears come down, one at a time.`, h`But it didn’t say who. There wasn’t any more. The rest was all worn off.`, n`He thinks about it for so long that the fire shifts.`, h`So it’s not finished.`, h`Then it’s still mine. I’ll finish it.`); S.like += 1; W.act('chat'); }
    else if (c.id === 'keep') { W.act('proud'); await g.say(h`I know!`, n`He draws himself up. He is, for a moment, almost two feet tall.`, n`One day you may have to decide whether that was kind.`); S.like += 1; }
    else if (c.id === 'ask') { W.act('chat'); await g.say(h`We could share. One each. That’s fair. That’s what the law says.`, n`It isn’t what the law says. He gives you one boot, and it’s warm.`); S.boots = 1; }
    else await g.say(...(c.out || [h`You’re odd. I like odd. Odd ones have the best pockets.`]));
    g.remember('He will remember that.'); return 'trees';
  },
  // ------------------------------------------------------------------ the trees
  async trees(g) {
    const { S, W } = g; g.set('camp'); W.act('alert'); g.shot('him', 1.6); g.music('dread', 3); await g.say(h`Shh.`); g.shot('trees', 3.4);
    await g.say(n`The fog has come in closer. There are dead trees standing in it.`, n`A moment ago there was one fewer.`); W.act('step'); g.sfx('step'); g.stage.shake = .5; await g.wait(1.5);
    await g.say(n`One of them lifts its foot.`); W.act('rise'); g.sfx('reveal'); g.shot('reveal', 2.6); await g.wait(2.6);
    await g.say(h`Gallowgast.`, h`It comes for the fallen ones. It hangs them up.`, n`Fourteen feet of it, and a boot on every branch. It was walking this river before there was a bridge to fall off.`, n`It isn’t angry. It’s collecting.`, n`And you, my friend, fell off a bridge. What do you do?`); return 'plan';
  },
  async plan(g) {
    const { S, W } = g; g.set('facing'); g.shot('face', 2); g.music('dread');
    const c = await g.choose([{ id: 'fight', t: 'Pull a pike out of the ground, and stand.', tag: 'Fight' }, { id: 'hide', t: 'Get under the cart. Not a sound.', tag: 'Sneak' }, { id: 'trick', t: 'Dress up a spear in a coat. Offer it a better corpse.', tag: 'Trick' }, { id: 'talk', t: 'Walk out and tell it you’re not dead.', tag: 'Talk' }], { type: PLAN_IDEAS, scene: 'plan' });
    S.did.push(['plan', c.said || c.t]); S.plan = c.id; if (c.id === 'fight') { await g.say(n`Good. I was hoping somebody would.`); return 'fight'; }
    const P = PLAN[c.id] || PLAN.odd, need = P.need, fit = S.kind === P.kind; if (c.typed) await g.say(n`Your own idea again. Two dice.`);
    const r = await g.roll({ what: c.said || c.t, need, add: fit ? 3 : 1, why: fit ? TYPES[S.kind].why : 'a little, for nerve', two: !!c.typed });
    if (r.grade === 'awful' && !S.spark) await g.spark(n`A one. Oh, that’s dreadful. Have a spark. You’ll be needing it.`);
    if (P.shot) g.shot(P.shot, 2); W.act(r.ok ? (c.id === 'hide' && c.out ? 'fooled' : P.good.act) : P.bad.act || 'loom'); await g.say(...(c.out ? c.out[r.ok ? 'good' : 'bad'] : (r.ok ? P.good : P.bad).say));
    if (!r.ok) { S.edge = -1; return 'fight'; }
    if (c.id === 'talk') { S.clue = 1; return 'talk'; }
    return 'taken';
  },
  async talk(g) {
    const { S, W } = g; g.set('facing'); W.act('bend'); g.shot('eye', 2.4); g.music('dread');
    const c = await g.choose([{ id: 'give', t: S.boots === 2 ? 'Give it both your boots.' : 'Get your boot back off Herelies. Give it the pair.' }, { id: 'back', t: 'Back away slowly.' }, { id: 'fight', t: 'Hit it while it’s close.', tag: 'Fight' }], { type: TALK_IDEAS, scene: 'talk' }); S.did.push(['talk', c.t]);
    if (c.id === 'give') return 'pair'; if (c.id === 'fight') { S.edge = 1; await g.say(n`It trusted you as far as your face. All right. Quickly, then.`); return 'fight'; }
    await g.say(n`You step back. It steps forward. It has seen the boots now, and it can’t think about anything else.`); return 'fight';
  },
  async taken(g) { // you are safe. he is not.
    const { S, W } = g; g.set('facing'); W.act('grab'); g.shot('grab', 2.2); g.sfx('sneeze'); await g.wait(.8);
    await g.say(n`And then Herelies sneezes.`, n`It picks him up by the scarf, gently, and starts looking for a free branch.`, n`It hasn’t seen you. You could go. What do you do?`);
    const c = await g.choose([{ id: 'save', t: 'Go and get him.', tag: 'Fight' }, { id: 'leave', t: 'Leave him.' }], { type: TAKEN_IDEAS, scene: 'taken' }); S.did.push(['taken', c.said || c.t]);
    if (c.id === 'leave') return 'left'; S.edge = 1; S.like += 2; g.remember('He saw you come back.'); await g.say(n`You come out of the dark with a pike in your hands, and it has its back to you. That’s worth two dice.`); return 'fight';
  },
  async left(g) {
    const { S, W } = g; S.end = 'left'; S.lost = 1; W.act('carry'); g.shot('away', 3.5); g.music('left'); await g.say(n`You stay where you are.`, n`He doesn’t shout for help. He shouts his name, over and over, so that somebody will know.`, h`Herelies! It’s Herelies!`, n`The fog closes, and after a while there’s only the fire.`, n`I’m not going to tell you that was wrong. I’d only like you to know that I was watching his ears.`); g.remember('You left him.'); return 'white';
  },
  // ------------------------------------------------------------------ the fight
  async fight(g) {
    const { S, W } = g; g.set('fight'); g.shot('fight', 1.8); g.music('fight', .6); const F = S.f ??= { me: 14, it: 24, round: 0, used: {}, two: S.edge === 1, edge: S.edge }; g.bars(F); W.act('ready');
    if (!F.round) { await g.say(n`Now we take turns. You, then it, then you. Everybody gets their moment. Even the monster.`); if (F.edge === -1) { F.edge = 0; await g.say(n`It got to you first, so it goes first.`); const e = await foe(g, F); if (e) return e; } }
    for (;;) {
      F.round++; g.save('fight'); g.shot('fight', 1.4);
      const opts = [{ id: 'hit', t: F.round === 1 ? 'Drive the pike at its knee.' : ['Go for the knee again.', 'Aim higher. Under the ribs.', 'Put your whole weight behind it.'][F.round % 3], tag: F.two ? 'Two dice' : 'Attack' }, { id: 'fire', t: 'Throw the fire at it.', tag: 'Reckless', hide: F.used.fire }, { id: 'help', t: '“Herelies! The ankles!”', tag: 'Help', hide: F.used.help }, { id: 'look', t: 'Stop. What does it want?', tag: 'Watch it', hide: S.clue }, { id: 'pair', t: S.boots === 2 ? 'Hold out both your boots.' : '“Herelies! Give me the other boot!”', tag: 'Your last idea', hide: !S.clue }];
      if (F.round === 1) await g.say(n`Your turn.`); const c = await g.choose(opts, { type: FIGHT_IDEAS, scene: 'fight' }); if (F.round < 3) S.did.push(['fight', c.said || c.t]); let hurt = 0, skip = 0;
      if (c.id === 'pair') return 'pair';
      if (c.id === 'hit') {
        if (!F.told) { F.told = 1; await g.say(n`It’s hard as old bark. You need thirteen to get through, and you’re decent with a pike, so add five.`); }
        const r = await g.roll({ what: 'Strike', need: 13, add: 5, why: 'you, and a good pike', two: F.two, fast: F.round > 1 }); F.two = false; W.act(r.ok ? 'lunge' : 'miss'); g.shot('strike', .5); await g.wait(.34);
        if (r.ok) { const d = r.grade === 'great' ? g.dmg(2, 8, 3) : g.dmg(1, 8, 3); hurt = d; g.hit(d, r.grade === 'great'); W.act('recoil'); await g.wait(.75); g.shot('fight', 1.3); await g.say(r.grade === 'great' ? n`The eye. Straight through, and out the other side. Double everything.` : g.pick('hit', [n`You feel it go in. The whole creature creaks.`, n`A good, ugly hit. Something in there snaps like kindling.`, n`It looks down at the pike as if somebody had said something rude.`, n`Bark and rope and rainwater. It staggers.`])); }
        else { await g.wait(.6); g.shot('fight', 1.3); await g.say(r.grade === 'awful' ? n`You miss so badly that you stab the cart. The cart had done nothing.` : g.pick('miss', [n`It moves like a tree in the wind. Your pike finds only fog.`, n`The point skids off. You might as well fight a bridge.`, n`Close. It would have been a lovely hit, a foot to the left.`])); }
      } else if (c.id === 'fire') {
        F.used.fire = 1; const r = await g.roll({ what: 'Kick the fire at it', need: 12, add: 3, why: 'surprise', two: F.two }); F.two = false; W.act('kick'); g.sfx('whoosh'); await g.wait(.3);
        if (r.ok) { hurt = g.dmg(2, 6, 0); g.blaze(); g.hit(hurt); W.act('burn'); await g.wait(.6); await g.say(n`You kick the campfire at a wooden giant. It goes up like a curtain.`, h`That was my soup!`); }
        else { g.lose(F, 2); await g.say(n`You pick up a burning log by the burning end.`, h`Other end! Other end!`); }
      } else if (c.id === 'help') {
        F.used.help = 1; F.two = true; W.act('ankles'); await g.say(h`The ankles! The ankles! What about the ankles?`, n`He bites one. It isn’t a plan, but it’s a distraction. Your next blow gets two dice.`); hurt = 1; g.hit(1);
      } else if (c.id === 'look') {
        const r = await g.roll({ what: 'Watch it closely', need: 10, add: S.kind === 'warm' || S.kind === 'quiet' ? 3 : 1, why: 'you pay attention' }); if (r.ok) { S.clue = 1; g.shot('antlers', 1.6); await g.say(n`You stop looking at its hands, and look at what it carries.`, n`Four hundred boots. A left one. A left one. A child’s one. A right one, but brown.`, n`It has never, in all its life, found a pair.`); } else await g.say(n`You look deep into its eyes. This is exactly as useful as it sounds.`);
      } else if (c.id === 'cut') {
        const r = await g.roll({ what: c.said || c.t, need: 13, add: 3, why: 'you’re small and it’s slow', two: true }); if (r.ok) { skip = 1; S.clue = 1; W.act('gather'); g.sfx('boots'); await g.say(n`Boots come down like hail.`, n`It drops to its knees and starts to gather them. It holds two up, side by side. They don’t match. It puts them down again.`); } else await g.say(n`You climb it. You climb it quite a long way. Then you run out of creature.`);
      } else { const r = await g.roll({ what: c.said || c.t, need: 12, add: 3, why: 'your own idea', two: true }); await g.say(...(c.out?.[r.ok ? 'good' : 'bad'] || (r.ok ? [n`It works. I don’t know why. I’m not sure you do either. It reels back, and for a moment it’s the one who’s frightened.`] : [n`It was a wonderful idea, and I want you to know that. It goes wrong almost at once.`]))); if (r.ok) { hurt = c.soft ? 0 : g.dmg(1, 8, 2); if (hurt) { g.hit(hurt); W.act('recoil'); } else skip = 1; } }
      F.it -= hurt; g.bars(F); if (F.it <= 0) return 'fall';
      if (!S.lost && F.round % 2 === 0 && !skip) { F.it -= 2; W.act('sling'); g.hit(2); g.bars(F); await g.say(g.pick('sling', [n`Herelies hits it with a spoon. It’s a good spoon.`, n`A pebble bounces off its skull. Herelies ducks as if it wasn’t him.`])); if (F.it <= 0) return 'fall'; }
      if (F.it < 10 && !F.low) { F.low = 1; g.music('fight2', .5); await g.say(n`It’s slowing down. One of the lights in its skull has gone out.`); W.act('dim'); }
      if (skip) { await g.say(n`It’s too busy to notice you. Your turn again.`); continue; } const e = await foe(g, F); if (e) return e;
    }
  },
  async hung(g) {
    const { S, W } = g; const F = S.f; g.set('hung'); g.black(1, .3); g.music('hung', .5); await g.wait(1.2);
    await g.say(n`And that’s you, all out of life.`, n`In a lot of stories that would be the end. I’ve never seen why.`); g.shot('hung', 0); g.black(0, 1); await g.wait(1);
    await g.say(n`You wake up upside down, fourteen feet in the air, tied by the ankle, with four hundred boots for company.`, n`From here you can see every single one. A left. A left. A right, but brown. It’s been doing this for four hundred years, and it has never found a pair.`, h`Are you dead now? Can I have the other boot now?`, n`What do you do?`); S.clue = 1; F.me = 6; F.hung = 1;
    const c = await g.choose([{ id: 'pair', t: S.boots === 2 ? 'Kick off your boots. Hold them up, side by side.' : '“Herelies! Throw me the other boot!”' }, { id: 'drop', t: 'Cut yourself loose. Land on its head.', tag: 'Reckless' }], { type: HUNG_IDEAS, scene: 'hung' }); S.did.push(['hung', c.t]); if (c.id === 'pair') return 'pair';
    const r = await g.roll({ what: 'Drop on its head', need: 12, add: 3, why: 'gravity is on your side' }); g.set('fight'); g.shot('fight', 1); W.act('recoil'); if (r.ok) { F.it -= 10; g.hit(10, 1); await g.say(n`Fourteen feet is a long way to fall. You’d know. This time you had somewhere soft to land.`); if (F.it <= 0) return 'fall'; } else { F.it -= 3; g.hit(3); await g.say(n`You miss the head. You hit most of the rest of it on the way down.`); if (F.it <= 0) return 'fall'; } return 'fight';
  },
  async pair(g) {
    const { S, W } = g; S.end = 'pair'; g.barsOff(); g.set('facing'); W.act('offer'); g.shot('offer', 2.2); g.music('peace', 2);
    if (S.boots !== 2) { S.boots = 2; await g.say(n`You hold out your hand for the other boot. Herelies looks at the hand, and at the boot, and at you. Then he gives it up.`); }
    await g.say(n`You hold them up. A left, and a right.`, n`It stops.`); W.act('take'); await g.say(n`It bends down, and down, until its great bare skull is level with your hands, and it takes them.`, n`It sets them side by side. It turns the left one, very slightly, until they’re straight.`, n`In four hundred years, nobody has ever given it two of anything.`); W.act('leave'); g.shot('away', 4); await g.say(n`Then it walks back into the fog, holding them against its chest with both hands.`, h`Those were our boots.`, n`They were. I don’t think I’ve ever seen anybody do that before.`); g.remember('Somewhere in the fog, something will remember you.'); return 'white';
  },
  async fall(g) {
    const { S, W } = g; S.end = 'killed'; g.barsOff(); W.act('die'); g.shot('fallen', 1.6); g.sfx('fall'); g.stage.shake = 1; g.music('won', .4); await g.wait(2.4);
    await g.say(n`It doesn’t fall so much as sit down, the way tired people do, and then it’s only wood and rope.`, n`You did that. You. A minute ago you’d never held a pike.`); W.act('mourn'); g.shot('mourn', 2.6);
    await g.say(n`Herelies goes through the boots, looking for a good one. He goes through them for a long time.`, h`None of them match.`, n`He ties two together anyway, by the laces, and puts them in its hand.`); g.remember('You killed it. He noticed what it was looking for.'); return 'white';
  },
  // ------------------------------------------------------------------ the one in white
  async white(g) {
    const { S, W } = g; g.barsOff(); g.set('after'); g.music('white', 3); g.shot('quiet', 3); await g.say(n`It’s quiet. The snow comes down.`); W.act('hush'); g.still(1); g.sfx('still'); await g.wait(1.4);
    await g.say(n`And then it doesn’t.`); g.shot('white', 3.4); await g.wait(1.6); await g.say(n`Somebody is standing up on the broken stone, very straight, in white. Around them the snow has stopped. It hasn’t stopped falling. It has stopped.`, n`They hold out a weight on a string. It doesn’t swing at all. It points at you.`, n`They write something down.`); if (!S.lost) await g.say(h`Who’s that?`); g.shot('whiteClose', 5); await g.say(n`Ah.`); await g.wait(.8); await g.say(n`I was hoping we’d have longer.`); g.sfx('cut'); g.black(1, 0); g.still(0); g.music(null, .1); await g.wait(1.6); return 'end';
  },
  async end(g) { await g.endCard(); return null; },
};
async function foe(g, F) {
  const { S, W } = g; g.shot('its', 1); W.act('wind'); await g.say(g.pick('wind', [n`Its turn. An arm like a gatepost comes round.`, n`It reaches for you, quite slowly, with all of its fingers.`, n`The foot goes up. You’re underneath it.`, n`It swings low, to sweep your legs away.`]));
  if (!F.dodge) { F.dodge = 1; await g.say(n`Roll to get out of the way. Ten will do it, and you’re light on your feet, so add two.`); }
  const r = await g.roll({ what: 'Get clear', need: 10, add: 2, why: 'light on your feet', fast: true }); W.act('swing'); g.sfx('swing'); await g.wait(.35);
  if (r.ok) { W.act('dodge'); await g.say(r.grade === 'great' ? n`You step aside so neatly that it thanks you. Its other foot is trapped. Two dice on your next blow.` : g.pick('dodge', [n`It passes so close that it combs your hair.`, n`You’re not there any more. You’re rather pleased about it.`, n`The ground where you were standing isn’t there now.`])); if (r.grade === 'great') F.two = true; return; }
  const d = r.grade === 'awful' ? g.dmg(2, 6, 1) : g.dmg(1, 8, 2); W.act('hurt'); g.lose(F, d); await g.wait(.5); if (F.me <= 0 && !F.hung) return 'hung'; if (F.me <= 0) { F.me = 1; await g.say(n`That should have finished you. You’re standing up anyway. I’m not going to argue.`); return; }
  if (r.grade === 'awful' && !S.spark) await g.spark(n`A one. That hurt to watch. Have a spark.`); else await g.say(g.pick('hurt', [n`It catches you full in the chest. You learn what the cart is made of.`, n`You go one way. Your breath goes another.`, n`It bats you aside like a curtain.`]));
}
export const TYPES = { bold: { name: 'Bold', why: 'you’re bold' }, quiet: { name: 'Quiet', why: 'you’re quiet' }, strange: { name: 'Strange', why: 'you’re strange' }, warm: { name: 'Warm', why: 'you’re warm' } };
const BOOT = {
  bold: { great: [n`You come up like something on a spring. Before he can blink you’ve got his scarf in one hand, and both of your boots in the other.`, h`I give up! I give up! Have everything!`], good: [n`You sit up, and your hand closes round his ankle.`, n`He looks at the hand. He looks at you. He makes a noise like a kettle.`, h`It’s alive! It’s very alive!`], bad: [n`You lunge. Your body would like to remind you about the bridge. You land on your face.`, n`He pats you on the head, quite kindly, and takes the other boot.`, h`Shh. Lie down. You’re dead.`], awful: [n`You lunge, miss him completely, and put your sleeve in the fire.`, n`He puts you out. With soup.`, h`You’re a very lively one.`] },
  quiet: { great: [n`He looks away to sniff his fingers. When he looks back, he isn’t wearing any boots. You are.`, n`You also have his spoon. You didn’t even want his spoon.`, h`Where’s my foot gone?`], good: [n`You wait. You don’t breathe. You’ve had practice.`, n`He looks away to sniff his fingers, and when he looks back he’s holding nothing at all.`, h`Where’s it gone?`], bad: [n`You slide one hand along the ground, silent as a cat. The hand finds a nail.`, n`You say a word I won’t repeat.`, h`Dead ones don’t say that!`], awful: [n`You lie so still, for so long, by such a nice warm fire, that you fall asleep.`, n`When you wake up you have no boots, no belt, and somebody has put a blanket over you.`, h`You were snoring. Dead ones don’t snore. I looked it up.`] },
  strange: { great: [n`Who, you say, takes the boots, of the dead?`, n`It comes out so well that it frightens me a little, and I’m only telling the story.`, h`Great and terrible dead person! Have all my boots! Have everybody’s boots!`], good: [n`Who, you say, takes the boots, of the dead?`, n`His ears go straight up.`, h`Sorry! Sorry sorry sorry. It’s a good boot. I was going to look after it.`], bad: [n`You mean to moan like a ghost. What comes out is mostly a cough.`, h`Bless you.`, h`Oh no.`], awful: [n`You open your mouth to moan like a ghost, and swallow a moth.`, h`Did you just eat Gregory?`] },
  warm: { great: [n`Excuse me, you say. That’s my boot.`, n`He takes off the one he’s wearing, breathes on it, polishes it with his ear, and hands it back.`, h`Nobody ever said excuse me before.`], good: [n`Excuse me, you say. That’s my boot.`, n`Nobody has ever said excuse me to him. You can see it going in.`, h`Is it? Is it really?`], bad: [h`It was your boot. You’re dead. There’s rules.`, n`He’s completely certain about this.`], awful: [n`You try to say, excuse me. Your jaw has other ideas. What you say is, oskoomy.`, h`You knew my nan?`, n`From this moment he won’t hear a word against you.`] },
};
BOOT.odd = { good: [n`Against all sense, it works. He lets go of the boot, and simply stares at you.`, h`I’ve never seen a dead one do that.`], bad: [n`It was a wonderful idea, and I want you to know that. It goes wrong almost at once.`, h`Shh, now. You’ve had a long day.`] };
const PLAN = {
  hide: { kind: 'quiet', need: 13, shot: 'cart', good: { act: 'over', say: [n`You slide under the cart and stop being a person. You’re a bit of shadow. You’re a plank.`, n`It steps right over you. It smells of rain and old rope.`] }, bad: { act: 'loom', say: [n`You slide under the cart. The cart, which has been waiting all day to fall apart, falls apart.`, n`It lifts the wreck off you like the lid of a pot.`] } },
  trick: { kind: 'strange', need: 13, shot: 'fight', good: { act: 'fooled', say: [n`A spear, a coat, a helmet at a sad angle. It’s a very handsome corpse.`, n`It picks the thing up, tender as a nurse, and begins to look for its feet.`] }, bad: { act: 'loom', say: [n`A spear, a coat, a helmet. It’s a very handsome corpse. Then its head falls off, and rolls to your feet, and the creature follows it with its eyes.`] } },
  talk: { kind: 'warm', need: 15, shot: 'eye', good: { act: 'bend', say: [n`You walk out into the light with your hands open, and tell it that you’re not dead yet.`, n`It bends. It keeps on bending, until there’s an eye as big as your head, looking at your feet.`, n`At the boots. At one, and then at the other. A left, and a right.`, n`It makes a very small sound, for something that size.`] }, bad: { act: 'loom', say: [n`You tell it that you’re not dead. It listens to every word. It’s a very good listener.`, n`Then it picks up a rope.`] } },
  odd: { kind: 'strange', need: 13, shot: 'fight', good: { act: 'fooled', say: [n`It stops. It tilts its head. In four hundred years, nobody has done that to it.`, n`While it’s thinking, you slip out of the light.`] }, bad: { act: 'loom', say: [n`It was a wonderful idea, and I want you to know that. It goes wrong almost at once.`] } },
};
// ---- things people might type. re = words that mean it; the first match wins.
const BOOT_IDEAS = [
  { id: 'bite', kind: 'bold', re: /\b(bite|chew|nibble|eat (him|it)|gnaw)/, out: { good: [n`You bite him on the ear. Not hard. It’s the principle.`, h`Ow! It bites! The dead bite!`], bad: [n`You bite. You get a mouthful of hat. The hat is a cooking pot.`, h`That’s not for eating. That’s for wearing.`] } },
  { id: 'tickle', kind: 'warm', re: /\b(tickle|poke|boop|pet|stroke|pat|scratch|hug|cuddle|kiss|cute)/, out: { good: [n`You reach out one finger and touch the end of his nose.`, n`He crosses his eyes to look at it. Nobody has ever done that to him, and he finds he has no opinion about boots at all.`, h`What was that? Do it again.`], bad: [n`You reach out, tenderly, and poke him in the eye.`, h`Rude! Rude dead person!`] } },
  { id: 'sing', kind: 'warm', re: /\b(sing|song|hum|whistle|dance|poem|music|lullaby)/, out: { good: [n`You sing. It’s the only song you can remember, and you can only remember half of it.`, n`His ears turn towards you, like flowers.`, h`What happens in the other half?`], bad: [n`You sing. Somewhere up the river, a dog begins to howl.`, h`Please stop. I’ll be good.`] } },
  { id: 'joke', kind: 'warm', re: /\b(joke|laugh|funny|wink|smile|grin|pun)/, out: { good: [n`You tell him the one about the ferryman’s wife. He doesn’t understand a word of it, and laughs until his hat falls off.`, h`Because she was in the boat! She was in the boat the whole time!`], bad: [n`You tell him the one about the ferryman’s wife. You forget the ending.`, h`But was she all right?`] } },
  { id: 'gift', kind: 'warm', re: /\b(give|offer|trade|swap|share|food|gift|bribe|coin|money|gold|let him (have|keep|take)|keep (it|them|the boot)|help him)/, out: { good: [n`You push the boot towards him. Go on, you say. Take it.`, n`He stares at it, and at you. Then, very slowly, he pushes it back.`, h`It’s no good if you want me to have it.`], bad: [n`You search your pockets for something to offer him. He’s already been through your pockets.`, h`It’s all right. I’ve got it here, look. It’s mostly fluff.`] } },
  { id: 'magic', kind: 'strange', re: /\b(magic|spell|cast|fireball|curse|summon|wizard|conjure|turn him|hex|lightning)/, out: { good: [n`You raise one hand and speak a word of power. You make it up on the spot.`, n`The fire, by complete coincidence, goes bang.`, h`Wizard! Wizard wizard wizard!`], bad: [n`You raise one hand and speak a word of power. You make it up on the spot. It shows.`, h`Is that how you got dead?`] } },
  { id: 'pray', kind: 'strange', re: /\b(pray|god|gods|heaven|bless|beg|plead|please)/, out: { good: [n`You ask whoever’s listening for help. I’m listening. I nudge the fire.`, n`A spark lands on his tail. He hadn’t mentioned that he had a tail.`, h`All right! All right! Have it!`], bad: [n`You ask whoever’s listening for help. I’m afraid it’s only me.`, h`Who are you talking to?`] } },
  { id: 'scream', kind: 'bold', re: /\b(scream|shout|yell|roar|howl|bark|growl|screech|hiss)/, out: { good: [n`You sit bolt upright and scream. He screams too. It goes on for some time.`, h`Why are we screaming?`], bad: [n`You fill your lungs to scream. Several of your ribs have other plans. It’s more of a squeak.`, h`Aw.`] } },
  { id: 'kick', kind: 'bold', re: /\b(kick|punch|hit|attack|kill|stab|fight|strangle|smack|slap|headbutt|throw|shove|push|boot him)/, out: { good: [n`You kick. It’s a good kick. He goes over backwards into his own hat.`, h`It’s alive, and it’s cross!`], bad: [n`You kick. With the bare foot. Into the hat. The hat is a cooking pot.`, h`That must have hurt. Did that hurt? It looked like it hurt.`] } },
  { id: 'steal', kind: 'quiet', re: /\b(steal|take (his|the)|snatch|swipe|pickpocket|nick|his (hat|pot|bag|scarf|spoon)|grab his)/, out: { good: [n`You leave the boot alone, and take his hat.`, n`He puts up one hand, slowly, and pats the place where it used to be.`, h`I’ve been robbed. I’ve been robbed by a body!`], bad: [n`You reach for his hat. It’s tied on with string. You’ve now got a very worried skerrick on a string.`, h`We seem to be attached.`] } },
  { id: 'run', kind: 'quiet', re: /\b(run|crawl|roll away|escape|flee|get up|stand|leave|wriggle|sneak|hide)/, out: { good: [n`You roll sideways, all at once. He’s still holding the boot. He comes with you.`, n`You end up nose to nose, by the fire, both rather out of breath.`, h`Hello.`], bad: [n`You try to crawl away. He crawls along after you, still pulling at the boot, assuming that this is something bodies do.`, h`Settling. They do that. It’s the gas.`] } },
  { id: 'talkto', kind: 'warm', re: /\b(ask|say|tell|hello|hi\b|hey|talk|speak|greet|name|who are|excuse|sorry|thank|negotiate|convince|persuade|reason)/, out: { good: [n`You say hello. That’s all. Just hello.`, n`He drops the boot, and very nearly drops himself.`, h`They don’t usually talk back.`], bad: [n`You try to talk to him. You’ve still got a mouthful of river.`, h`That’s all right. Better out than in.`] } },
  { id: 'dead', kind: 'quiet', re: /\b(nothing|wait|die|sleep|stay|still|play dead|pretend|ignore|watch|close my eyes|relax|give up)/, out: { good: [n`You do nothing at all, extremely well.`, n`He leans in to check. Nose to nose. You open one eye.`, h`Aaah!`], bad: [n`You do nothing. It’s a bold plan, and he’s delighted with it. That’s two boots.`, h`Lovely. Very still. Good quality.`] } },
  { id: 'ghost', kind: 'strange', re: /\b(ghost|haunt|moan|groan|spirit|undead|zombie|lie\b|trick|scare|frighten|spook|boo)/, as: 'strange' },
  { id: 'grab2', kind: 'bold', re: /\b(grab|catch|seize|hold|wrestle|tackle|pull|yank|jump)/, as: 'bold' },
  { id: 'look', kind: 'quiet', re: /\b(look|examine|inspect|search|where|see|observe|check)/, out: { good: [n`You take a good look at him first. The hat is a cooking pot. The scarf is somebody’s sleeve. One of his ears has been mended, very neatly, with thread.`, n`He feels you looking. He turns round.`, h`How long have you been doing that?`], bad: [n`You try to get a good look at him. Your eyes aren’t agreeing with each other yet. There appear to be two of him.`, h`Are you waving at somebody?`] } },
];
const NAME_IDEAS = [
  { id: 'tell', re: /\b(truth|here lies|grave|tomb|headstone|gravestone|dead|read|tell|explain|honest|actually|means)/ }, { id: 'keep', re: /\b(nice|beautiful|lovely|good|great|like|love|cool|agree|nothing|smile|nod|compliment|pretty|name)/ }, { id: 'ask', re: /\b(boot|shoe|give|mine)/ },
  { id: 'joke', re: /\b(laugh|joke|funny|haha)/, out: [n`You laugh. He laughs too. He doesn’t know why. He just likes it when people do.`] }, { id: 'hug', re: /\b(hug|pat|hold|kiss)/, out: [n`You don’t say anything. You straighten his hat.`, h`Thank you.`] },
];
const PLAN_IDEAS = [
  { id: 'fight', re: /\b(fight|attack|pike|spear|sword|kill|stab|hit|charge|weapon|punch)/ }, { id: 'boots', re: /\b(boot|boots|shoes?|give|offer|gift|pair)/, as: 'talk' }, { id: 'hide', re: /\b(hide|sneak|cart|under|crawl|quiet|run|flee|escape|climb|away|leave)/, as: 'hide' }, { id: 'trick', re: /\b(trick|decoy|coat|dress|fool|distract|disguise|dummy|throw|fake|lure)/, as: 'trick' }, { id: 'dead', re: /\b(play dead|lie down|still|dead|nothing|wait)/, as: 'hide', out: { good: [n`You lie down among the fallen, and do your best impression of the morning you’ve had.`, n`It stops above you. A drop of rain falls off one of its boots, and lands on your nose. You don’t move.`], bad: [n`You lie down among the fallen. This is, you realise a moment too late, exactly what it’s looking for.`] } },
  { id: 'fire', re: /\b(fire|burn|torch|flame|log|light)/, out: { good: [n`You snatch a branch out of the fire and hold it high.`, n`It’s made of old wood and dry rope. It takes one long step back.`], bad: [n`You snatch a branch out of the fire and wave it bravely. It goes out.`] } }, { id: 'song', re: /\b(sing|dance|song|hum|music|whistle)/, out: { good: [n`You sing to it. All the boots begin to sway, very slightly, in time.`, n`It stands there until you’ve finished. Then it stands there a little longer.`], bad: [n`You sing to it. It’s the wrong song. I don’t know how I know that.`] } },
  { id: 'talk', re: /\b(talk|speak|tell|say|ask|reason|hello|greet|negotiate|befriend|wave|bow|friend|calm|persuade)/, as: 'talk' }, { id: 'magic', re: /\b(magic|spell|cast|pray|god|fireball|summon)/ },
];
const TALK_IDEAS = [{ id: 'fight', re: /\b(hit|attack|stab|fight|kill|punch|kick|bite|strike|eye)/ }, { id: 'give', re: /\b(give|offer|boots?|pair|hand|let it|share|shoes?|take)/ }, { id: 'back', re: /./ }];
const HUNG_IDEAS = [{ id: 'drop', re: /\b(cut|drop|jump|fall|swing|kick|hit|bite|climb|attack|land|loose|free|untie)/ }, { id: 'pair', re: /./ }];
const TAKEN_IDEAS = [{ id: 'leave', re: /\b(leave|go|run|away|escape|abandon|flee)/ }, { id: 'save', re: /./ }];
const FIGHT_IDEAS = [
  { id: 'cut', re: /\b(climb|cut|rope|branch|antler|shake|jump on|boots? down|swing)/ }, { id: 'pairq', re: /\b(give|offer|pair|both boots|my boots|boots)/, need: 'clue', as: 'pair' }, { id: 'boots', re: /\b(give|offer|pair|boot|boots|shoe)/, soft: 1, out: { good: [n`You throw a boot. It drops everything to catch it. It looks at the boot, then at you, then at your other foot.`], bad: [n`You throw a boot. It hits Herelies.`, h`Whose side are you on?`] } },
  { id: 'fire', re: /\b(fire|burn|torch|flame|log|ember)/ }, { id: 'help', re: /\b(herelies|help|together|team|distract)/ }, { id: 'look', re: /\b(look|watch|study|what does|why|want|understand|think|observe)/ }, { id: 'hit', re: /\b(attack|hit|stab|strike|pike|knee|leg|eye|head|kill|poke|fight|thrust|slash)/ },
  { id: 'talk', re: /\b(talk|ask|say|tell|speak|calm|sing|sorry|friend|stop|please|reason)/, soft: 1, out: { good: [n`You put the pike down and speak to it, softly, the way you’d talk to a horse. It stops with one arm in the air.`], bad: [n`You try to talk to it. It’s hard to be soothing at the top of your voice.`] } }, { id: 'hide', re: /\b(hide|run|dodge|roll|flee|escape|under|duck|trip)/, out: { good: [n`You go straight between its legs. It turns to follow you, one leg goes round the other, and fourteen feet of it meets the bridge.`], bad: [n`You run for it. It takes one step, and it’s there before you.`] } }, { id: 'magic', re: /\b(magic|spell|cast|pray|fireball|curse)/ },
];
export const ASIDES = [ // when somebody talks to the teller instead of the world
  [/\b(who are you|who is (this|speaking|talking)|who.?s (this|there|speaking|talking)|narrator|what are you|are you (god|real|the|an? ))/, [n`Me? I’m only the one telling it.`, n`You’ve asked that already. I’m flattered. I’m still only telling it.`, n`Most people stop asking after two.`]],
  [/\b(help|hint|what (can|should) i do|how do i|stuck|rules|how does)/, [n`You can do anything you can think of. Say it, and I’ll tell you what to roll. That’s the whole game, really.`]],
  [/\b(quit|stop playing|boring|bored)/, [n`Stay a bit longer. It gets worse, and that’s when it gets good.`]],
  [/\b(thank|love you|good story|nice story)/, [n`That’s kind. People don’t, usually.`]],
];
