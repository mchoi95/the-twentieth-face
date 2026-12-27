"""Him. As old as the mountain, and about as easy to see all of at once."""
import sys; from kit import *
sd=lambda s:'L' if s>0 else 'R'
def cells(P,f,seed=0):  # overlapping scales: distance to the nearest of a scatter of points
    q=P*f; i=np.floor(q).astype(np.int64); u=q-i; d1=np.full(P.shape[:-1],9.); d2=d1.copy()
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            for dz in(-1,0,1):
                c=i+np.array([dx,dy,dz]); n=(c[...,0]*374761393+c[...,1]*668265263+c[...,2]*1440662683+seed*982451653)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; n=n^(n>>16); o=np.stack([(n&255),((n>>8)&255),((n>>16)&255)],-1)/255.*.8+.1
                d=np.linalg.norm(np.array([dx,dy,dz])+o-u,axis=-1); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); d1=np.where(m,d,d1)
    return d1,d2
def hide(P,f,h,seed=0):
    a,b=cells(P,f,seed); return h*(np.clip((b-a)*2.4,0,1)-.7)
def headparts(k=1.):
    p=[ell((0,.1,-1.3),(1.35,1.15,1.6),bone='head',alb=.62,k=.4),cone((0,.12,-.6),(0,-.12,2.2),1.12,.72,flat=((0,1,0),1.18),bone='head',alb=.62,k=.35),cone((0,-.12,2.0),(0,-.3,4.6),.74,.42,flat=((0,1,0),1.25),bone='head',alb=.66,k=.3),ell((0,-.2,4.75),(.46,.34,.36),bone='head',alb=.7,k=.2),
       cone((0,-.72,-1.1),(0,-1.0,1.6),.92,.55,flat=((0,1,0),1.3),bone='jaw',alb=.6,k=.2),cone((0,-1.0,1.4),(0,-.95,4.35),.56,.28,flat=((0,1,0),1.25),bone='jaw',alb=.64,k=.2),
       Part(lambda P:np.maximum(np.abs(P[...,1]+.66+.035*(P[...,2]-2)-.07*np.sin(P[...,2]*1.9+.6))-.05,np.maximum(.9-P[...,2],P[...,2]-6)),(-2,-1.2,.8),(2,-.2,5.4),op='sub',k=.05)]
    for s in(1,-1):
        p+=[ell((s*.24,.05,4.86),(.13,.1,.15),R=rot(20,s*30,0),op='sub',k=.06),ell((s*.27,.12,4.7),(.17,.13,.24),bone='head',alb=.75,k=.1),
            *chain([(s*1.05,.72,-.95),(s*1.02,.86,-.1),(s*.72,.62,1.0),(s*.42,.38,2.5),(s*.33,.24,3.9)],[.24,.27,.2,.13,.08],bone='head',alb=.85,k=.14,hatch=2),   # brow
            ell((s*.98,.3,.42),(.36,.34,.52),op='sub',k=.12),ell((s*.8,.28,.42),(.32,.31,.36),bone='head',alb=.06,k=.02),
            *chain([(s*1.2,.02,-.1),(s*1.06,-.12,.75),(s*.78,-.2,1.7)],[.2,.19,.1],bone='head',alb=.8,k=.12,hatch=2),   # cheek
            *chain([(s*.72,.95,-1.7),(s*1.15,1.75,-3.1),(s*1.75,2.35,-4.9),(s*1.95,3.15,-6.6),(s*1.6,3.95,-7.9)],[.46,.38,.28,.17,.03],bone='head',alb=1,k=.12,hatch=3),   # the great horns
            *chain([(s*1.15,.5,-1.6),(s*1.85,.85,-2.7),(s*2.5,.95,-3.9)],[.3,.2,.03],bone='head',alb=.95,k=.1,hatch=3),*chain([(s*1.2,-.1,-1.4),(s*1.9,-.15,-2.4),(s*2.35,-.35,-3.3)],[.26,.17,.03],bone='head',alb=.95,k=.1,hatch=3),*chain([(s*.98,-.75,-.9),(s*1.45,-1.1,-1.7),(s*1.7,-1.5,-2.5)],[.24,.15,.02],bone='jaw',alb=.95,k=.1,hatch=3)]
        for i in range(9): z=1.5+i*.37; x=.66-.035*i; L=.3 if i in(6,7) else .17; p.append(cone((s*x,-.55,z),(s*(x+.02),-.66-L,z+.02),.075,.008,bone='head',alb=1,k=.02,hatch=3)); p.append(cone((s*(x-.1),-.86,z+.18),(s*(x-.06),-.72+.12,z+.2),.06,.008,bone='jaw',alb=1,k=.02,hatch=3))
        for i,(z,y) in enumerate([(4.1,-1.15),(3.3,-1.28),(2.4,-1.42),(1.5,-1.5),(.6,-1.5)]): L=.55+.35*(i%2)+.2*i; p+=chain([(s*.24,y+.1,z),(s*.3,y-L*.5,z-.12),(s*.26,y-L,z-.4)],[.1,.06,.012],bone='jaw',alb=.9,k=.06,hatch=0)  # a beard like the roof of a cave
    for i in range(8): z=2.6-i*.62; y=.42+.13*min(i,4)+(.1 if i>4 else 0); p.append(cone((0,y-.1,z),(0,y+.22+.07*i,z-.3),.15,.02,flat=((1,0,0),1.9),bone='head',alb=.95,k=.07,hatch=3))
    return p
