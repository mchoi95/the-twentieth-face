import sys; from kit import *
R1={'root':(None,(0,0,0))}
def cyl_x(c,r,hx):  # cylinder along x (for cutting arches)
    c=V(*c)
    def f(P): p=P-c; return np.maximum(np.hypot(p[...,1],p[...,2])-r,np.abs(p[...,0])-hx)
    return f
def pier():
    p=[box((0,38,0),(4.6,40,3.2),r=.25,alb=.8,k=.2),box((0,3,0),(6.0,3.6,4.6),r=.5,alb=.8,k=.8),box((0,-1,0),(7.4,3,6),r=.6,alb=.8,k=.6),box((0,74.5,0),(5.4,1.6,4.0),r=.3,alb=.85,k=.3),
       box((0,40,3.4),(1.3,38,1.0),r=.2,alb=.85,k=.3),box((0,40,-3.4),(1.3,38,1.0),r=.2,alb=.85,k=.3),box((0,24,0),(5.0,.5,3.6),r=.15,alb=.9,k=.1),box((0,50,0),(5.0,.5,3.6),r=.15,alb=.9,k=.1)]
    # great bites out of it
    rng=np.random.default_rng(2)
    for i in range(16): y=rng.uniform(4,70); a=rng.choice([-1,1]); p.append(ell((a*rng.uniform(4.4,5.6),y,rng.choice([-1,1])*rng.uniform(1.5,3.8)),rng.uniform(.5,1.5),op='sub',k=.15))
    build('pier',p,R1,vox=.27,tris=9000,ao=2.2,pad=.6,disp=lambda P:.10*noise(P,.8,3))
def span():  # deck and half arch, springing toward +x and snapped off
    p=[box((21,79,0),(24,2.2,4.2),r=.2,alb=.8,k=.1),box((21,82,4.0),(24,.9,.35),r=.1,alb=.85,k=.05),box((21,82,-4.0),(24,.9,.35),r=.1,alb=.85,k=.05)]
    def arch(P): # solid spandrel under deck, minus a circle
        q=P-V(24,48,0); return np.maximum(np.maximum(np.abs(q[...,2])-3.4,np.abs(P[...,0]-21)-23),np.maximum(P[...,1]-79,-(np.hypot(q[...,0],q[...,1])-25.5)))
    p.append(Part(arch,(-2,40,-4),(45,80,4),alb=.75,k=.1))
    rng=np.random.default_rng(6)
    for i in range(26): p.append(ell((rng.uniform(27,33)+rng.uniform(0,4),rng.uniform(70,84),rng.uniform(-5,5)),rng.uniform(1.6,4),op='sub',k=.1))
    def cut(P): q=P[...,0]-(29.5+2.2*np.sin(P[...,1]*.9)+1.4*np.sin(P[...,2]*1.3)+.35*(P[...,1]-79)); return -q
    p.append(Part(cut,(24,38,-6),(47,86,6),op='sub',k=.1))
    build('span',p,R1,vox=.42,tris=9000,ao=3,pad=1,disp=lambda P:.18*noise(P,.5,5))
def rocks():
    for i in range(5):
        rng=np.random.default_rng(20+i); s=V(rng.uniform(.7,1.3),rng.uniform(.5,.9),rng.uniform(.7,1.2)); base=ell((0,0,0),s,alb=.75); pl=[(lambda n:(n/np.linalg.norm(n),rng.uniform(.5,.8)))(rng.normal(size=3)) for _ in range(9)]
        def f(P,g=base.f): 
            d=g(P)
            for n,o in pl: d=smax(d,(P@n)-o,.04)
            return d
        base.f=f; build(f'rock{i}',[base],R1,vox=.05,tris=900,ao=.4,disp=lambda P:.035*noise(P,3,i))
    # cut masonry blocks from the bridge
    for i in range(2):
        rng=np.random.default_rng(60+i); p=[box((0,0,0),(.95,.5,.6),r=.05,alb=.85)]+[ell((rng.choice([-1,1])*.95,rng.choice([-1,1])*.5,rng.choice([-1,1])*.6),rng.uniform(.2,.5),op='sub',k=.05) for _ in range(4)]
        build(f'block{i}',p,R1,vox=.05,tris=900,ao=.4,disp=lambda P:.02*noise(P,4,i))
