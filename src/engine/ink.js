// "Light carves the dark": everything is black until light cuts engraved lines into it.
import * as T from 'three';
export const NL = 4;
const noiseTex = (() => {
  const n = 128, d = new Uint8Array(n * n * 4); const g = [0, 1, 2, 3].map((c) => { let r = 1234 + c * 977; const a = new Float32Array(n * n); for (let i = 0; i < a.length; i++) { r = (r * 1664525 + 1013904223) >>> 0; a[i] = r / 4294967296; } return a; });
  const smooth = (a, s) => { const o = new Float32Array(n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { let v = 0, w = 0; for (const [k, amp] of [[s, 1], [s / 2, .5], [s / 4, .25]]) { const c = Math.max(1, k), X = x / c, Y = y / c, xi = Math.floor(X), yi = Math.floor(Y), m = n / c, f = (t) => t * t * (3 - 2 * t), u = f(X - xi), q = f(Y - yi), A = (i, j) => a[((j % m) * c % n) * n + ((i % m) * c % n)]; v += amp * ((A(xi, yi) * (1 - u) + A(xi + 1, yi) * u) * (1 - q) + (A(xi, yi + 1) * (1 - u) + A(xi + 1, yi + 1) * u) * q); w += amp; } o[y * n + x] = v / w; } return o; };
  const s = [smooth(g[0], 16), smooth(g[1], 8), smooth(g[2], 32), g[3]]; for (let i = 0; i < n * n; i++) for (let c = 0; c < 4; c++) d[i * 4 + c] = 255 * Math.min(1, Math.max(0, c < 3 ? (s[c][i] - .5) * 1.5 + .5 : s[c][i]));
  const t = new T.DataTexture(d, n, n); t.wrapS = t.wrapT = T.RepeatWrapping; t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t;
})();
export const U = {
  uNoise: { value: noiseTex }, uTime: { value: 0 }, uStill: { value: 0 }, uSpacing: { value: 5 },
  uLP: { value: Array.from({ length: NL }, () => new T.Vector3()) }, uLC: { value: Array.from({ length: NL }, () => new T.Vector3()) },
  uSky: { value: new T.Vector3(.035, .05, .07) }, uRim: { value: new T.Vector3(.16, .24, .32) }, uSkyDir: { value: new T.Vector3(.2, 1, -.35).normalize() },
  uFogLo: { value: new T.Vector3(.0015, .002, .003) }, uFogHi: { value: new T.Vector3(.028, .042, .058) }, uFogD: { value: .045 }, uFogH: { value: 30 }, uGlow: { value: 1 }, uGlowC: { value: new T.Vector3(17, 62, -34) }, uGlowW: { value: .5 },
  uSh: { value: null }, uShM: { value: new T.Matrix4() }, uShOn: { value: 0 }, uDim: { value: 1 }, uSoft: { value: 3 },
};
export const FOG = /* glsl */`
uniform sampler2D uNoise; uniform float uTime,uStill,uSpacing; uniform vec3 uLP[${NL}]; uniform vec3 uLC[${NL}];
uniform vec3 uSky,uRim,uSkyDir,uFogLo,uFogHi,uGlowC; uniform float uFogD,uFogH,uGlow,uGlowW,uDim,uSoft;
vec3 fogColor(vec3 d,vec3 o){ float up=smoothstep(-.12,.75,d.y); vec3 g=normalize(uGlowC-o); float h=max(0.,dot(d,g)); return mix(uFogLo,uFogHi,up*up*.34)+uFogHi*(pow(h,5.)*.75+pow(h,26.)*3.4); }
float mist(vec3 p){ float t=uTime; return texture2D(uNoise,p.xz*.021+vec2(p.y*.017+t*.006,t*.004)).z*.62+texture2D(uNoise,p.xz*.06+vec2(-t*.011,p.y*.05)).x*.38; }
vec3 applyFog(vec3 c,vec3 o,vec3 w){ vec3 d=w-o; float L=length(d); d/=L; float a=d.y/uFogH; float e=abs(a)<1e-4?L:(1.-exp(-a*L))/a; float n=(mist(o+d*min(L,7.)*.8)+mist(o+d*min(L,24.)*.6)+mist(o+d*min(L,70.)*.6))/3.; n=.35+1.3*n*n*2.;
 float od=uFogD*exp(-max(o.y,0.)/uFogH)*e*n; float f=1.-exp(-od); c=mix(c,fogColor(d,o),f);
 for(int i=0;i<${NL};i++){ vec3 q=o-uLP[i]; float b=dot(d,q); float k=sqrt(max(dot(q,q)-b*b,.02)); float s=(atan((L+b)/k)-atan(b/k))/k; c+=uLC[i]*s*uFogD*.055*uGlow*(.35+n*.75); } return c; }`;
export const HATCH = /* glsl */`
float ln(float d,float hw,float aa){ return hw<=.004?0.:1.-smoothstep(hw-aa,hw+aa,d); }
float strokes(float s,float t){ float w=fwidth(s)+1e-6; float l=log2(1./(uSpacing*w)); float fl=floor(l),fr=l-fl; float x=s*exp2(fl)*2.; float aa=min(.5,exp2(fl)*2.*w*.75);
 float de=abs(mod(x+1.,2.)-1.),dd=abs(mod(x,2.)-1.); fr=smoothstep(.15,.85,fr); return max(ln(de,t*mix(1.,.5,fr),aa),ln(dd,t*.5*fr,aa)); }
vec3 dirFor(float h){ return h<.5?vec3(.12,1.,.1):h<1.5?vec3(.45,.85,.35):h<2.5?vec3(.9,.25,.3):h<3.5?vec3(.62,-.72,.3):vec3(.18,.35,.94); }
float hatch(vec3 p,vec3 n,float h,float t,vec2 nz){ vec3 a=normalize(dirFor(h)),b=normalize(h>3.5?vec3(.9,.1,-.35):vec3(.75,.12,-.65)); if(abs(dot(n,a))>.86){ vec3 q=a; a=b; b=q; }
 float s=dot(p,a),s2=dot(p,b); float j=(1.-uStill)*uSpacing; s+=(nz.x-.5)*fwidth(s)*j*2.6; s2+=(nz.y-.5)*fwidth(s2)*j*2.6; t*=mix(.72+.56*nz.y,1.,uStill);
 float c=strokes(s,clamp(t*1.12,0.,.86)); float t2=clamp((t-.46)*1.3,0.,.62); return max(c,t2>.01?strokes(s2,t2):0.); }`;
const VERT = /* glsl */`
#include <common>
#include <skinning_pars_vertex>
attribute vec4 ink; varying vec3 vW,vN,vO,vNo; varying vec4 vC; uniform float uTexScale; uniform float uSway;
uniform float uTime;
void main(){ vec3 transformed=position; vec3 objectNormal=normal; vO=position*uTexScale; vNo=normal; vC=ink; vC.z=ink.z*8.;
#include <skinbase_vertex>
#include <skinnormal_vertex>
#include <skinning_vertex>
 vec4 w=vec4(transformed,1.); vec3 nn=objectNormal;
#ifdef USE_INSTANCING
 w=instanceMatrix*w; nn=mat3(instanceMatrix)*nn;
#endif
 if(uSway>0.) w.xyz+=vec3(sin(uTime*1.3+w.y*2.),0.,cos(uTime*1.1+w.x*2.))*uSway*.02*smoothstep(.5,3.,w.y);
 w=modelMatrix*w; vW=w.xyz; vN=mat3(modelMatrix)*nn; gl_Position=projectionMatrix*viewMatrix*w; }`;
const FRAG = /* glsl */`
precision highp float; varying vec3 vW,vN,vO,vNo; varying vec4 vC; uniform sampler2D uSh; uniform mat4 uShM; uniform float uShOn,uMas,uAlb,uFlash,uFade; uniform vec3 uTint,uGlowCol,uFlashC;
${FOG}
${HATCH}
float shadow(vec3 w,vec3 n,vec3 l){ vec4 q=uShM*vec4(w+n*.03+l*.02,1.); if(q.w<=0.) return 1.; q.xyz/=q.w; q.xyz=q.xyz*.5+.5; if(q.x<.01||q.x>.99||q.y<.01||q.y>.99||q.z>1.) return 1.; float s=0.; vec2 e=vec2(1./1024.);
 s+=step(q.z-.0006,texture2D(uSh,q.xy+e*vec2(-.6,-.3)).r); s+=step(q.z-.0006,texture2D(uSh,q.xy+e*vec2(.6,-.5)).r); s+=step(q.z-.0006,texture2D(uSh,q.xy+e*vec2(.3,.6)).r); s+=step(q.z-.0006,texture2D(uSh,q.xy+e*vec2(-.4,.5)).r); return s*.25; }
void main(){ vec3 N=normalize(vN+vec3(0.,1e-5,0.)),V=normalize(cameraPosition-vW); if(!gl_FrontFacing) N=-N; float ao=vC.y,alb=vC.x*uAlb; vec3 L=vec3(0.); float h=vC.z;
 vec2 nz=vec2(texture2D(uNoise,vO.xz*.31+vO.y*vec2(.23,.17)).x,texture2D(uNoise,vO.zy*.93+vO.x*vec2(.41,.27)).y);
 vec3 hp=vO; float joint=1.;
 if(uMas>0.){ vec3 an=abs(vNo); vec2 q=an.y>.6?vO.xz:(an.x>an.z?vO.zy:vO.xy); vec2 bs=vec2(2.6,1.15)*uMas; float row=floor(q.y/bs.y); q.x+=row*bs.x*.37+fract(sin(row*7.13)*43.7)*bs.x; vec2 id=vec2(floor(q.x/bs.x),row); vec2 fq=vec2(fract(q.x/bs.x)*bs.x,fract(q.y/bs.y)*bs.y); vec2 ed=min(fq,bs-fq); float px=length(fwidth(q)); float jw=.045+(nz.x-.5)*.05; joint=smoothstep(jw,jw+px*1.2+.02,min(ed.x,ed.y)); joint=mix(joint,1.,smoothstep(.25,.9,px)); float r=fract(sin(dot(id,vec2(12.98,78.2)))*43758.5); alb*=.62+.62*r; h=r>.72?3.:r<.2?2.:0.; N=normalize(N+(vec3(fract(r*7.),fract(r*13.),fract(r*29.))-.5)*.28); }
 float sk=max(0.,.5+.5*dot(N,uSkyDir)); L+=uSky*pow(sk,2.2)*ao*1.5; float fr=pow(max(0.,1.-abs(dot(N,V))),2.6); vec3 gd=normalize(uGlowC-vW); L+=uRim*fr*(.25+.9*max(0.,dot(N,gd)*.6+.4))*(.4+.6*ao)*2.;
 for(int i=0;i<${NL};i++){ vec3 d=uLP[i]-vW; float r2=dot(d,d); d/=sqrt(r2); float nl=max(0.,dot(N,d)*.88+.12); if(i==0&&uShOn>.5) nl*=shadow(vW,N,d); L+=uLC[i]*nl*(.45+.55*ao)/(r2+uSoft); }
 L*=alb*joint; float lum=max(L.r,max(L.g,L.b))+1e-5; vec3 hue=L/lum; float t=1.-exp(-lum*1.5); float c=hatch(hp,vNo,h,t,nz);
 vec3 col=hue*uTint*(c*(.14+1.2*t*t+.5*t)+t*t*.055); col+=vC.w*uGlowCol*(1.+.2*sin(uTime*3.)); col=mix(col,uFlashC*(.35+c),uFlash); col=applyFog(col,cameraPosition,vW); 
 if(uFade<1.){ if(texture2D(uNoise,gl_FragCoord.xy/97.).w>uFade) discard; }
 gl_FragColor=vec4(clamp(col*uDim,0.,60.),1.); }`;
export function inkMat(o = {}) {
  return new T.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, side: o.side ?? T.FrontSide, uniforms: { ...U, uTexScale: { value: o.scale ?? 1 }, uMas: { value: o.masonry ?? 0 }, uAlb: { value: o.alb ?? 1 }, uTint: { value: new T.Vector3(...(o.tint || [1, 1, 1])) }, uGlowCol: { value: new T.Vector3(...(o.glow || [3, 2, 1])) }, uFlash: { value: 0 }, uFlashC: { value: new T.Vector3(3, 1.2, .5) }, uFade: { value: 1 }, uSway: { value: o.sway ?? 0 } } });
}
export const depthMat = new T.ShaderMaterial({ vertexShader: `#include <common>\n#include <skinning_pars_vertex>\nvoid main(){ vec3 transformed=position;\n#include <skinbase_vertex>\n#include <skinning_vertex>\nvec4 w=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nw=instanceMatrix*w;\n#endif\ngl_Position=projectionMatrix*modelViewMatrix*w; }`, fragmentShader: `void main(){ gl_FragColor=vec4(1.); }`, side: T.DoubleSide });
// the far dark: fog with engraved cloud lines in it
export function skyMesh(r = 400) {
  const m = new T.Mesh(new T.SphereGeometry(r, 48, 32), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, uniforms: { ...U, uLines: { value: 1 } }, vertexShader: `varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: `precision highp float; varying vec3 vW; uniform float uLines; ${FOG} ${HATCH}
void main(){ vec3 d=normalize(vW-cameraPosition); vec3 c=applyFog(fogColor(d,cameraPosition),cameraPosition,vW); vec2 q=vec2(atan(d.x,-d.z),d.y); float n=texture2D(uNoise,q*vec2(.35,.8)+vec2(uTime*.0008,0.)).z; float n2=texture2D(uNoise,q*vec2(.9,2.2)+3.).x; float s=q.y+(n-.5)*.35*(1.-uStill*.8)+q.x*.04; float t=clamp((n*.65+n2*.5-.42)*1.6,0.,1.)*smoothstep(-.1,.35,d.y); float k=strokes(s,t*.62); c*=1.+uLines*(k*.55-.12); gl_FragColor=vec4(c*uDim,1.); }` }));
  m.renderOrder = -10; m.frustumCulled = false; return m;
}
// moving water: engraved lines that run with the current and catch every light
export function waterMat(o = {}) {
  return new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { ...U, uFlow: { value: new T.Vector2(...(o.flow || [0, -.6])) }, uAmp: { value: o.amp || 0 }, uTint: { value: new T.Vector3(...(o.tint || [.7, .9, 1])) }, uK: { value: o.k || 1 }, uLn: { value: o.lines || 1.5 } }, vertexShader: `varying vec3 vW; uniform float uAmp,uTime; void main(){ vec4 w=modelMatrix*vec4(position,1.); if(uAmp>0.) w.y+=uAmp*(sin(w.x*.35+uTime*1.3)*.6+sin(w.z*.6-uTime*1.9+w.x*.2)*.4); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `precision highp float; varying vec3 vW; uniform vec2 uFlow; uniform vec3 uTint; uniform float uK,uLn; ${FOG} ${HATCH}
void main(){ vec2 p=vW.xz; vec2 fl=uFlow*uTime; float n1=texture2D(uNoise,p*.055-fl*.055).z,n2=texture2D(uNoise,p*.17-fl*.2+3.).x,n3=texture2D(uNoise,p*.11-fl*.09+vec2(7.,1.)).y; vec3 N=normalize(vec3((n1-.5)*1.1+(n2-.5)*.7,1.9,(n3-.5)*1.3)); vec3 V=normalize(cameraPosition-vW),R=reflect(-V,N); vec3 L=uSky*.5; float fr=pow(1.-max(0.,dot(N,V)),4.); L+=(uRim*1.6+fogColor(R,vW)*5.)*fr;
 for(int i=0;i<${NL};i++){ vec3 d=uLP[i]-vW; float r2=dot(d,d); d/=sqrt(r2); L+=uLC[i]*(pow(max(0.,dot(R,d)),42.)*1.1+max(0.,dot(N,d))*.05)/(1.6+r2*.2); }
 float lum=max(L.r,max(L.g,L.b))+1e-5; float t=1.-exp(-lum*1.7); float s=p.y*uLn+(n1-.5)*5.5+(n2-.5)*1.6*(1.-uStill*.7); float c=strokes(s,clamp(t*1.1,0.,.86)); vec3 col=L/lum*uTint*uK*(c*(.12+1.15*t*t+.45*t)+t*t*.07); col=applyFog(col,cameraPosition,vW); gl_FragColor=vec4(clamp(col*uDim,0.,60.),1.); }` });
}
export { T };