def head():
    B={'root':(None,(0,0,0)),'neck':('root',(0,-.4,-3.2)),'head':('neck',(0,0,-1.6)),'jaw':('head',(0,-.55,-.9))}
    p=headparts()+[cone((0,-.1,-1.6),(0,-1.1,-4.4),1.25,1.45,bone='neck',alb=.55,k=.4),cone((0,-1.1,-4.4),(0,-3.4,-6.6),1.45,1.8,bone='root',alb=.5,k=.4)]
    for i in range(7): t=i/6; z=-2.2-t*3.8; y=1.0-t*1.9-(t**2)*1.0; p.append(cone((0,y,z),(0,y+.75,z-.55),.24,.03,flat=((1,0,0),1.9),bone='neck' if i<4 else 'root',alb=.95,k=.1,hatch=3))
    build('dhead',p,B,vox=.05,tris=26000,ao=.8,pad=.25,wsoft=.3,disp=lambda P:hide(P*V(1,1,.72),2.5,.055,3)+hide(P,6.2,.016,5)+.02*noise(P,1.4,2))
def hand():  # palm up, the way you would hold water
    rng=np.random.default_rng(4); p=[ell((0,-.75,.2),(3.5,.95,3.3),alb=.7,k=.5),ell((0,.55,.1),(2.75,1.05,2.6),op='sub',k=.5),cone((0,-1.0,3.0),(0,-1.9,8.5),1.7,1.5,alb=.6,k=.7)]
    F=[(-2.5,-1.6,-.62,.95),(-1.0,-2.7,-.2,1.12),(.75,-2.8,.16,1.1),(2.35,-1.9,.55,.92)]
    for x,z,a,L in F:
        d=V(np.sin(a),0,-np.cos(a)); b=V(x,-.55,z); q1=b+d*1.7*L+V(0,.35,0); q2=q1+d*1.25*L+V(0,1.15,0); q3=q2+d*.35*L+V(0,1.35,0); p+=[cone(b,q1,.82,.62,alb=.7,k=.35),cone(q1,q2,.6,.5,alb=.72,k=.2),cone(q2,q3,.48,.32,alb=.74,k=.15),cone(q3-V(0,.1,0),q3-d*.75+V(0,1.75,0),.3,.02,alb=1,k=.08,hatch=3)]
        for c in(q1,q2): p.append(ell(c+d*.25-V(0,.12,0),(.66,.5,.66),alb=.85,k=.15,hatch=2))
    b=V(-2.9,-.6,1.4); q1=b+V(-1.5,.45,-.6); q2=q1+V(-.55,1.35,-.75); p+=[cone(b,q1,.95,.7,alb=.7,k=.35),cone(q1,q2,.66,.42,alb=.72,k=.2),cone(q2,q2+V(.75,1.5,-.55),.34,.02,alb=1,k=.08,hatch=3)]
    build('dhand',p,{'root':(None,(0,0,0))},vox=.085,tris=17000,ao=1.4,pad=.3,disp=lambda P:hide(P*V(1,1,1),.72,.10,7)+hide(P,2.6,.03,9))
