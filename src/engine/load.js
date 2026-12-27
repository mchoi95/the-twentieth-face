import { T, inkMat } from './ink.js';
const cache = {};
export async function mesh(name) { return cache[name] ??= (async () => {
  const b = await (await fetch(`assets/mesh/${name}.bin`)).arrayBuffer(), dv = new DataView(b), hl = dv.getUint32(4, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, hl))); let o = 8 + hl; const n = H.n, al = (x) => (x + 3) & ~3;
  const p = new Uint16Array(b, o, n * 4); o += al(n * 8); const N = new Int8Array(b, o, n * 4); o += n * 4; const c = new Uint8Array(b, o, n * 4); o += n * 4; const si = new Uint8Array(b, o, n * 4); o += n * 4; const sw = new Uint8Array(b, o, n * 4); o += n * 4; const ix = H.i32 ? new Uint32Array(b, o, H.t * 3) : new Uint16Array(b, o, H.t * 3);
  const P = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) P[i * 3 + k] = H.lo[k] + p[i * 4 + k] / 65535 * (H.hi[k] - H.lo[k]);
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); const N3 = new Int8Array(n * 4); N3.set(N); g.setAttribute('normal', new T.InterleavedBufferAttribute(new T.InterleavedBuffer(N3, 4), 3, 0, true)); g.setAttribute('ink', new T.BufferAttribute(c, 4, true)); g.setAttribute('skinIndex', new T.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(sw, 4, true)); g.setIndex(new T.BufferAttribute(ix, 1)); g.computeBoundingSphere(); return { g, bones: H.bones };
})(); }
export async function prop(name, mat) { const { g } = await mesh(name); const m = new T.Mesh(g, mat || inkMat()); return m; }
export async function many(name, list, mat) { const { g } = await mesh(name); const m = new T.InstancedMesh(g, mat || inkMat(), list.length), o = new T.Object3D(); list.forEach((l, i) => { o.position.set(l[0], l[1], l[2]); o.rotation.set(l[4] || 0, l[3] || 0, l[5] || 0, 'YXZ'); if (Array.isArray(l[6])) o.scale.set(...l[6]); else o.scale.setScalar(l[6] || 1); o.updateMatrix(); m.setMatrixAt(i, o.matrix); }); m.frustumCulled = false; return m; }
export async function figure(name, mat) {
  const { g, bones } = await mesh(name); const bs = bones.map(([n]) => { const b = new T.Bone(); b.name = n; return b; }), B = {};
  bones.forEach(([n, p, x, y, z], i) => { B[n] = bs[i]; if (p >= 0) { bs[p].add(bs[i]); const q = bones[p]; bs[i].position.set(x - q[2], y - q[3], z - q[4]); } else bs[i].position.set(x, y, z); bs[i].userData.rest = bs[i].position.clone(); });
  const m = new T.SkinnedMesh(g, mat || inkMat()); const root = bs[0]; m.add(root); m.updateMatrixWorld(true); m.bind(new T.Skeleton(bs)); m.frustumCulled = false; m.B = B; return m;
}
// any plain shape, made ready for the ink: how pale it is, which way the strokes run, how much it glows
export function geo(g, alb = .7, h = 0, glow = 0, fn) { if (g.index && fn?.flat) g = g.toNonIndexed(); const n = g.attributes.position.count, c = new Float32Array(n * 4); for (let i = 0; i < n; i++) { c[i * 4] = alb; c[i * 4 + 1] = 1; c[i * 4 + 2] = h / 8; c[i * 4 + 3] = glow; } g.setAttribute('ink', new T.BufferAttribute(c, 4)); return g; }
