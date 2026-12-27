import { real } from './clock.js';
// Everything you hear. All sound is made ahead of time; this only mixes it.
const A = { ctx: null, buf: {}, vol: { music: .8, sfx: .9, voice: 1 }, voiceOn: true }; let meta = {}, vmeta = {}, cur = null, amb = {}, vo = null, layers = {}; const level = { duck: 1, lp: 20000, all: 1 }; let held = null, trying = false; const shut = () => held && !trying;
export const audio = A; const now = () => A.ctx.currentTime;
export async function initMeta() { [meta, vmeta] = await Promise.all(['assets/audio/index.json', 'assets/voice/index.json'].map((u) => fetch(u).then((r) => r.json()).catch(() => ({})))); }
const touch = matchMedia('(pointer: coarse)').matches || navigator.maxTouchPoints > 0; let away = false, watching = false;
export function unlock() { if (A.ctx) { wake(); return; } build(); if (!watching) { watching = true; watch(); } }
function build() {
  try { if (navigator.audioSession) { navigator.audioSession.type = 'auto'; navigator.audioSession.type = 'playback'; } } catch { /* older phones */ }
  const c = A.ctx = new (window.AudioContext || window.webkitAudioContext)({ latencyHint: 'interactive' }); const out = c.createDynamicsCompressor(); out.threshold.value = -9; out.knee.value = 8; out.ratio.value = 9; out.attack.value = .004; out.release.value = .2; A.all = c.createGain(); A.all.gain.value = level.all; out.connect(A.all); A.all.connect(c.destination); A.out = out;
  const g = (v, to = out) => { const n = c.createGain(); n.gain.value = v; n.connect(to); return n; }; A.bus = { sfx: g(A.vol.sfx), voice: g(A.vol.voice * 1.5), amb: g(.7), mvol: g(A.vol.music) }; A.lp = c.createBiquadFilter(); A.lp.type = 'lowpass'; A.lp.frequency.value = level.lp; A.lp.connect(A.bus.mvol); A.bus.amb.disconnect(); A.bus.amb.connect(A.lp); A.duck = g(level.duck, A.lp); A.bus.music = g(1, A.duck); resume();
  c.addEventListener?.('statechange', () => { if (c === A.ctx && c.state !== 'running' && !document.hidden && !shut()) { away = true; resume(); } }); // a phone call, an alarm, somebody else's music
}
const resume = () => { try { A.ctx.resume()?.catch?.(() => {}); } catch { /* a tap will try again */ } };
// Phones take the sound away when you leave, and do not always give it back: some refuse to resume, and some say that it is playing when it is not.
// So on the way back it is asked for nicely, and then at the first real tap it is thrown away and built again, with everything carrying on from where it was.
function wake() { if (shut()) return; if (away) { away = false; rebuild(); } else if (A.ctx.state !== 'running') { resume(); check(); } }
function check(ms = 500) { const c = A.ctx, t = c.currentTime; real(() => { if (c === A.ctx && !document.hidden && !shut() && (c.state !== 'running' || c.currentTime === t)) away = true; }, ms); }
function watch() {
  const back = () => { if (document.hidden) return; if (touch) away = true; if (shut()) return; resume(); check(); };
  document.addEventListener('visibilitychange', () => { if (document.hidden) { try { A.ctx.suspend()?.catch?.(() => {}); } catch { /* already gone */ } } else back(); }); addEventListener('pageshow', (e) => { if (e.persisted) back(); });
  for (const e of ['touchend', 'click', 'keydown', 'mousedown']) addEventListener(e, wake, { capture: true, passive: true }); // the ones a phone accepts as a real tap
}
// A pause: everything fades and stops, and the line being spoken is kept with its place in it.
const all = (v) => { level.all = v; A.all.gain.setTargetAtTime(v, now(), .03); }, still = () => real(() => { if (shut()) try { A.ctx.suspend()?.catch?.(() => {}); } catch { /* already still */ } }, 180);
export function hold(on, tapped) {
  if (!A.ctx || on === !!held) return; if (on) { held = { v: vo && { b: vo.b, p: place(vo, A.ctx) } }; const v = vo; vo = null; if (v) { v.s.onended = null; try { v.s.stop(now() + .15); } catch { /* already over */ } } all(0); still(); return; }
  const h = held; held = null; trying = false; if (tapped) wake(); else resume(); all(1); if (h.v && h.v.p < h.v.b.duration - .05) voice(h.v.b, h.v.p); else if (level.duck < 1 && h.v) duck(1, .4); check();
}
// While the settings are open the music plays, so that you can hear what the sliders do.
export function sample(on) { if (!held || !A.ctx || trying === on) return; if (on) { trying = true; resume(); all(1); A.duck.gain.setTargetAtTime(1, now(), .1); check(); } else { const v = vo; vo = null; if (v) { v.s.onended = null; try { v.s.stop(now() + .1); } catch { /* already over */ } } trying = false; A.duck.gain.setTargetAtTime(level.duck, now(), .1); all(0); still(); } }
export async function hear(who, text) { const b = await load(key(who + '|' + text), 'voice'); if (!b || !trying) return; const d = level.duck, v = vo; if (v) { v.s.onended = null; try { v.s.stop(); } catch { /* already over */ } } voice(b); level.duck = d; }
// where a sound had got to, so that a new one can start from the same place
const place = (o, old) => { const p = Math.max(0, o.off + old.currentTime - o.at), l = o.m?.loop; return l && p > .2 + l ? .2 + (p - .2) % l : p; };
function rebuild() {
  const old = A.ctx, c0 = cur, v0 = vo, a0 = amb; const cp = c0 && place(c0, old), vp = v0 && place(v0, old), two = layers.fight2 && layers.on; vo = null; build(); const t = now() + .03; try { old.close()?.catch?.(() => {}); } catch { /* already closed */ }
  const fade = () => { const g = A.ctx.createGain(); g.gain.value = 0; g.gain.setTargetAtTime(1, t, .08); return g; };
  amb = {}; for (const n in a0) { const o = a0[n], g = A.ctx.createGain(); g.gain.value = 0; g.gain.setTargetAtTime(o.v, t, .2); g.connect(A.bus.amb); amb[n] = { b: o.b, v: o.v, g, s: loopNode(o.b, meta['a_' + n], g, t) }; }
  cur = null; layers = {}; if (c0) { if (c0.m?.loop || cp < c0.b.duration) { const g = fade(); g.connect(A.bus.music); cur = { ...c0, g, at: t, off: cp, s: [loopNode(c0.b, c0.m, g, t, cp)] }; if (c0.b2) { const h = A.ctx.createGain(); h.gain.value = two ? 1 : 0; h.connect(g); layers = { fight2: h, on: two }; cur.s.push(loopNode(c0.b2, meta.m_fight2, h, t, cp)); } } } else if (A.want) { const w = A.want; A.want = null; music(w); }
  if (v0 && vp < v0.b.duration - .05) voice(v0.b, vp); else level.duck < 1 && v0 && duck(1, .4);
  check();
}
export async function load(n, dir = 'audio') { const k = dir + '/' + n; let c; return A.buf[k] ??= fetch(`assets/${dir}/${n}.m4a`).then((r) => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then((b) => new Promise((y, x) => { c = A.ctx; c.decodeAudioData(b, y, x)?.catch?.(() => {}); })).catch(() => { delete A.buf[k]; return c && c !== A.ctx ? load(n, dir) : null; }); }
export const preload = (l, d) => Promise.all(l.map((n) => load(n, d)));
export async function sfx(n, o = {}) { if (!A.ctx || shut()) return null; const b = await load(n); if (!b) return null; const s = A.ctx.createBufferSource(); s.buffer = b; s.playbackRate.value = o.rate || 1; const g = A.ctx.createGain(); g.gain.value = o.gain ?? 1; let t = g; if (o.pan && A.ctx.createStereoPanner) { const p = A.ctx.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, o.pan)); g.connect(p); t = p; } s.connect(g); t.connect(A.bus.sfx); if (o.loop) s.loop = true; s.start(); return { stop(f = .08) { try { g.gain.setTargetAtTime(0, now(), f); s.stop(now() + f * 6); } catch { /* it went with the old one */ } }, g }; }
function loopNode(b, m, g, t0, off = 0) { const s = A.ctx.createBufferSource(); s.buffer = b; if (m?.loop) { s.loop = true; s.loopStart = .2; s.loopEnd = .2 + m.loop; } s.connect(g); s.start(t0, off); return s; }
let token = 0;
export async function music(n, fade = 1.5) {
  if (!A.ctx || A.want === n) return; A.want = n; const me = ++token; if (n === 'fight2' && layers.fight2) { layers.on = true; layers.fight2.gain.setTargetAtTime(1, now(), .5); return; }
  const b = n ? await load('m_' + n) : null, b2 = n === 'fight' ? await load('m_fight2') : null; if (me !== token) return; const old = cur, t = now() + .05; if (old) { old.g.gain.cancelScheduledValues(t); old.g.gain.setTargetAtTime(0, t, Math.max(.02, fade / 3)); old.s.forEach((s) => s.stop(t + fade * 2 + .2)); } cur = null; layers = {}; if (!b) return;
  const g = A.ctx.createGain(); g.gain.value = 0; g.gain.setTargetAtTime(1, t, meta['m_' + n]?.loop ? Math.max(.02, fade / 3) : .02); g.connect(A.bus.music); cur = { n, g, b, b2, m: meta['m_' + n], at: t, off: 0, s: [loopNode(b, meta['m_' + n], g, t)] }; if (b2) { const h = A.ctx.createGain(); h.gain.value = 0; h.connect(g); layers.fight2 = h; cur.s.push(loopNode(b2, meta.m_fight2, h, t)); }
}
export async function ambience(n, v = 1) { if (!A.ctx) return; const b = await load('a_' + n); if (!b) return; if (!amb[n]) { const g = A.ctx.createGain(); g.gain.value = 0; g.connect(A.bus.amb); amb[n] = { b, g, s: loopNode(b, meta['a_' + n], g, now()) }; } amb[n].v = v; amb[n].g.gain.setTargetAtTime(v, now(), .5); }
export function duck(v, t = .15) { level.duck = v; if (A.ctx) A.duck.gain.setTargetAtTime(v, now(), t); }
export function muffle(on, t = .12) { level.lp = on ? 320 : 20000; if (A.ctx) A.lp.frequency.setTargetAtTime(on ? 320 : 20000, now(), t); }
export function key(t) { let h = 0x811c9dc5; for (const c of new TextEncoder().encode(t)) h = Math.imul(h ^ c, 0x01000193) >>> 0; return h.toString(16).padStart(8, '0'); }
export const voiceLen = (w, t) => vmeta[key(w + '|' + t)] || 0;
export function hush() { if (held) held.v = null; if (vo) { const v = vo; vo = null; try { v.g.gain.setTargetAtTime(0, now(), .03); v.s.stop(now() + .2); } catch { /* already over */ } } duck(1, .4); }
export function warm(l) { if (A.ctx && A.voiceOn) l.forEach(({ who, text }) => { const k = key(who + '|' + text); if (vmeta[k]) load(k, 'voice'); }); }
function voice(b, off = 0) { const s = A.ctx.createBufferSource(), g = A.ctx.createGain(); s.buffer = b; s.connect(g); g.connect(A.bus.voice); duck(.42, .12); s.start(0, off); const v = vo = { s, g, b, at: now(), off }; s.onended = () => { if (vo === v) { vo = null; duck(1, .5); } }; }
export async function speak(who, text) { hush(); const k = key(who + '|' + text); if (!A.ctx || !A.voiceOn || !vmeta[k]) return 0; const b = await load(k, 'voice'); if (!b) return 0; if (held) held.v = { b, p: 0 }; else voice(b); setTimeout(() => { if (A.buf['voice/' + k]) delete A.buf['voice/' + k]; }, 60000); return b.duration; }
export function setVol(k, v) { A.vol[k] = v; if (!A.ctx) return; if (k === 'music') A.bus.mvol.gain.value = v; if (k === 'sfx') A.bus.sfx.gain.value = v; if (k === 'voice') A.bus.voice.gain.value = v * 1.5; }