def wyrm():  # all of him, small enough to fly
    B={'root':(None,(0,0,0)),'chest':('root',(0,0,.6)),'neck1':('chest',(0,.35,2.2)),'neck2':('neck1',(0,1.0,3.7)),'head':('neck2',(0,1.55,5.1)),'jaw':('head',(0,1.35,5.3)),'hips':('root',(0,-.05,-1.0)),'tail1':('hips',(0,-.1,-2.6)),'tail2':('tail1',(0,-.1,-5.0)),'tail3':('tail2',(0,0,-7.6))}
    p=[ell((0,0,.7),(.95,.9,1.7),bone='chest',alb=.6,k=.3),ell((0,-.1,-1.0),(.75,.7,1.5),bone='hips',alb=.6,k=.4),*chain([(0,.15,1.9),(0,.55,2.9),(0,1.05,3.8),(0,1.5,4.9)],[.72,.52,.42,.36],bone='neck1',alb=.6,k=.25)[:2],*chain([(0,1.05,3.8),(0,1.55,4.95)],[.42,.36],bone='neck2',alb=.6,k=.25),
       ell((0,1.62,5.2),(.42,.38,.55),bone='head',alb=.65,k=.15),cone((0,1.6,5.4),(0,1.42,6.7),.34,.17,flat=((0,1,0),1.2),bone='head',alb=.68,k=.12),cone((0,1.36,5.3),(0,1.2,6.5),.24,.1,bone='jaw',alb=.65,k=.05),*chain([(0,-.15,-2.3),(0,-.12,-3.8),(0,-.1,-5.0)],[.6,.42,.33],bone='tail1',alb=.6,k=.2),*chain([(0,-.1,-5.0),(0,-.05,-6.4),(0,0,-7.6)],[.33,.24,.18],bone='tail2',alb=.6,k=.15),*chain([(0,0,-7.6),(0,.1,-9.2),(0,.25,-10.8)],[.18,.11,.02],bone='tail3',alb=.62,k=.1),
       cone((0,.2,-10.2),(0,.3,-11.4),.1,.02,flat=((0,1,0),.25),bone='tail3',alb=.95,k=.1,hatch=3)]
    for s in(1,-1):
        p+=[*chain([(s*.24,1.9,4.95),(s*.42,2.2,4.2),(s*.62,2.4,3.4),(s*.6,2.75,2.7)],[.14,.11,.07,.01],bone='head',alb=1,k=.04,hatch=3),*chain([(s*.4,1.6,4.9),(s*.75,1.7,4.3)],[.1,.01],bone='head',alb=1,k=.04,hatch=3),*chain([(s*.3,1.8,5.3),(s*.2,1.66,6.1)],[.09,.05],bone='head',alb=.9,k=.04,hatch=2),ell((s*.34,1.68,5.5),(.09,.08,.13),op='sub',k=.03),
            *chain([(s*.62,-.35,1.5),(s*.95,-1.05,1.0),(s*.7,-1.25,1.9)],[.34,.22,.15],bone='chest',alb=.6,k=.15),*chain([(s*.55,-.4,-1.3),(s*.95,-1.0,-2.0),(s*.6,-1.15,-3.0)],[.42,.26,.16],bone='hips',alb=.6,k=.15)]
        for j in(-1,0,1): p+=[cone((s*.7+j*.1,-1.25,1.9),(s*.7+j*.2,-1.4,2.45),.08,.01,bone='chest',alb=1,k=.03,hatch=3),cone((s*.6+j*.1,-1.15,-3.0),(s*.6+j*.2,-1.3,-3.6),.08,.01,bone='hips',alb=1,k=.03,hatch=3)]
        p.append(ell((s*.62,.55,1.0),(.42,.32,.5),bone='chest',alb=.7,k=.25))
    for i in range(30):
        z=4.4-i*.46; y=(1.78 if z>4 else np.interp(z,[-7.6,-5,-2.5,0,2,3,4.4],[.16,.2,.42,.86,.86,1.05,1.75])); h=.34*np.interp(z,[-9.5,-4,1,4.4],[.35,.8,1.15,.55]); b='neck2' if z>3.7 else 'neck1' if z>2.2 else 'chest' if z>-.4 else 'hips' if z>-2.6 else 'tail1' if z>-5 else 'tail2' if z>-7.6 else 'tail3'
        p.append(cone((0,y-.05,z),(0,y+h,z-.22),.1,.012,flat=((1,0,0),1.8),bone=b,alb=.95,k=.05,hatch=3))
    build('wyrm',p,B,vox=.05,tris=22000,ao=.5,pad=.2,wsoft=.22,disp=lambda P:hide(P*V(1,1,.75),4.2,.026,3))
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
