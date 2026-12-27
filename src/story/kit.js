// What every chapter is written with. A line is a voice and some words; the letter in front of the words is who says them.
const v = (who) => (s) => ({ who, text: s[0] });
export const n = v('n'), h = v('h'), b = v('b'), m = v('m'), c = v('c'), a = v('a'), e = v('e'), w = v('w'), d = v('d'), k = v('k'), j = v('j'), f = v('f'), x = v('x');
export const TYPES = { bold: { name: 'Bold', why: 'you’re bold' }, quiet: { name: 'Quiet', why: 'you’re quiet' }, strange: { name: 'Strange', why: 'you’re strange' }, warm: { name: 'Warm', why: 'you’re warm' } };
export const skill = (S, kind) => { const l = S.lvl || 1, fit = kind && kind === S.kind; return fit ? { add: 2 + l, why: TYPES[kind].why } : { add: l, why: l > 1 ? 'you’ve learned a few things' : 'a little, for nerve' }; };
// Try something. opts: [{id,t,tag,kind,need,two,free,say,great,good,bad,awful}] o: {scene,ideas,need,lead,act(c,r),odd,fire}
export async function attempt(g, opts, o = {}) {
  const { S } = g, c = await g.choose(opts, { type: o.ideas || [], scene: o.scene, fire: o.fire }); S.did.push([o.scene, c.said || c.t]); const base = opts.find((q) => q.id === c.id && !q.hide) || {}, q = { ...base, ...(c.out || {}), kind: base.kind || c.kind }, res = { id: c.id, typed: !!c.typed, said: c.said || c.t, kind: q.kind };
  if (c.id === 'fireball') return res; if (q.free || c.free) {  await o.act?.(res, null); if (q.say) await g.say(...q.say); return res; }
  if (c.typed && !o.quick) await g.say(g.pick('lead', LEAD)); const sk = skill(S, q.kind), add = q.add ?? sk.add + (o.plus || 0), why = q.why ?? (o.plus ? o.plusWhy : sk.why);
  const r = await g.roll({ what: c.said || c.t, need: q.need ?? o.need ?? 12, add, why, two: !!c.typed || q.two || o.two, bad2: o.bad2 }); Object.assign(res, { ok: r.ok, grade: r.grade, v: r.v, sum: r.sum }); await o.act?.(res, r); if (r.grade === 'great') S.like++;
  const out = q[r.grade] || q[r.ok ? 'good' : 'bad'] || o.odd?.[r.ok ? 'good' : 'bad'] || g.pick(r.ok ? 'oddgood' : 'oddbad', r.ok ? ODDGOOD : ODDBAD); await g.say(...out); if (r.grade === 'awful' && !S.spark) await g.spark(g.pick('sparkle', SPARKLE)); return res;
}
const LEAD = [n`Your own idea. Two dice, then, and keep the better one.`, n`I hadn’t thought of that. Two dice.`, n`Now that isn’t on any list of mine. Two dice.`, n`Oh, go on, then. Two dice for nerve.`, n`I do like you. Two dice.`, n`Yours, not mine. So it gets two dice.`];
export const SPARKLE = [n`A one. I’m sorry. I’m also delighted. Have a spark.`, n`A one! You do them so well. Here’s a spark for your trouble.`, n`The worst number there is. Keep a spark. You’ve earned something.`, n`Oh dear, a one. Take this spark, and don’t tell anybody I laughed.`];
const ODDGOOD = [[n`It works. I couldn’t tell you why, and I was watching.`], [n`There’s no earthly reason for that to work. It works beautifully.`], [n`Everybody stops for a moment to look at you. It’s respect, or something very near it.`], [n`Well, I’m blessed. It comes off.`], [n`You make it look as if you’d practised.`], [n`It goes exactly the way you pictured it. That almost never happens.`]];
const ODDBAD = [[n`It was a lovely idea. It lasts about a second and a half.`], [n`It goes wrong so quickly that nobody’s sure what you were trying to do.`], [n`In your head it went differently.`], [n`Somebody, somewhere, will tell this story, and they’ll leave this part out.`], [n`No. But I’d have been sorry if you hadn’t tried.`], [n`It nearly works. Nearly is a big country.`]];
// Things anybody might type anywhere, once the scene's own ideas have had first refusal.
export const ANY = [
  { id: 'any-sing', kind: 'warm', re: /\b(sing|song|hum|whistle|dance|poem|music|lullaby|fiddle)/, out: { good: [n`You sing. It isn’t a good voice, but you mean it, and that turns out to be what counts.`], bad: [n`You sing. It’s brave of you.`] } },
  { id: 'any-joke', kind: 'warm', re: /\b(joke|funny|pun|make (him|her|it|them) laugh|tickle)/, out: { good: [n`You tell the one about the ferryman’s wife. It lands. It’s the first thing that has, all day.`], bad: [n`You tell the one about the ferryman’s wife. The silence afterwards has a sort of weight to it.`] } },
  { id: 'any-hug', kind: 'warm', re: /\b(hug|cuddle|kiss|hold (his|her|their|its) hand|comfort|pat|stroke|pet)/, out: { good: [n`You put your arms round the problem. You’d be surprised how often that works.`], bad: [n`You open your arms. Nobody walks into them. You stand there for a while, like a door.`] } },
  { id: 'any-eat', kind: 'bold', re: /\b(eat|bite|lick|chew|drink|taste|swallow)/, out: { good: [n`You put it in your mouth. I don’t know what you expected, but it works.`], bad: [n`You put it in your mouth. That was a mistake, and it goes on being a mistake for some time.`] } },
  { id: 'any-pray', kind: 'strange', re: /\b(pray|gods?|heaven|bless|miracle)/, out: { good: [n`You ask for help from whoever’s listening. I’m listening. I do what I can.`], bad: [n`You ask for help from whoever’s listening. I would if I could. It isn’t up to me.`] } },
  { id: 'any-magic', kind: 'strange', re: /\b(magic|spell|cast|curse|summon|conjure|hex|wizard|teleport|invisible|fly)/, out: { good: [n`You say a word you’ve never heard before, and something hears it.`], bad: [n`You wave your hands about and say something with a great many Z’s in it. A small breeze arrives, and leaves.`] } },
  { id: 'any-sleep', kind: 'quiet', re: /\b(sleep|nap|rest|wait|nothing|sit down|ignore)/, out: { good: [n`You do nothing, and you do it so well that the trouble comes to you, and trips.`], bad: [n`You do nothing. The world, sadly, goes on doing things.`] } },
  { id: 'any-scream', kind: 'bold', re: /\b(scream|shout|yell|roar|howl|growl)/, out: { good: [n`You shout. It’s astonishing how much of you comes out.`], bad: [n`You shout. Your voice goes up at the end, like a question.`] } },
];
export const ODDS = { good: ODDGOOD, bad: ODDBAD };
export const H = (g, l) => (g.S.lost || g.S.hdead ? null : l); // Herelies's lines, only when he is with you
export const B = (g, l) => (g.S.bet ? null : l); // Bet's lines, only while she is with you
// What a player wrote under a name: a clause runs on from it, and anything else is set below it, in quotes.
export const stone = (w) => { const t = String(w || 'who came back').replace(/[.!]$/, ''); return /^(who|that|a|an|the|my|our|he|friend|finder|\w+er)\b/i.test(t) ? ', ' + t + '.' : '. “' + t[0].toUpperCase() + t.slice(1) + '.”'; };