def tree(seed,name):
    rng=np.random.default_rng(seed); p=chain([(0,-.3,0),(.12,1.0,.1),(-.05,2.4,.25),(.1,4.2,.1),(.0,6.2,-.1),(.2,8.2,0)],[.24,.15,.15,.13,.1,.04],alb=.6,k=.06)
    for a in rng.uniform(0,6.28,4): p+=chain([(0,.25,0),(np.cos(a)*.3,.1,np.sin(a)*.3),(np.cos(a)*.7,-.05,np.sin(a)*.7)],[.1,.07,.02],alb=.6,k=.06)
    def br(a,d,L,r,n):
        a=V(*a); d=V(*d)/np.linalg.norm(d); b=a+d*L; p.append(cone(a,b,r,r*.6,alb=.6,k=.04))
        if n: 
            for j in range(2): br(b,d+rng.normal(size=3)*.6+V(0,.2,0),L*.72,r*.6,n-1)
    for y in(2.3,3.2,4.3,5.2,6.3): a=rng.uniform(0,6.28); br((0,y,.1),(np.cos(a),.7,np.sin(a)),rng.uniform(.7,1.3),.06,2)
    build(name,p,R1,vox=.05,tris=6500,ao=.5,disp=lambda P:.03*noise(P*V(1,.22,1),7,1)+.012*noise(P*V(1,.3,1),16,2))
def cart():
    p=[box((0,.75,0),(.75,.05,1.3),r=.02,R=rot(0,0,14),alb=.8,hatch=2)]
    for z in np.linspace(-1.2,1.2,5): p.append(box((-.72,.75,z),(.03,.3,.04),r=.01,R=rot(0,0,14),alb=.8))
    p+=[box((-.8,.9,0),(.02,.07,1.32),r=.01,R=rot(0,0,14),alb=.8,hatch=2),box((-.86,1.12,0),(.02,.06,1.32),r=.01,R=rot(0,0,14),alb=.8,hatch=2),cone((.2,.6,1.2),(.45,.1,3.0),.045,.035,alb=.8),cone((-.35,.6,1.2),(-.1,.1,3.0),.045,.035,alb=.8)]
    p+=wheelparts((-.98,.62,-.5),rot(0,0,104))
    build('cart',p,R1,vox=.026,tris=6500,ao=.4)
def wheelparts(c,R):
    q=[torus(c,.6,.05,R=R,alb=.85,k=.01,hatch=3),ell(c,.12,alb=.9,k=.02)]
    for a in np.arange(0,np.pi*2,np.pi/5): d=R@V(np.cos(a),0,np.sin(a)); q.append(cone(c,V(*c)+d*.6,.028,.022,alb=.85,k=.01))
    return q
def bits():
    build('wheel',wheelparts((0,0,0),rot()),R1,vox=.018,tris=3000,ao=.25)
    build('pike',[cone((0,0,0),(0,1.45,0),.019,.017,alb=.8),cone((0,1.45,0),(0,1.82,0),.045,.004,flat=((0,0,1),2.5),alb=1,hatch=3),torus((0,1.43,0),.024,.01,alb=1),cone((0,-.02,0),(.025,-.12,.01),.014,.003,alb=.9)],R1,vox=.008,tris=1600,ao=.08,pad=.03)
    build('spear',[cone((0,0,0),(0,2.6,0),.022,.018,alb=.7),cone((0,2.6,0),(0,2.95,0),.05,.004,flat=((0,0,1),2.5),alb=1,hatch=3)],R1,vox=.016,tris=700,ao=.1)
    build('banner',[cone((0,0,0),(0,3.4,0),.03,.022,alb=.7),cone((-.1,3.2,0),(.85,3.2,0),.02,.02,alb=.7),Part((lambda P:np.maximum(np.maximum(np.abs(P[...,2]-.12*np.sin(P[...,0]*5+P[...,1]*1.3)*np.clip(3.2-P[...,1],0,1))-.012,np.abs(P[...,0]-.42)-.4+.1*noise(P,2.2,1)),np.maximum(P[...,1]-3.2,1.75+.4*np.abs(np.sin(P[...,0]*7))+.25*noise(P,5,3)-P[...,1]))*.7),(0,1.4,-.2),(.9,3.2,.2),alb=.85,hatch=2)],R1,vox=.022,tris=3500,ao=.3)
    build('shield',[lathe((0,0,0),[(0,.42),(.04,.4),(.09,.2),(.11,.05)],alb=.8,hatch=3),ell((0,.1,0),(.1,.07,.1),alb=1,k=.01,hatch=3),torus((0,.02,0),.41,.022,alb=1,k=.004,hatch=3)],R1,vox=.014,tris=1800,ao=.15)
    logs=[]
    for i,a in enumerate(np.arange(0,6.28,6.28/6)): c=V(np.cos(a),0,np.sin(a)); logs.append(cone(c*.42+V(0,.03,0),c*.05+V(0,.24,0),.05,.04,alb=.55,k=.01))
    build('logs',logs+[ell(((.55+.04*np.sin(a*9))*np.cos(a),.02,(.55+.04*np.sin(a*9))*np.sin(a)),(.11,.08,.09),alb=.8,k=.01,hatch=1) for a in np.arange(0,6.28,6.28/13)],R1,vox=.017,tris=3200,ao=.2)
