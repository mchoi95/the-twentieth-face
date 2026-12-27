"""Sculpting with signed distance fields. A model is a list of soft parts, each tied to a bone. Out comes a smooth mesh with
normals, soft shadowing (AO), bone weights and a small binary the game can load."""
import numpy as np, json, struct, sys, os
from skimage.measure import marching_cubes
import fast_simplification as fs
OUT=os.path.join(os.path.dirname(__file__),'../../public/assets/mesh')
V=lambda *a: np.array(a,float)
def smin(a,b,k):
    if k<=0: return np.minimum(a,b)
    h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def noise(P,f,seed=0):
    # cheap smooth value noise
    q=P*f+seed*17.31; i=np.floor(q).astype(np.int64); u=q-i; u=u*u*(3-2*u)
    def h(x,y,z):
        n=(x*374761393+y*668265263+z*2147483647*3+seed*982451653)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; n=(n^(n>>16))&0xffff; return n/65535.
    X,Y,Z=i[...,0],i[...,1],i[...,2]; a,b,c=u[...,0],u[...,1],u[...,2]
    l=lambda p,q,t:p+(q-p)*t
    return l(l(l(h(X,Y,Z),h(X+1,Y,Z),a),l(h(X,Y+1,Z),h(X+1,Y+1,Z),a),b),l(l(h(X,Y,Z+1),h(X+1,Y,Z+1),a),l(h(X,Y+1,Z+1),h(X+1,Y+1,Z+1),a),b),c)*2-1
def rot(rx=0,ry=0,rz=0):
    cx,sx,cy,sy,cz,sz=[f(np.radians(a)) for a in(rx,ry,rz) for f in(np.cos,np.sin)]
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
class Part:
    def __init__(s,f,lo,hi,bone='root',k=.03,alb=.7,op='add',hatch=0,glow=0): s.f,s.lo,s.hi,s.bone,s.k,s.alb,s.op,s.hatch,s.glow=f,V(*lo),V(*hi),bone,k,alb,op,hatch,glow
def ell(c,r,R=None,**kw):
    c,r=V(*c),V(*(r if np.ndim(r) else (r,r,r))); m=max(r)
    def f(P):
        p=P-c
        if R is not None: p=p@R
        k0=np.linalg.norm(p/r,axis=-1); k1=np.linalg.norm(p/(r*r),axis=-1)+1e-9; return k0*(k0-1)/k1
    return Part(f,c-m,c+m,**kw)
def cone(a,b,ra,rb,flat=None,**kw):
    """round cone from a to b; flat=(axis vector, amount) squashes it"""
    a,b=V(*a),V(*b); m=max(ra,rb); ab=b-a; L2=ab@ab
    def f(P):
        p=P-a; t=np.clip((p@ab)/L2,0,1); q=p-t[...,None]*ab
        if flat is not None: ax=V(*flat[0]); ax=ax/np.linalg.norm(ax); q=q+(q@ax)[...,None]*ax*(flat[1]-1)
        d=np.linalg.norm(q,axis=-1)-(ra+(rb-ra)*t)
        return d/(max(1,flat[1])**.5 if flat is not None else 1)
    return Part(f,np.minimum(a,b)-m,np.maximum(a,b)+m,**kw)
def chain(pts,rs,**kw): return [cone(pts[i],pts[i+1],rs[i],rs[i+1],**kw) for i in range(len(pts)-1)]
def box(c,h,r=.02,R=None,**kw):
    c,h=V(*c),V(*h); m=np.linalg.norm(h)+r
    def f(P):
        p=P-c
        if R is not None: p=p@R
        q=np.abs(p)-h; return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
    return Part(f,c-m,c+m,**kw)
def torus(c,R0,r,R=None,**kw):
    c=V(*c); m=R0+r
    def f(P):
        p=P-c
        if R is not None: p=p@R
        return np.hypot(np.hypot(p[...,0],p[...,2])-R0,p[...,1])-r
    return Part(f,c-m,c+m,**kw)
def lathe(c,prof,folds=0,famp=0,sq=(1,1),lean=(0,0),hollow=0,fseed=0,hem=0,**kw):
    """cloth: prof=[(y,r),...]; folds cut in, deeper towards the hem; sq squashes x,z; hollow leaves the inside open"""
    c=V(*c); ys=np.array([p[0] for p in prof],float); rr=np.array([p[1] for p in prof],float); o=np.argsort(ys); ys,rr=ys[o],rr[o]; m=rr.max()*1.35+abs(np.array(lean)).max()*abs(ys).max()
    rng=np.random.default_rng(fseed); ph=rng.uniform(0,6.28,4)
    def f(P):
        p=P-c; y=p[...,1]; t=np.clip((ys[-1]-y)/(ys[-1]-ys[0]),0,1)
        x=(p[...,0]-lean[0]*t*t)/sq[0]; z=(p[...,2]-lean[1]*t*t)/sq[1]; r=np.hypot(x,z); th=np.arctan2(z,x)
        R=np.interp(y,ys,rr)
        if folds: R=R*(1+famp*t*(np.sin(folds*th+ph[0]+1.5*np.sin(2*th+ph[1]))*.6+np.sin(folds*1.7*th+ph[2]+y*2)*.4))
        d=(r-R)*.72*min(sq)
        yl=ys[0]+(hem*np.sin(5*th+ph[3])+hem*.6*np.sin(11*th+ph[1]) if hem else 0)
        d=np.maximum(d,np.maximum(yl-y,y-ys[-1]))
        if hollow: d=np.maximum(d,-((r-R*(1-hollow))*.72*min(sq)))
        return d
    lo=c+V(-m*sq[0],ys[0]-hem*2,-m*sq[1]); hi=c+V(m*sq[0],ys[-1],m*sq[1]); return Part(f,np.minimum(lo,lo+V(lean[0],0,lean[1])),np.maximum(hi,hi+V(lean[0],0,lean[1])),**kw)
