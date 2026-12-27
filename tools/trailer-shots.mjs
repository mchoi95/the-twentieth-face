// The trailer, shot by shot. No spoilers: nothing past the first campfire. Times are seconds from the start; VO is lines from the game: the shot, how far in, who, and the opening words.
export const CSS = `#tr{position:absolute;inset:0;z-index:20;pointer-events:none;color:#fff4de;text-align:center;font-family:"Alegreya Variable",serif}
#tr .s{position:absolute;bottom:0;left:0;right:0;padding:9vh 12% 5.5vh;font-size:4.3vh;line-height:1.3;background:linear-gradient(transparent,#000000b0 60%,#000000d0);text-shadow:0 0 14px #000,0 0 5px #000,0 1px 3px #000}#tr .s.h{color:#ffb45e}#tr .s.m{color:#cfe0a4}#tr .s.b{color:#ffbf98}#tr .s.a{color:#cfe6ff;letter-spacing:.06em}
#tr .c{position:absolute;left:0;right:0;top:50%;font:600 27vh/1 "Grenze Gotisch Variable",serif;text-shadow:0 0 6vh #ff7a1ab0,0 0 1vh #000}#tr .l{position:absolute;left:0;right:0;top:12%;font:600 12.5vh/1 "Grenze Gotisch Variable",serif;text-shadow:0 0 5vh #ff7a1ab0,0 0 1.4vh #000,0 0 3vh #000}
#tr .in{position:absolute;left:29%;right:29%;top:73%;border-top:1px solid #f1e8d855;border-bottom:1px solid #f1e8d855;padding:1.5vh .4em;font:italic 400 4.4vh/1.2 "Alegreya Variable",serif;color:#ffc46b;text-align:left;background:#000000a0}#tr .k{position:absolute;inset:0;background:#000}#tr .w{position:absolute;inset:0;background:#fff1d2}
#tr .t{position:absolute;left:0;right:0;top:13%;font:600 21vh/.82 "Grenze Gotisch Variable",serif;text-shadow:0 0 6vh #ff7a1a99}#tr .t small{display:block;font-size:11vh}#tr .u{position:absolute;left:0;right:0;top:77%;font:400 4vh/1.5 "Alegreya Variable",serif}#tr .u b{color:#ffc46b;font-weight:500}`;
export const VO = [['s01', .9, 'n', 'There you are.'], ['s01', 3.0, 'n', 'Don’t try to move. You fell'], ['s02', .8, 'n', 'I’ll be honest with you, because'], ['s03', .5, 'n', 'It’s all right. A lot of good'], ['s04', .2, 'n', 'Twenty sides. When nobody'], ['s07', .1, 'm', 'Sit down, dear, don’t loom'], ['s08', .2, 'b', 'It’s a good door.'], ['s09', .3, 'h', 'Isn’t it lovely?'], ['s14', 1.7, 'n', 'I hadn’t thought of that'], ['s17', .1, 'm', 'Are you sure, dear?'], ['s18', 1.6, 'n', 'I’ll say this for it'], ['s21', .4, 'a', 'Good evening. There is one too'], ['s22', .4, 'h', 'What are we waiting for?'], ['s22', 2.7, 'm', 'Company.']];
const fade = (t, d, i = 0, o = 0) => { const a = Math.max(i ? 1 - t / i : 0, o ? 1 - (d - t) / o : 0); return a > 0 ? `<div class="k" style="opacity:${Math.min(1, a)}"></div>` : ''; };
const card = (w) => (t) => { const k = Math.min(1, t / .16); return `<div class="c" style="transform:translateY(-50%) scale(${1.5 - .5 * k + t * .03});opacity:${k}">${w}</div>`; };
const line = (w, i = .4) => (t, d) => `<div class="l" style="opacity:${Math.min(1, t / i, (d - t) / .35)}">${w}</div>`;
const IDEA = 'Sing it a lullaby', LYING = { S: {} };
export const SHOTS = [
  { id: 's01', dur: 6.3, place: 'ravine', set: 'lying', a: 'sky', push: .05, html: (t, d) => fade(t, d, 1.6) },
  { id: 's02', dur: 5.5, place: 'ravine', set: 'lying', a: 'boots', push: .1, js: "W.act('tug')" },
  { id: 's03', dur: 5.0, place: 'ravine', set: 'camp', a: 'him', push: .12, js: "W.act('chat')" },
  { id: 's04', dur: 7.8, q: 'beat=boot&dice=20', roll: 'bold' },
  { id: 's05', dur: 2.4, q: 'beat=boot&dice=20', roll: 'bold', go: 1 },
  { id: 's06', dur: 2.4, place: 'ravine', set: 'fight', js0: "W.act('loom')", a: 'antlers', b: 'fight', pre: .9, js: "W.act('wind')" },
  { id: 's07', dur: 3.6, place: 'inn', set: 'maud', a: 'maud', push: .14 },
  { id: 's08', dur: 2.4, place: 'inn', set: 'bet', a: 'bet', push: .1 },
  { id: 's09', dur: 1.9, place: 'inn', set: 'ontable', a: 'shoes', push: .12 },
  { id: 's10', dur: 1.5, place: 'inn', set: 'bar', a: 'bar', push: .08, html: card('Talk') },
  { id: 's11', dur: 1.5, place: 'inn', set: 'outside', a: 'us', push: .08, html: card('Trick') },
  { id: 's12', dur: 1.5, place: 'meadow', set: 'face', js0: "W.act('orb')", a: 'both', push: .1, html: card('Sneak') },
  { id: 's13', dur: 1.5, place: 'ravine', set: 'fight', js0: "W.act('loom')", a: 'strike', push: .08, pre: .6, js: "W.act('lunge')", html: card('Fight') },
  { id: 's14', dur: 5.1, place: 'ravine', set: 'facing', js0: "W.act('offer')", a: 'offer', push: .08, pre: 1, html: (t, d) => `<div class="l" style="top:18%;font-size:9.5vh;opacity:${Math.min(1, t / .25)}">Or type anything you like</div><div class="in">${IDEA.slice(0, Math.floor(Math.max(0, t - .35) * 17))}<span style="opacity:${t * 2 % 1 < .55 ? 1 : 0}">|</span></div>` },
  { id: 's15', dur: 1.6, place: 'inn', set: 'brawl', a: 'brawl', push: .1, pre: .4, js: "W.act('slam')" },
  { id: 's16', dur: 1.6, place: 'inn', set: 'brawl', a: 'brawl2', push: .1, pre: .4, js: "W.act('hit1');W.act('swing')" },
  { id: 's17', dur: 2.2, place: 'inn', set: 'maud', a: 'maud', push: .4, js: "W.act('maudstill')" },
  { id: 's18', dur: 7.6, place: 'inn', set: 'burning', a: 'burn', push: -.12, html: (t) => (t < .5 ? `<div class="w" style="opacity:${1 - t * 2}"></div>` : '') },
  { id: 's19', dur: 4.6, place: 'river', set: 'raft', js0: "W.act('light')", a: 'raftFar', push: .12, html: line('The dice decide', .5) },
  { id: 's20', dur: 3.2, place: 'meadow', set: 'ridge', a: 'lookup', push: .06, html: line('The world remembers', .4) },
  { id: 's21', dur: 3.7, place: 'wood', set: 'stand', js0: "W.act('white',1);W.act('frost',1)", a: 'stand', push: .1, pre: 1.6 },
  { id: 's22', dur: 4.6, place: 'wood', set: 'camp', a: 'camp', push: .1, html: (t, d) => fade(t, d, 0, .5) },
  { id: 's23', dur: 5.2, q: 'beat=boot&dice=20', roll: 'bold', go: 1, pre: .25 },
  { id: 's24', dur: 6.4, place: 'ravine', set: 'after', a: 'sky', push: .05, html: (t, d) => `<div class="k" style="opacity:.35"></div>${t < .6 ? `<div class="w" style="opacity:${1 - t / .6}"></div>` : ''}<div class="t" style="opacity:${Math.min(1, t / .5)}"><small>The</small>Twentieth<br>Face</div><div class="u" style="opacity:${Math.max(0, Math.min(1, (t - 1.2) / .6))}">One player. One die. No rules to learn first.<br><b>Free, in your browser: mchoi95.github.io/the-twentieth-face</b></div>` + fade(t, d, 0, 1) },
];
let T = 0; for (const s of SHOTS) { s.t0 = +T.toFixed(3); T += s.dur; } export const LENGTH = T;
// put the words of each spoken line at the bottom, for anyone watching with the sound off
export const lines = (find) => { const L = VO.map(([id, t, w, q]) => ({ ...find(w, q), w, t: SHOTS.find((s) => s.id === id).t0 + t })); for (const s of SHOTS) { const h = s.html; s.html = (t, d) => { const g = s.t0 + t, l = L.find((x) => g >= x.t - .05 && g < x.t + x.len + .15); return (h ? h(t, d) : '') + (l ? `<div class="s ${l.w}">${l.text}</div>` : ''); }; } return L; };
