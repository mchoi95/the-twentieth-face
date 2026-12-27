// A wave as tall as a cathedral, drawn in the same strokes as everything else. Held, it is glass. Let go, it falls.
import { T, U, FOG, HATCH } from './ink.js';
const PROF = [[-84, -1], [-62, .6], [-47, 5], [-39.5, 13], [-36, 22], [-32, 30], [-25, 36], [-16, 38], [-8.5, 35.6], [-4.6, 31], [-4.4, 26.6]];
export function wave(o = {}) {
  const c = new T.CatmullRomCurve3(PROF.map(([z, y]) => new T.Vector3(0, y, z))), NV = 90, NX = 150, W = o.w || 190, P = [], UV = [], I = []; const L = c.getLength();
  for (let j = 0; j <= NV; j++) { const q = c.getPointAt(j / NV); for (let i = 0; i <= NX; i++) { const u = i / NX * 2 - 1, x = u * W; const k = 1 - .3 * u * u + .035 * Math.sin(u * 19) + .02 * Math.sin(u * 47 + 1), bend = -26 * u * u; P.push(x, q.y * k, q.z + bend * (1 - .3 * j / NV) + Math.sin(u * 31) * .9 * (j / NV) ** 4); UV.push(x, j / NV); } }
  for (let j = 0; j < NV; j++) for (let i = 0; i < NX; i++) { const a = j * (NX + 1) + i; I.push(a, a + 1, a + NX + 1, a + 1, a + NX + 2, a + NX + 1); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('q', new T.Float32BufferAttribute(UV, 2)); g.setIndex(I); g.computeVertexNormals();
  const m = new T.Mesh(g, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { ...U, uFall: { value: 0 }, uK: { value: 1 }, uSun: { value: new T.Vector3(...(o.sun || [1, .8, .5])) }, uGo: { value: 0 } }, vertexShader: `attribute vec2 q; varying vec2 v; varying vec3 vW,vN; uniform float uFall,uTime,uGo; void main(){ v=q; vec3 p=position; float f=uFall; float lip=smoothstep(.45,1.,q.y); p.z+=f*f*46.*smoothstep(0.,.5,q.y)+f*26.; p.y*=1.-f*f*(.35+.6*lip); p.y+=uGo*(.35*sin(q.x*.23+uTime*3.)+.2*sin(q.x*.61-uTime*5.))*q.y; vec4 w=modelMatrix*vec4(p,1.); vW=w.xyz; vN=normal; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `precision highp float; varying vec2 v; varying vec3 vW,vN; uniform vec3 uSun; uniform float uK,uFall,uGo; ${FOG} ${HATCH}
void main(){ float run=uGo*uTime*.55; vec2 n=texture2D(uNoise,vec2(v.x*.013,v.y*1.4-run*.6)).xz; float n2=texture2D(uNoise,vec2(v.x*.05,v.y*3.2-run)).y; vec3 N=normalize(vN),V=normalize(cameraPosition-vW); if(dot(N,V)<0.) N=-N;
 float s=v.x*1.05+(n.x-.5)*9.+(n2-.5)*2.6+sin(v.y*7.+v.x*.06)*2.2; float s2=v.y*62.+(n.y-.5)*9.+v.x*.12;
 float thin=smoothstep(.42,.97,v.y); float face=.17+.30*n.x+.62*thin*thin; face*=.55+.75*n2; float rim=pow(1.-abs(dot(N,V)),2.2);
 float t=clamp(face+rim*.22,0.,.95); float c=strokes(s,clamp(t*.98,0.,.84)); float t2=clamp((t-.42)*1.2,0.,.55); c=max(c,t2>.01?strokes(s2,t2):0.);
 vec3 deep=vec3(.035,.13,.17),lite=vec3(.20,.62,.66); vec3 hue=mix(deep*2.1,lite,smoothstep(.15,.9,t)); hue=mix(hue,uSun,smoothstep(.72,1.,v.y)*.55);
 float fo=smoothstep(.915,.985,v.y+(n2-.5)*.13+(n.x-.5)*.05); float fm=smoothstep(.45,.6,texture2D(uNoise,vec2(v.x*.11,v.y*8.-run*2.)).x); fo=max(fo,fm*smoothstep(.72,1.,v.y)*.5);
 vec3 col=hue*(c*(.25+1.15*t)+.06*t); col=mix(col,vec3(.95,.98,1.)*mix(vec3(1.),uSun,.3)*(.1+.62*strokes(s*.7+s2*.25,.5)),fo*.9); col*=uK; col=applyFog(col,cameraPosition,vW); gl_FragColor=vec4(clamp(col*uDim,0.,60.),1.); }` }));
  m.frustumCulled = false; m.userData.noShadow = true; m.u = m.material.uniforms; return m;
}
