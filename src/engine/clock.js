// Time that can be stopped. Every timer in the story goes through here, so that a pause holds all of them exactly where they were.
export const real = window.setTimeout.bind(window); const unreal = window.clearTimeout.bind(window), now = () => performance.now(), T = new Map(); let n = 1e6, held = false;
const arm = (id, j) => { j.at = now(); j.h = real(() => { T.delete(id); j.f(...j.a); }, j.left); };
window.setTimeout = (f, ms, ...a) => { const id = ++n, j = { f, a, left: Math.max(0, +ms || 0) }; T.set(id, j); if (!held) arm(id, j); return id; };
window.clearTimeout = (id) => { const j = T.get(id); if (j) { unreal(j.h); T.delete(id); } else unreal(id); };
export function hold() { if (held) return; held = true; for (const j of T.values()) { unreal(j.h); j.left = Math.max(0, j.left - (now() - j.at)); } }
export function go() { if (!held) return; held = false; for (const [id, j] of T) arm(id, j); }
