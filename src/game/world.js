// A place: its own scene, its own people, its own air. Every chapter's set is built on this.
import { T, U, inkMat, skyMesh, waterMat } from '../engine/ink.js';
import { prop, many, figure, mesh, geo } from '../engine/load.js';
import { fire, motes, eyes, flame, rain } from '../engine/fx.js';
import { Puppet } from '../engine/pose.js';
import { P, K } from './poses.js';
export { T, U, geo, inkMat, prop, many, figure, mesh, fire, motes, eyes, flame, rain, waterMat };
const ease = (k) => k * k * (3 - 2 * k), DAY = { sky: [.035, .05, .07], rim: [.16, .24, .32], fogLo: [.0015, .002, .003], fogHi: [.028, .042, .058], glowC: [17, 62, -34], glow: 1, fogH: 30, soft: 3 };
export const face = (x, z, tx, tz) => Math.atan2(tx - x, tz - z);
export const nz = (x, z) => Math.sin(x * .31 + z * .17) * .5 + Math.sin(x * .13 - z * .37 + 2) * .5 + Math.sin(x * .83 + z * .61 + 1) * .18 + Math.sin(x * 1.7 - z * 1.3) * .07;
export const rnd = (s) => { let r = s; return () => (r = (r * 16807) % 2147483647) / 2147483647; };
export class World {
  constructor(stage, G, shots) { this.stage = stage; this.G = G; this.scene = new T.Scene(); this.A = {}; this.shots = shots; this.moves = []; this.ticks = []; this.timers = []; this.px = []; this.flash = 0; this.hflash = 0; this.itAt = new T.Vector3(0, 2, -2); this.meAt = new T.Vector3(-.6, 1.5, 1.8); this.SETS = {}; this.ACTS = {}; this.airNow = null; this.t = 0; }
  get L() { return this.stage.lights; }
  add(o, x = 0, y = 0, z = 0, ry = 0, s = 1, rx = 0, rz = 0) { o.position.set(x, y, z); o.rotation.set(rx, ry, rz, 'YXZ'); if (Array.isArray(s)) o.scale.set(...s); else o.scale.setScalar(s); this.scene.add(o); return o; }
  async prop(n, m, ...a) { return this.add(await prop(n, m instanceof T.Material ? m : inkMat(m || {})), ...a); }
  async many(n, m, list) { const o = await many(n, list, m instanceof T.Material ? m : inkMat(m || {})); this.scene.add(o); return o; }
  // open ground: size, how many squares, a height for every x and z
  land(w, d, seg, fn, o = {}) { const g = new T.PlaneGeometry(w, d, seg, Math.round(seg * d / w)).rotateX(-Math.PI / 2), P = g.attributes.position; for (let i = 0; i < P.count; i++) P.setY(i, fn(P.getX(i) + (o.x || 0), P.getZ(i) + (o.z || 0))); g.computeVertexNormals(); const m = new T.Mesh(geo(g, o.alb ?? .6, o.h ?? 0), inkMat(o.mat || {})); return this.add(m, o.x || 0, 0, o.z || 0); }
  shape(g, o = {}, ...a) { return this.add(new T.Mesh(geo(g, o.alb ?? .8, o.h ?? 0, o.glow || 0), o.m || inkMat(o.mat || {})), ...a); }
  sun(p, at, c, k, fov = 50) { const L = this.L[0]; this.light(0, p, c, k * new T.Vector3(...p).distanceToSquared(new T.Vector3(...at))); this.stage.shAt.set(...at); this.stage.shCam.fov = fov; this.stage.shCam.near = 2; this.stage.shCam.far = 140; this.stage.shCam.updateProjectionMatrix(); return L; }
  sky() { const s = skyMesh(); this.scene.add(s); return s; }
  motes(n, o) { const m = motes(n, o); this.scene.add(m); this.px.push(m); return m; }
  fire(s, x, y, z) { const f = fire(s); return this.add(f, x, y, z); }
  air(a = {}) { const d = { ...DAY, ...a }; U.uSky.value.set(...d.sky); U.uRim.value.set(...d.rim); U.uFogLo.value.set(...d.fogLo); U.uFogHi.value.set(...d.fogHi); U.uGlowC.value.set(...d.glowC); U.uGlow.value = d.glow; U.uFogH.value = d.fogH; U.uSoft.value = d.soft; }
  light(i, p, c, k, fl = 0) { const l = this.L[i]; if (p) l.p.set(...p); if (c) l.c.set(...c); l.i = l.want = k; l.flick = fl; }
  dim(i, k, sp = 3) { this.L[i].want = k; this.L[i].sp = sp; }
  async actor(id, n, o = {}) { // o: scale, eyes, life
    const f = await figure(n, inkMat({ alb: 1, ...(o.mat || {}) })); this.scene.add(f); const a = { id, o: f, B: f.B, s: o.s || 1, p: new Puppet(f), walk: 0, wk: 0, still: 0, seed: this.seed = (this.seed || 0) + 1.7, rig: o.rig || (n === 'skerrick' ? 'k' : 'h') }; f.scale.setScalar(a.s); a.p.life = (t, dt) => this.life(a, t, dt, o.life); if (o.eyes) { a.eyes = eyes(...o.eyes.e); a.eyes.position.set(...o.eyes.at); f.B.head.add(a.eyes); } this.A[id] = a; return a;
  }
  life(a, t, dt, extra) {
    const q = t + a.seed, l = {}, add = (b, x, y = 0, z = 0) => { if (!a.B[b]) return; const v = l[b] ??= [0, 0, 0]; v[0] += x; v[1] += y; v[2] += z; }; a.wk += ((a.walk ? 1 : 0) - a.wk) * Math.min(1, (dt || .016) * 6); if (a.wk > .01) a.ph = (a.ph || 0) + (dt || .016) * (a.walk || 7);
    if (a.rig === 'k') { const e = a.ear ??= { up: 8, g: 8 }; e.up += (e.g - e.up) * Math.min(1, (dt || .016) * 9); const tw = Math.max(0, Math.sin(q * 2.3) * Math.sin(q * .77) - .6) * 60; add('chest', Math.sin(q * 2.6) * 2); add('head', Math.sin(q * 1.3) * 3, Math.sin(q * .8) * 6, Math.sin(q * .6) * 4); add('earL1', 0, 0, e.up + tw + Math.sin(q * 1.9) * 3); add('earL2', 0, 0, e.up * .7 + Math.sin(q * 2.4) * 5); add('earR1', 0, 0, -e.up + Math.sin(q * 1.7) * 3); add('earR2', 0, 0, -e.up * .7 + Math.sin(q * 2.2) * 5); add('bag', Math.sin(q * 2.6) * 3); if (a.wk > .01) { const s = Math.sin(a.ph * 2.2) * 45 * a.wk; add('legL', s); add('legR', -s); } }
    else { const b = Math.sin(q * 1.7), w = Math.sin(q * .9); add('chest', b * 1.2); add('spine', b * .5); add('head', -b * .8, w * 2); add('armL', b); add('armR', b); add('cl1', 2 + w * 1.5); add('cl2', w * 3 + 2, 0, Math.sin(q * .7) * 2); add('cl3', Math.sin(q * 1.1 + 1) * 5 + 3, 0, Math.sin(q * .8 + 2) * 3); if (a.wk > .01) { const s = Math.sin(a.ph), c = Math.cos(a.ph), k = a.wk; add('thighL', s * 26 * k); add('thighR', -s * 26 * k); add('shinL', Math.max(0, c) * 38 * k); add('shinR', Math.max(0, -c) * 38 * k); add('armL', -s * 14 * k); add('armR', s * 14 * k); add('cl2', 10 * k); } }
    extra?.(add, q, a); return l;
  }
  pose(id, n, sp = 6) { const a = this.A[id]; if (!a) return; a.p.pose(typeof n === 'string' ? (a.rig === 'k' ? K[n] || {} : a.poses?.[n] || P[n] || {}) : n, sp); if (sp >= 90) for (const b in a.p.a) { const g = a.p.goal[b] || [0, 0, 0]; for (let k = 0; k < 3; k++) { a.p.a[b][k] = g[k]; a.p.a[b][k + 3] = 0; } } }
  move(o, to, dur = 1, fn) { this.moves = this.moves.filter((m) => m.o !== o); const f = { x: o.position.x, y: o.position.y, z: o.position.z, r: o.rotation.y }; let r = to.r ?? f.r; while (r - f.r > Math.PI) r -= 6.2832; while (r - f.r < -Math.PI) r += 6.2832; const e = { x: to.x ?? f.x, y: to.y ?? f.y, z: to.z ?? f.z, r }; if (dur <= 0) { o.position.set(e.x, e.y, e.z); o.rotation.y = e.r; fn?.(); return; } this.moves.push({ o, f, e, t: 0, dur, fn, lin: to.lin, hop: to.hop || 0 }); }
  // stand someone somewhere, looking at a point: at('bet', x, z, [tx, tz], pose)
  at(id, x, z, look, pose, y = 0) { const a = this.A[id]; if (!a) return; a.o.visible = true; a.walk = 0; this.move(a.o, { x, y, z, r: look == null ? undefined : typeof look === 'number' ? look : face(x, z, look[0], look[1]) }, 0); if (pose) this.pose(id, pose, 99); a.eyes && (a.eyes.want = 1); }
  go(id, x, z, dur = 1.5, look, o = {}) { const a = this.A[id], q = a.o.position, r = face(q.x, q.z, x, z); a.walk = o.sp || 7; this.move(a.o, { x, y: o.y, z, r, lin: 1 }, dur, () => { a.walk = 0; if (look != null) this.move(a.o, { r: typeof look === 'number' ? look : face(x, z, look[0], look[1]) }, .35); o.fn?.(); }); a.o.rotation.y = a.o.rotation.y; }
  turn(id, look, d = .4) { const o = this.A[id].o; this.move(o, { r: typeof look === 'number' ? look : face(o.position.x, o.position.z, look[0], look[1]) }, d); }
  hide(...ids) { ids.forEach((i) => { if (this.A[i]) this.A[i].o.visible = false; }); }
  ears(v) { const a = this.A.sk; if (a) (a.ear ??= { up: v, g: v }).g = v; }
  lids(v, id = 'sk') { const a = this.A[id]; if (a?.eyes) a.eyes.want = v; }
  after(s, fn) { this.timers.push([this.t + s, fn]); }
  act(n, ...a) { return this.ACTS[n]?.call(this, ...a); }
  setTo(n) { this.moves.length = 0; this.timers.length = 0; for (const l of this.L) { l.i = l.want = 0; l.flick = 0; } this.stage.shOn = true; Object.assign(this.stage.shCam, { fov: 100, near: .3, far: 60 }); this.stage.shCam.updateProjectionMatrix(); this.air(this.mood); for (const i in this.A) this.A[i].o.visible = false; this.flash = this.hflash = 0; this.reset?.(); this.now = n; this.SETS[n]?.call(this); }
  doBlaze() {}
  update(dt, t) {
    this.t = t; for (let i = this.timers.length - 1; i >= 0; i--) if (t >= this.timers[i][0]) { const [, f] = this.timers.splice(i, 1)[0]; f(); }
    for (let i = this.moves.length - 1; i >= 0; i--) { const m = this.moves[i]; if (!m) continue; m.t += dt; const u = Math.min(1, m.t / m.dur), k = m.lin ? u : ease(u), kr = m.lin ? ease(Math.min(1, u * 4)) : k; m.o.position.set(m.f.x + (m.e.x - m.f.x) * k, m.f.y + (m.e.y - m.f.y) * k + m.hop * 4 * u * (1 - u), m.f.z + (m.e.z - m.f.z) * k); m.o.rotation.y = m.f.r + (m.e.r - m.f.r) * kr; if (m.t >= m.dur) { const j = this.moves.indexOf(m); if (j >= 0) this.moves.splice(j, 1); m.fn?.(); } }
    for (const i in this.A) { const a = this.A[i]; if (!a.o.visible) continue; if (!a.still) a.p.tick(dt, t); a.eyes?.tick(dt, t); }
    this.flash = Math.max(0, this.flash - dt * 3.2); this.hflash = Math.max(0, this.hflash - dt * 2.6); if (this.foe) this.foe.o.material.uniforms.uFlash.value = Math.min(.85, this.flash); if (this.A.hero) this.A.hero.o.material.uniforms.uFlash.value = Math.min(.7, this.hflash);
    for (const l of this.L) if (l.want != null && l.want !== l.i) { l.i += (l.want - l.i) * Math.min(1, dt * (l.sp || 3)); if (Math.abs(l.i - l.want) < .002) l.i = l.want; }
    for (const f of this.ticks) f(dt, t); const px = this.stage.main.height / (2 * Math.tan(this.stage.cam.fov / 114.6)); this.px.forEach((m) => { m.material.uniforms.px.value = px; });
  }
  free() { this.scene.traverse((o) => { if (o.isMesh || o.isPoints) { o.geometry.dispose(); o.material.dispose?.(); } }); }
}
// props that people carry
export async function kit(W) { // the two who are always there: you, and him
  const hero = await W.actor('hero', 'hero'); const pike = await prop('pike', inkMat({ alb: 1.1 })); hero.B.handR.add(pike); pike.position.set(0, -.04, .02); pike.visible = false; W.pike = pike;
  const sk = await W.actor('sk', 'skerrick', { eyes: { e: [.086, .0215, [7, 4.6, 1.2]], at: [0, .078, .1] } }); const bm = inkMat({ alb: 1 }); W.skBoots = []; for (const n of ['footL', 'footR']) { const b = await prop('boot', bm); b.scale.setScalar(.92); b.position.set(0, -.08, -.02); sk.B[n].add(b); W.skBoots.push(b); } W.boots = (a) => W.skBoots.forEach((b, i) => { b.visible = a > i; });
}