def ground():
    n=150; u=np.linspace(-1,1,n); g=np.sign(u)*np.abs(u)**1.7*70; X,Z=np.meshgrid(g,g,indexing='ij'); P=np.stack([X,0*X,Z],-1); r=np.hypot(X,Z)
    H=.09*noise(P,.9,1)+.05*noise(P,2.1,2)+.35*noise(P,.16,3)*np.clip(r/9,0,1)+np.clip(np.abs(X)-17,0,99)**1.35*.55*(1+.35*noise(P,.12,7))+1.2*noise(P,.07,4)*np.clip((r-10)/20,0,1)
    v=np.stack([X,H,Z],-1).reshape(-1,3); I=np.arange(n*n).reshape(n,n); a,b,c,d=I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]; f=np.concatenate([np.stack([a,d,b],-1).reshape(-1,3),np.stack([b,d,c],-1).reshape(-1,3)])
    e=np.gradient(H,g,axis=0),np.gradient(H,g,axis=1); N=np.stack([-e[0],np.ones_like(H),-e[1]],-1).reshape(-1,3); N/=np.linalg.norm(N,axis=1,keepdims=True)
    col=np.tile([.6,1,4/8,0],(n*n,1)).astype(float); save('ground',v,N,f,col,np.zeros((n*n,4),int),np.tile([255,0,0,0],(n*n,1)),[['root',-1,0,0,0]])
def dice():
    # icosahedron with softly rounded edges
    ph=(1+5**.5)/2; Vt=np.array([(0,s1,s2*ph) for s1 in(1,-1) for s2 in(1,-1)]+[(s1,s2*ph,0) for s1 in(1,-1) for s2 in(1,-1)]+[(s2*ph,0,s1) for s1 in(1,-1) for s2 in(1,-1)],float); print(len(Vt))
def legs():
    # your own legs, as seen by somebody lying on their back. Feet toward -z; the left boot has already gone.
    p=[]
    for s in(1,-1): p+=[cone((s*.1,.13,.55),(s*.15,.15,.08),.1,.075,alb=.5,k=.05),cone((s*.15,.15,.08),(s*.16,.11,-.36),.07,.05,alb=.55,k=.03)]
    p+=[cone((-.16,.1,-.36),(-.165,.09,-.46),.045,.042,alb=.95,k=.03,hatch=1),cone((-.165,.1,-.46),(-.175,.24,-.45),.043,.036,alb=.95,k=.03,hatch=1),*[ell((-.142-.017*i,.285-.006*i,-.455),(.012,.018,.012),alb=.95,k=.012,hatch=1) for i in range(4)]]
    p+=[Part(lambda P:(np.abs(P[...,1]-.055-.05*np.sin(P[...,0]*7+P[...,2]*4)*np.clip(1-np.abs(P[...,0])*.8,0,1)-.03*np.sin(P[...,0]*15-P[...,2]*6))-.012+np.maximum(0,np.hypot(P[...,0]*.95,(P[...,2]-.45)*.9)-.62-.05*np.sin(np.arctan2(P[...,2]-.45,P[...,0])*9))*.8)*.7,(-.75,-.05,-.3),(.75,.2,1.2),alb=.6,k=.03)]
    build('legs',p,R1,vox=.0115,tris=7000,ao=.15)
G=dict(legs=legs,pier=pier,span=span,rocks=rocks,trees=lambda:(tree(1,'tree0'),tree(5,'tree1')),cart=cart,bits=bits,ground=ground)
if __name__=='__main__':
    for n in sys.argv[1:]: G[n]()