GHOST=None  # a bone that gives cloth its colour but never moves it
def build(name,parts,bones,vox=.02,tris=12000,disp=None,ao=.35,wsoft=.05,pad=.08,mirror=False,extra=None):
    """bones: {name:(parent,(x,y,z))}"""
    lo=np.min([p.lo for p in parts if p.op=='add'],0)-pad; hi=np.max([p.hi for p in parts if p.op=='add'],0)+pad
    n=np.ceil((hi-lo)/vox).astype(int)+1; F=np.full(n,1.0,np.float32); ax=[lo[i]+np.arange(n[i])*vox for i in range(3)]
    for p in parts:
        if p.op=='w': continue
        m=p.k*2+vox*3; a=np.maximum(0,np.floor((p.lo-m-lo)/vox).astype(int)); b=np.minimum(n,np.ceil((p.hi+m-lo)/vox).astype(int)+1)
        if (b<=a).any(): continue
        G=np.stack(np.meshgrid(*[ax[i][a[i]:b[i]] for i in range(3)],indexing='ij'),-1); d=p.f(G).astype(np.float32); s=tuple(slice(a[i],b[i]) for i in range(3))
        F[s]=smin(F[s],d,p.k) if p.op=='add' else smax(F[s],-d,p.k)
    if disp is not None:
        near=np.abs(F)<vox*8+.1; I=np.argwhere(near); P=lo+I*vox; F[near]+=disp(P).astype(np.float32)
    v,f,_,_=marching_cubes(F,0,spacing=(vox,)*3); v=v+lo; f=f[:,::-1]
    if len(f)>tris: v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=tris)
    v=v.astype(float)
    from scipy.ndimage import map_coordinates
    S=lambda P: map_coordinates(F,((P-lo)/vox).T,order=1,mode='nearest')
    e=vox*1.2; N=np.stack([S(v+d)-S(v-d) for d in np.eye(3)*e],-1); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    # face winding check
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); 
    if (fn*N[f[:,0]]).sum()<0: f=f[:,::-1]
    occ=0;tot=0
    for i,s in enumerate([.12,.3,.6,1.]): h=ao*s; w=1/(i+1); occ+=w*np.clip((h-S(v+N*h))/h,0,1); tot+=w
    A=np.clip(1-1.25*occ/tot,0.05,1)
    names=list(bones); bi={b:i for i,b in enumerate(names)}; D=np.full((len(v),len(names)),9.); best=np.full(len(v),9.); alb=np.full(len(v),.7); ht=np.zeros(len(v)); gl=np.zeros(len(v))
    for p in parts:
        if p.op=='sub': continue
        d=p.f(v)
        if p.bone!=GHOST: D[:,bi[p.bone]]=np.minimum(D[:,bi[p.bone]],d)
        if p.op=='w' or p.bone=='_': continue
        d=np.abs(d); q=d<best; best[q]=d[q]; alb[q]=p.alb; ht[q]=p.hatch; gl[q]=p.glow
    W=np.exp(-(D-D.min(1,keepdims=True))/wsoft); o=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,o,1); 
    if w.shape[1]<4: w=np.pad(w,((0,0),(0,4-w.shape[1]))); o=np.pad(o,((0,0),(0,4-o.shape[1])))
    w=w/w.sum(1,keepdims=True); wb=np.round(w*255).astype(int); wb[:,0]+=255-wb.sum(1)
    save(name,v,N,f,np.stack([alb,A,ht/8,gl],1),o,wb,[[b,names.index(bones[b][0]) if bones[b][0] else -1,*map(float,bones[b][1])] for b in names],extra)
def save(name,v,N,f,col,bi,bw,bones,extra=None):
    os.makedirs(OUT,exist_ok=True); lo,hi=v.min(0),v.max(0); q=np.round((v-lo)/(hi-lo+1e-9)*65535).astype('<u2'); big=len(v)>65535
    H=dict(n=len(v),t=len(f),lo=[round(float(x),5) for x in lo],hi=[round(float(x),5) for x in hi],i32=big,bones=bones,**(extra or {})); h=json.dumps(H,separators=(',',':')).encode(); h+=b' '*(-(len(h)+8)%4)
    al=lambda b:b+b'\0'*(-len(b)%4)
    body=al(np.c_[q,np.zeros(len(v),'<u2')].astype('<u2').tobytes())+al(np.c_[np.round(np.clip(N,-1,1)*127).astype('i1'),np.zeros(len(v),'i1')].tobytes())+al(np.round(np.clip(col,0,1)*255).astype('u1').tobytes())+al(bi.astype('u1').tobytes())+al(bw.astype('u1').tobytes())+al(f.astype('<u4' if big else '<u2').tobytes())
    open(f'{OUT}/{name}.bin','wb').write(b'INK1'+struct.pack('<I',len(h))+h+body); print(f'{name}: {len(v)} verts {len(f)} tris {(len(h)+len(body))//1024} KB  size {np.round(hi-lo,2)}')
