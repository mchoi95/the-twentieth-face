// Everything you hear. All sound is made ahead of time; this only mixes it.
const A = { ctx: null, buf: {}, vol: { music: .8, sfx: .9, voice: 1 }, voiceOn: true }; let meta = {}, vmeta = {}, cur = null, amb = {}, vo = null, layers = {};
export const audio = A; const now = () => A.ctx.currentTime;
export async function initMeta() { [meta, vmeta] = await Promise.all(['assets/audio/index.json', 'assets/voice/index.json'].map((u) => fetch(u).then((r) => r.json()).catch(() => ({})))); }
export function unlock() {
  if (A.ctx) { A.ctx.resume(); return; } try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch { /* older phones */ }
  const c = A.ctx = new (window.AudioContext || window.webkitAudioContext)({ latencyHint: 'interactive' }); const out = c.createDynamicsCompressor(); out.threshold.value = -9; out.knee.value = 8; out.ratio.value = 9; out.attack.value = .004; out.release.value = .2; out.connect(c.destination); A.out = out;
  const g = (v, to = out) => { const n = c.createGain(); n.gain.value = v; n.connect(to); return n; }; A.bus = { sfx: g(A.vol.sfx), voice: g(A.vol.voice * 1.5), amb: g(.7), mvol: g(A.vol.music) }; A.lp = c.createBiquadFilter(); A.lp.type = 'lowpass'; A.lp.frequency.value = 20000; A.lp.connect(A.bus.mvol); A.bus.amb.disconnect(); A.bus.amb.connect(A.lp); A.duck = g(1, A.lp); A.bus.music = g(1, A.duck); c.resume(); const wake = () => { if (c.state !== 'running') c.resume(); }; addEventListener('pointerdown', wake); document.addEventListener('visibilitychange', () => { if (document.hidden) c.suspend(); else c.resume(); });
}
export async function load(n, dir = 'audio') { const k = dir + '/' + n; return A.buf[k] ??= fetch(`assets/${dir}/${n}.m4a`).then((r) => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then((b) => new Promise((y, x) => A.ctx.decodeAudioData(b, y, x))).catch(() => { delete A.buf[k]; return null; }); }
export const preload = (l, d) => Promise.all(l.map((n) => load(n, d)));
export async function sfx(n, o = {}) { if (!A.ctx) return null; const b = await load(n); if (!b) return null; const s = A.ctx.createBufferSource(); s.buffer = b; s.playbackRate.value = o.rate || 1; const g = A.ctx.createGain(); g.gain.value = o.gain ?? 1; let t = g; if (o.pan && A.ctx.createStereoPanner) { const p = A.ctx.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, o.pan)); g.connect(p); t = p; } s.connect(g); t.connect(A.bus.sfx); if (o.loop) s.loop = true; s.start(); return { stop(f = .08) { g.gain.setTargetAtTime(0, now(), f); s.stop(now() + f * 6); }, g }; }
function loopNode(b, m, g, t0) { const s = A.ctx.createBufferSource(); s.buffer = b; if (m?.loop) { s.loop = true; s.loopStart = .2; s.loopEnd = .2 + m.loop; } s.connect(g); s.start(t0); return s; }
let token = 0;
export async function music(n, fade = 1.5) {
  if (!A.ctx || A.want === n) return; A.want = n; const me = ++token; if (n === 'fight2' && layers.fight2) { layers.fight2.gain.setTargetAtTime(1, now(), .5); return; }
  const b = n ? await load('m_' + n) : null, b2 = n === 'fight' ? await load('m_fight2') : null; if (me !== token) return; const old = cur, t = now() + .05; if (old) { old.g.gain.cancelScheduledValues(t); old.g.gain.setTargetAtTime(0, t, Math.max(.02, fade / 3)); old.s.forEach((s) => s.stop(t + fade * 2 + .2)); } cur = null; layers = {}; if (!b) return;
  const g = A.ctx.createGain(); g.gain.value = 0; g.gain.setTargetAtTime(1, t, meta['m_' + n]?.loop ? Math.max(.02, fade / 3) : .02); g.connect(A.bus.music); cur = { n, g, s: [loopNode(b, meta['m_' + n], g, t)] }; if (b2) { const h = A.ctx.createGain(); h.gain.value = 0; h.connect(g); layers.fight2 = h; cur.s.push(loopNode(b2, meta.m_fight2, h, t)); }
}
export async function ambience(n, v = 1) { if (!A.ctx) return; const b = await load('a_' + n); if (!b) return; if (!amb[n]) { const g = A.ctx.createGain(); g.gain.value = 0; g.connect(A.bus.amb); amb[n] = { g, s: loopNode(b, meta['a_' + n], g, now()) }; } amb[n].g.gain.setTargetAtTime(v, now(), .5); }
export function duck(v, t = .15) { if (A.ctx) A.duck.gain.setTargetAtTime(v, now(), t); }
export function muffle(on, t = .12) { if (A.ctx) A.lp.frequency.setTargetAtTime(on ? 320 : 20000, now(), t); }
export function key(t) { let h = 0x811c9dc5; for (const c of new TextEncoder().encode(t)) h = Math.imul(h ^ c, 0x01000193) >>> 0; return h.toString(16).padStart(8, '0'); }
export const voiceLen = (w, t) => vmeta[key(w + '|' + t)] || 0;
export function hush() { if (vo) { const v = vo; vo = null; v.g.gain.setTargetAtTime(0, now(), .03); try { v.s.stop(now() + .2); } catch { /* already over */ } } duck(1, .4); }
export function warm(l) { if (A.ctx && A.voiceOn) l.forEach(({ who, text }) => { const k = key(who + '|' + text); if (vmeta[k]) load(k, 'voice'); }); }
export async function speak(who, text) { hush(); const k = key(who + '|' + text); if (!A.ctx || !A.voiceOn || !vmeta[k]) return 0; const b = await load(k, 'voice'); if (!b) return 0; const s = A.ctx.createBufferSource(), g = A.ctx.createGain(); s.buffer = b; s.connect(g); g.connect(A.bus.voice); duck(.42, .12); s.start(); const v = vo = { s, g }; s.onended = () => { if (vo === v) { vo = null; duck(1, .5); } }; setTimeout(() => { if (A.buf['voice/' + k]) delete A.buf['voice/' + k]; }, 60000); return b.duration; }
export function setVol(k, v) { A.vol[k] = v; if (!A.ctx) return; if (k === 'music') A.bus.mvol.gain.value = v; if (k === 'sfx') A.bus.sfx.gain.value = v; if (k === 'voice') A.bus.voice.gain.value = v * 1.5; }
