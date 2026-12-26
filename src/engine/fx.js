import { T, U, FOG } from './ink.js';
// Flames cut like a woodblock: hard edges, three flat colours.
export function flame(w = 1, h = 1.5, o = {}) {
  const c0 = o.c || [[2.6, .5, .08], [5, 1.9, .35], [8, 5.2, 2]]; const g = new T.PlaneGeometry(w, h); g.translate(0, h / 2, 0);
  const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, uniforms: { ...U, k: { value: 1 }, sd: { value: Math.random() * 50 }, c1: { value: new T.Vector3(...c0[0]) }, c2: { value: new T.Vector3(...c0[1]) }, c3: { value: new T.Vector3(...c0[2]) } },
    vertexShader: `varying vec2 v; void main(){ v=uv; vec3 c=(modelMatrix*vec4(0.,0.,0.,1.)).xyz; vec3 d=cameraPosition-c; d.y=0.; d=normalize(d); vec3 r=vec3(d.z,0.,-d.x); float sx=length(modelMatrix[0].xyz),sy=length(modelMatrix[1].xyz); vec3 p=c+r*position.x*sx+vec3(0.,position.y*sy,0.); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`,
    fragmentShader: `precision highp float; varying vec2 v; uniform float k,sd; uniform vec3 c1,c2,c3; uniform sampler2D uNoise; uniform float uTime,uStill;
void main(){ float t=uTime+sd; vec2 q=vec2((v.x-.5)*2.,v.y); float n=texture2D(uNoise,vec2(q.x*.21+sd,q.y*.34-t*.62)).y; float n2=texture2D(uNoise,vec2(q.x*.5-sd,q.y*.62-t*1.15)).x; float lean=(texture2D(uNoise,vec2(sd,t*.13)).z-.5)*.9*q.y; float x=abs(q.x+lean)+ (n2-.5)*.55*q.y; float body=1.05-q.y*1.25; float f=body*(.72+n*.75)-x*1.18-.10; f=min(f,(q.y+.02)*6.)*k+(k-1.)*.6; float e=fwidth(f)*1.1; float a=smoothstep(0.,e,f); vec3 c=c1; c=mix(c,c2,smoothstep(.17,.17+e,f)); c=mix(c,c3,smoothstep(.4,.4+e,f)); gl_FragColor=vec4(c*a,a); }` }));
  m.userData.noShadow = true; m.frustumCulled = false; return m;
}
export function fire(s = 1) { const g = new T.Group(); for (const [x, z, w, h] of [[0, 0, 1, 1.35], [-.17, .08, .62, .85], [.19, .05, .6, .95], [.03, .16, .5, .6]]) { const f = flame(w * s, h * s); f.position.set(x * s, .05 * s, z * s); g.add(f); } g.set = (k) => g.children.forEach((f) => { f.material.uniforms.k.value = k; }); return g; }
// points: sparks that rise, ash that falls. All motion lives in the shader.
export function motes(n, o) {
  const g = new T.BufferGeometry(), P = new Float32Array(n * 3), S = new Float32Array(n * 4); for (let i = 0; i < n; i++) { for (let k = 0; k < 3; k++) P[i * 3 + k] = Math.random(); for (let k = 0; k < 4; k++) S[i * 4 + k] = Math.random(); } g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('s', new T.BufferAttribute(S, 4));
  const m = new T.Points(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: { ...U, box: { value: new T.Vector3(...(o.box || [20, 14, 20])) }, at: { value: new T.Vector3(...(o.at || [0, 0, 0])) }, col: { value: new T.Vector3(...(o.col || [1, 1, 1])) }, size: { value: o.size || 1 }, k: { value: 1 }, hush: { value: new T.Vector4(0, -999, 0, 1) }, px: { value: 1 } },
    vertexShader: (o.rise ? `#define RISE\n` : '') + `attribute vec4 s; uniform vec3 box,at; uniform float uTime,size,px,uStill; uniform vec4 hush; varying float a; varying vec3 w3; void main(){ vec3 p; float t=uTime;
#ifdef RISE
 float life=fract(s.x+t*(.22+.3*s.y)); float r=(.12+life*.9*s.z)*box.x; float an=s.w*6.283+life*2.5*(s.y-.5); p=at+vec3(cos(an)*r+sin(t*1.7+s.x*40.)*.1*life,life*life*box.y*.4+life*box.y*.6*(.4+.6*s.y),sin(an)*r); a=(1.-life)*smoothstep(0.,.05,life)*(.5+.5*sin(t*30.*s.y+s.x*60.));
#else
 vec3 q=position; float sp=.35+.65*s.x; vec3 raw=q*box; raw.y-=t*sp; raw.x+=sin(t*.5+s.y*30.)*.5; raw.z+=cos(t*.37+s.z*30.)*.5; p=at+mod(raw-at*0.,box)-box*vec3(.5,0.,.5);
 float hh=smoothstep(hush.w,hush.w*.55,distance(p,hush.xyz)); vec3 q2=at+mod(position*box+vec3(s.y,s.z,s.x)*7.,box)-box*vec3(.5,0.,.5); if(hh>0.){ p=mix(p,q2,step(.5,hh)); } a=.35+.65*s.w;
#endif
 w3=p; vec4 mv=viewMatrix*vec4(p,1.); gl_Position=projectionMatrix*mv; float d=-mv.z; gl_PointSize=clamp(size*px*(.6+s.z)/d,1.,px*.028); a*=smoothstep(.3,1.2,d); }`,
    fragmentShader: `precision highp float; varying float a; varying vec3 w3; uniform vec3 col; uniform float k; uniform sampler2D uSh; ${o.rise ? '' : `uniform vec3 uLP[4],uLC[4],uSky; uniform float uFogD;`} void main(){ vec2 q=gl_PointCoord-.5; float r=length(q); float m=smoothstep(.5,.3,r)*a*k; ${o.rise ? 'gl_FragColor=vec4(col*m,m);' : `vec3 L=uSky*1.6; for(int i=0;i<4;i++){ vec3 d=uLP[i]-w3; L+=uLC[i]*.5/(dot(d,d)+.6); } float f=exp(-distance(w3,cameraPosition)*uFogD*1.4); gl_FragColor=vec4(min(L*col*m*f,vec3(2.)),m);`} }` }));
  m.frustumCulled = false; m.userData.noShadow = true; return m;
}
// two points of light for eyes; they blink, narrow and look about
export function eyes(gap, r, col, o = {}) {
  const g = new T.Group(); const mat = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { open: { value: 1 }, col: { value: new T.Vector3(...col) }, k: { value: 1 }, slit: { value: o.slit || 0 }, look: { value: new T.Vector2() } }, vertexShader: `varying vec2 v; void main(){ v=uv*2.-1.; vec4 c=modelViewMatrix*vec4(0.,0.,0.,1.); float s=length(modelMatrix[0].xyz); c.xy+=position.xy*s; c.z+=.02; gl_Position=projectionMatrix*c; }`, fragmentShader: `precision highp float; varying vec2 v; uniform float open,k,slit; uniform vec3 col; uniform vec2 look; void main(){ vec2 q=v; float r=length(q); float lid=open*sqrt(max(0.,1.-q.x*q.x)); float e=fwidth(r)+1e-4; float a=smoothstep(1.,1.-e*1.5,r)*smoothstep(lid,lid-e*1.5,abs(q.y)); float pu=slit>.5?length((q-look*.35)*vec2(3.4,1.05)):length(q-look*.4)*1.9; float p=smoothstep(.95,.95+e*2.,pu); gl_FragColor=vec4(col*k*(.12+p*(1.1-.4*r))*a,a); }` });
  for (const s of [1, -1]) { const m = new T.Mesh(new T.PlaneGeometry(r * 2, r * 2), mat); m.position.x = s * gap / 2; m.userData.noShadow = true; m.renderOrder = 2; g.add(m); } g.u = mat.uniforms; g.nb = 2; g.tick = (dt, t) => { g.nb -= dt; const want = g.want ?? 1; const b = g.nb < 0 ? (g.nb < -.14 ? (g.nb = 1.5 + Math.random() * 4, 1) : 0.05) : 1; mat.uniforms.open.value += (want * b - mat.uniforms.open.value) * Math.min(1, dt * 26); }; return g;
}
