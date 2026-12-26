// Small puppeteer: poses are {bone:[x,y,z] degrees}; layers blend with springs so nothing snaps.
import { T } from './ink.js';
const R = Math.PI / 180;
export class Puppet {
  constructor(fig) { this.f = fig; this.B = fig.B; this.a = {}; this.goal = {}; this.sp = 6; this.life = null; for (const n in this.B) this.a[n] = [0, 0, 0, 0, 0, 0]; this.off = {}; this.clip = null; }
  pose(p, sp = 6) { this.goal = p; this.sp = sp; }
  play(keys, done) { this.clip = { keys, t: 0, i: 0, done }; } // keys: [[time, pose, speed], ...]
  tick(dt, t) {
    if (this.clip) { const c = this.clip; c.t += dt; while (c.i < c.keys.length && c.t >= c.keys[c.i][0]) { const k = c.keys[c.i++]; if (typeof k[1] === 'function') k[1](); else { this.goal = k[1]; this.sp = k[2] || 6; } } if (c.i >= c.keys.length) { this.clip = null; c.done?.(); } }
    const add = this.life ? this.life(t, dt) : null, n = Math.ceil(dt / .012), h = dt / n;
    for (const b in this.a) { const a = this.a[b], g = this.goal[b] || [0, 0, 0], w = this.sp; for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { a[k + 3] += ((g[k] - a[k]) * w * w - 1.7 * w * a[k + 3]) * h; a[k] += a[k + 3] * h; } const x = add?.[b]; this.B[b].rotation.set((a[0] + (x ? x[0] : 0)) * R, (a[1] + (x ? x[1] : 0)) * R, (a[2] + (x ? x[2] : 0)) * R, 'YXZ'); }
    if (this.goalP) { const r = this.B.root; r.position.lerp(this.goalP, 1 - Math.exp(-dt * (this.pv || 4))); }
  }
}
