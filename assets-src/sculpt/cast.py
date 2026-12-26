import sys; from kit import *
S=lambda x: (x,-x)
def both(f):  # f(side) -> parts, side=+1 left(+x) / -1 right
    return f(1)+f(-1)
sd=lambda s:'L' if s>0 else 'R'
def skerrick():
    B={'root':(None,(0,0,0)),'hips':('root',(0,.2,0)),'chest':('hips',(0,.33,.0)),'head':('chest',(0,.45,.03)),'bag':('chest',(0,.4,-.1))}
    for s in(1,-1):
        n=sd(s); B.update({f'ear{n}1':('head',(s*.09,.55,.0)),f'ear{n}2':(f'ear{n}1',(s*.24,.62,-.03)),f'arm{n}':('chest',(s*.1,.4,.01)),f'fore{n}':(f'arm{n}',(s*.19,.3,.03)),f'leg{n}':('hips',(s*.06,.19,.01)),f'foot{n}':(f'leg{n}',(s*.075,.08,.01))})
    p=[lathe((0,.0,.0),[(.13,.135),(.2,.125),(.3,.11),(.4,.085),(.45,.05)],folds=9,famp=.13,sq=(1.05,.95),hem=.018,bone='hips',alb=.5,k=.02,fseed=3),
       ell((0,.3,.015),(.105,.11,.1),bone='chest',alb=.5,k=.03),
       # scarf
       torus((0,.425,.02),.062,.026,R=rot(8,0,4),bone='chest',alb=.75,k=.012,hatch=2),
       cone((.03,.41,.08),(.055,.27,.13),.022,.03,flat=((0,0,1),2),bone='chest',alb=.75,k=.012,hatch=2),
       # head: wide, chinless, long nose
       ell((0,.51,.045),(.1,.082,.09),bone='head',alb=.85,k=.02,hatch=1), ell((0,.475,.085),(.07,.04,.06),bone='head',alb=.85,k=.03,hatch=1),
       *chain([(0,.505,.115),(0,.49,.17),(0,.465,.205)],[.024,.02,.017],bone='head',alb=.9,k=.015,hatch=1),
       ell((0,.47,.135),(.05,.007,.03),bone='head',alb=.3,op='sub',k=.004),
       # eye pits
       ell((.043,.527,.125),(.026,.026,.022),op='sub',k=.01),ell((-.043,.527,.125),(.026,.026,.022),op='sub',k=.01),
       # cooking pot for a helmet, with handle
       lathe((0,.0,.03),[(.553,.118),(.565,.112),(.62,.1),(.655,.085),(.662,.03)],sq=(1,1),bone='head',alb=.95,k=.004,hatch=3),
       torus((0,.555,.03),.117,.007,bone='head',alb=1,k=.003,hatch=3), cone((.1,.6,-.0),(.2,.615,-.1),.011,.013,bone='head',alb=.9,k=.004,hatch=3),torus((.215,.617,-.115),.016,.005,bone='head',alb=.9,k=.003,hatch=3),
       # bag of finds
       ell((0,.34,-.15),(.13,.125,.1),bone='bag',alb=.55,k=.03,hatch=2), ell((.0,.46,-.13),(.05,.03,.05),bone='bag',alb=.55,k=.02,hatch=2),
       cone((.06,.42,-.17),(.115,.6,-.2),.006,.006,bone='bag',alb=.95,k=.003),ell((.12,.625,-.202),(.022,.032,.008),bone='bag',alb=.95,k=.004),
       cone((-.07,.4,-.17),(-.12,.52,-.19),.012,.012,bone='bag',alb=.8,k=.003),cone((-.12,.52,-.19),(-.15,.5,-.12),.02,.026,bone='bag',alb=.8,k=.01)]
    def side(s):
        n=sd(s); q=[]
        # ears: big leaf shells
        a,b,c=V(s*.09,.545,.02),V(s*.25,.62,-.02),V(s*.41,.6,-.075)
        q+=[cone(a,b,.032,.07,flat=((0,-.15,1),3.2),bone=f'ear{n}1',alb=.85,k=.02,hatch=1),cone(b,c,.07,.012,flat=((0,-.15,1),3.4),bone=f'ear{n}2',alb=.85,k=.02,hatch=1)]
        q+=[ell((s*.23,.612,.016),(.095,.036,.014),R=rot(0,0,s*18),bone=f'ear{n}1',op='sub',k=.012)]
        q+=[ell((s*.33,.655,-.03),(.018,.022,.05),op='sub',k=.004,bone=f'ear{n}2')] if s>0 else [torus((-.36,.572,-.05),.016,.004,R=rot(90,0,0),bone='earR2',alb=1,k=.002)]
        q+=chain([(s*.095,.4,.01),(s*.175,.31,.02),(s*.19,.21,.09)],[.028,.021,.017],bone=f'arm{n}',alb=.6,k=.02)[:1]
        q+=[cone((s*.175,.31,.02),(s*.19,.21,.09),.022,.016,bone=f'fore{n}',alb=.85,k=.012,hatch=1),ell((s*.192,.19,.1),(.024,.026,.022),bone=f'fore{n}',alb=.9,k=.01,hatch=1)]
        for i in range(3): x=s*(.175+.017*i); q.append(cone((x,.185,.11),(x+s*.004,.145,.135),.0085,.006,bone=f'fore{n}',alb=.9,k=.006,hatch=1))
        q+=[cone((s*.06,.2,.01),(s*.073,.1,.01),.034,.026,bone=f'leg{n}',alb=.7,k=.015)]
        return q
    p+=both(side); build('skerrick',p,B,vox=.0058,tris=11000,wsoft=.018,ao=.09,pad=.02)
def boot():
    B={'root':(None,(0,0,0))}
    p=[cone((0,.08,0),(0,.32,-.01),.062,.078,bone='root',alb=.8,k=.03,hatch=0),cone((0,.055,.01),(0,.05,.15),.058,.05,bone='root',alb=.8,k=.05),ell((0,.045,.17),(.055,.05,.07),alb=.8,k=.03),
       box((0,.012,.075),(.05,.012,.14),r=.012,alb=.5,k=.006),box((0,.012,-.02),(.045,.022,.035),r=.01,alb=.5,k=.006),torus((0,.315,-.01),.078,.014,alb=.95,k=.006),torus((0,.13,.012),.068,.009,R=rot(18,0,0),alb=1,k=.003,hatch=3),box((.0,.155,.085),(.016,.016,.006),r=.004,alb=1,k=.003,hatch=3),
       ell((0,.36,-.01),(.06,.12,.06),op='sub',k=.01)]
    build('boot',p,B,vox=.0075,tris=1500,ao=.08,pad=.02)
def hero():
    B={'root':(None,(0,0,0)),'hips':('root',(0,.95,0)),'spine':('hips',(0,1.08,0)),'chest':('spine',(0,1.28,0)),'head':('chest',(0,1.52,.02)),
       'cl1':('chest',(0,1.1,-.14)),'cl2':('cl1',(0,.7,-.2)),'cl3':('cl2',(0,.35,-.25))}
    for s in(1,-1):
        n=sd(s); B.update({f'arm{n}':('chest',(s*.19,1.42,0)),f'fore{n}':(f'arm{n}',(s*.27,1.15,.0)),f'hand{n}':(f'fore{n}',(s*.29,.9,.06)),f'thigh{n}':('hips',(s*.09,.92,0)),f'shin{n}':(f'thigh{n}',(s*.11,.5,.01)),f'foot{n}':(f'shin{n}',(s*.12,.1,0))})
    p=[ell((0,1.0,0),(.155,.13,.115),bone='hips',alb=.45,k=.05),ell((0,1.18,.0),(.145,.16,.105),bone='spine',alb=.5,k=.06),ell((0,1.36,-.005),(.185,.15,.125),bone='chest',alb=.5,k=.06),
       lathe((0,0,0),[(.74,.205),(.86,.185),(1.0,.165),(1.1,.15)],folds=10,famp=.12,sq=(1,.8),hem=.02,bone='hips',alb=.55,k=.02,fseed=5),
       torus((0,1.04,0),.15,.02,R=rot(3,0,-4),bone='hips',alb=.9,k=.006,hatch=3),box((.0,1.035,.135),(.025,.022,.006),r=.006,bone='hips',alb=1,k=.004,hatch=3),
       # hood and head
       ell((0,1.635,.0),(.118,.15,.14),bone='head',alb=.62,k=.04,hatch=1), cone((0,1.72,-.03),(0,1.66,-.2),.085,.022,bone='head',alb=.62,k=.05,hatch=1), cone((0,1.5,-.01),(0,1.6,0),.12,.11,bone='head',alb=.62,k=.05,hatch=1),
       torus((0,1.63,.085),.098,.02,R=rot(83,0,0),bone='head',alb=.8,k=.02,hatch=1),
       ell((0,1.62,.135),(.08,.105,.12),op='sub',k=.02), ell((0,1.6,.05),(.07,.09,.075),bone='head',alb=.07,k=.004),
       # mantle
       lathe((0,0,-.01),[(1.2,.275),(1.3,.245),(1.4,.2),(1.48,.13),(1.52,.1)],folds=9,famp=.1,sq=(1,.78),hem=.02,bone='chest',alb=.62,k=.025,fseed=8,hatch=1),
       torus((0,1.47,.0),.115,.022,R=rot(14,0,0),bone='chest',alb=.7,k=.02,hatch=1), ell((.045,1.43,.115),(.02,.02,.01),bone='chest',alb=1,k=.004,hatch=3)]
    # cloak: three stacked shells behind, open at the front
    def cl(bone,y0,y1,r0,r1,z,sd_): 
        L=lathe((0,0,z),[(y0,r0),(y1,r1)],folds=8,famp=.17,sq=(1,.62),hollow=.1,hem=.03 if y0<.2 else 0,bone=bone,alb=.62,k=.03,fseed=sd_,hatch=0); g=L.f
        def f(P,g=g): # cut away the front wedge
            d=g(P); x=np.abs(P[...,0]); zz=P[...,2]-z; return np.maximum(d,(zz*.8-x*.42-.0)*.8)
        L.f=f; return L
    c0=cl('cl1',.05,1.42,.46,.17,-.03,11); c0.bone='cl2'; p.append(c0)
    for b,y,hh in(('chest',1.36,.05),('cl1',1.0,.12),('cl3',.18,.16)): p.append(Part((lambda P,y=y,hh=hh:np.maximum(c0.f(P),np.abs(P[...,1]-y)-hh)),(-.5,0,-.5),(.5,1.4,.5),bone=b,op='w'))
    def side(s):
        n=sd(s)
        q=[ell((s*.185,1.41,0),(.075,.07,.075),bone=f'arm{n}',alb=.55,k=.04),cone((s*.2,1.4,0),(s*.27,1.15,.0),.06,.048,bone=f'arm{n}',alb=.55,k=.03),cone((s*.27,1.15,0),(s*.29,.92,.06),.05,.036,bone=f'fore{n}',alb=.8,k=.02,hatch=2),torus((s*.283,.99,.04),.041,.008,R=rot(15,0,0),bone=f'fore{n}',alb=.9,k=.004),
           ell((s*.292,.87,.075),(.032,.05,.036),bone=f'hand{n}',alb=.75,k=.015),cone((s*.27,.86,.1),(s*.265,.82,.12),.014,.011,bone=f'hand{n}',alb=.75,k=.01),
           cone((s*.09,.92,0),(s*.11,.5,.01),.085,.058,bone=f'thigh{n}',alb=.45,k=.03),cone((s*.11,.5,.01),(s*.12,.12,0),.056,.045,bone=f'shin{n}',alb=.45,k=.02),cone((s*.12,.34,.0),(s*.125,.09,-.005),.074,.062,bone=f'shin{n}',alb=.85,k=.012),cone((s*.125,.055,.0),(s*.135,.05,.15),.058,.05,bone=f'foot{n}',alb=.85,k=.03),torus((s*.12,.335,0),.074,.013,bone=f'shin{n}',alb=1,k=.004)]
        for i in range(3): x=s*(.278+.013*i); q.append(cone((x,.835,.085),(x-s*.004,.795,.065),.012,.0095,bone=f'hand{n}',alb=.75,k=.008))
        return q
    p+=both(side); build('hero',p,B,vox=.0105,tris=15000,wsoft=.04,ao=.2,pad=.04)
def gallowgast():
    rng=np.random.default_rng(4)
    B={'root':(None,(0,0,0)),'pelvis':('root',(0,3.1,0)),'spine':('pelvis',(0,3.5,.05)),'chest':('spine',(0,4.1,.3)),'neck':('chest',(0,4.45,.7)),'head':('neck',(0,4.35,1.25)),'rag1':('chest',(0,3.7,-.35)),'rag2':('rag1',(0,2.6,-.5))}
    for s in(1,-1):
        n=sd(s); B.update({f'arm{n}':('chest',(s*.55,4.3,.45)),f'fore{n}':(f'arm{n}',(s*.95,2.95,.35)),f'hand{n}':(f'fore{n}',(s*.95,1.65,.95)),f'thigh{n}':('pelvis',(s*.24,3.05,0)),f'shin{n}':(f'thigh{n}',(s*.42,1.75,.4)),f'foot{n}':(f'shin{n}',(s*.45,.35,-.1))})
    p=[ell((0,3.15,0),(.34,.34,.3),bone='pelvis',alb=.5,k=.15),cone((0,3.3,0),(0,4.0,.22),.27,.33,bone='spine',alb=.5,k=.15),ell((0,4.15,.32),(.55,.42,.42),bone='chest',alb=.55,k=.18),
       *chain([(0,4.38,.6),(0,4.5,.9),(0,4.42,1.2)],[.24,.17,.14],bone='neck',alb=.55,k=.1),
       # skull: long, deer-like, bare
       ell((0,4.4,1.3),(.17,.19,.24),bone='head',alb=.95,k=.05,hatch=3),cone((0,4.34,1.42),(0,4.08,1.86),.13,.065,bone='head',alb=.95,k=.06,hatch=3),cone((0,4.22,1.38),(0,3.99,1.74),.06,.035,bone='head',alb=.9,k=.02,hatch=3),
       ell((.105,4.4,1.45),(.07,.065,.07),op='sub',k=.02),ell((-.105,4.4,1.45),(.07,.065,.07),op='sub',k=.02),ell((.035,4.1,1.88),(.025,.05,.05),op='sub',k=.01),ell((-.035,4.1,1.88),(.025,.05,.05),op='sub',k=.01),
       # hanging moss and rag
       lathe((0,0,.1),[(2.5,.62),(3.2,.6),(3.8,.62),(4.3,.5),(4.6,.2)],folds=11,famp=.3,sq=(1.0,.8),hem=.25,bone='rag1',alb=.42,k=.08,fseed=2,hollow=.12)]
    for i in range(15): # tatters
        a=rng.uniform(-3.0,3.0); r=rng.uniform(.38,.56); x,z=np.sin(a)*r,.05+np.cos(a)*r*.75; y=rng.uniform(2.7,3.4); L=rng.uniform(.6,1.6); p.append(cone((x,y,z),(x*1.05,y-L,z*1.05-.05),.07,.015,flat=((np.sin(a),0,np.cos(a)),2.5),bone='rag2' if y-L<2.3 else 'rag1',alb=.42,k=.05))
    for i in range(6): y=3.55+i*.15; p.append(cone((0,y,-.18+i*.07),(0,y+.08,-.45+i*.05),.05,.012,bone='spine' if i<3 else 'chest',alb=.8,k=.04))
    def side(s):
        n=sd(s); f=1+.06*s
        q=[*chain([(s*.42,4.32,.4),(s*.72,3.75,.42),(s*.95,2.95,.35)],[.2,.13,.11],bone=f'arm{n}',alb=.6,k=.08),*chain([(s*.95,2.95,.35),(s*.99,2.3,.62),(s*.95,1.65,.95)],[.12,.085,.075],bone=f'fore{n}',alb=.6,k=.05),ell((s*.95,1.56,1.0),(.1,.15,.09),bone=f'hand{n}',alb=.65,k=.05)]
        for i in range(4): x=s*(.86+.065*i); q+=chain([(x,1.5,1.03),(x+s*.03*(i-1),1.2-.04*(i%3),1.14),(x+s*.03*(i-1),.86-.05*(i%2),1.05)],[.04,.031,.012],bone=f'hand{n}',alb=.7,k=.02)
        # legs like dead trees, knee thrown forward then back
        q+=[*chain([(s*.22,3.05,0),(s*.36,2.4,.26),(s*.42*f,1.75,.4)],[.23,.16,.135],bone=f'thigh{n}',alb=.6,k=.06),*chain([(s*.42*f,1.75,.4),(s*.45,1.0,.12),(s*.45,.35,-.1)],[.14,.1,.105],bone=f'shin{n}',alb=.6,k=.05)]
        for a in(-55,0,50,175): r=np.radians(a); q+=chain([(s*.45,.33,-.1),(s*.45+np.sin(r)*.24,.13,-.1+np.cos(r)*.27),(s*.45+np.sin(r)*.44,.03,-.1+np.cos(r)*.52)],[.09,.06,.025],bone=f'foot{n}',alb=.6,k=.05)
        # stub branches on the legs, so they pass for trees
        q+=[cone((s*.36,2.5,.24),(s*.72,2.75,.1),.05,.015,bone=f'thigh{n}',alb=.6,k=.04),cone((s*.45,1.1,.14),(s*.72,1.32,.3),.04,.012,bone=f'shin{n}',alb=.6,k=.04)]
        # antlers: recursive
        def branch(a,d,L,r,depth):
            a=V(*a); d=V(*d)/np.linalg.norm(d); b=a+d*L*.5+V(0,.03,0); c=a+d*L+V(0,L*.16,0); q.extend(chain([a,b,c],[r,r*.88,max(.022,r*.7)],bone='head',alb=.85,k=.02,hatch=3))
            if depth==0: return
            for j in range(2): e=d*.75+V(s*rng.uniform(.0,.35),rng.uniform(.45,1.0),rng.uniform(-.7,.0)) if j==0 else d*.55+V(s*rng.uniform(.35,1.1),rng.uniform(-.05,.4),rng.uniform(.1,.95)); branch(c,e,L*rng.uniform(.62,.85),max(.028,r*.7),depth-1)
        branch((s*.12,4.52,1.22),(s*.75,.75,-.35),.55,.075,3)
        return q
    p+=both(side)
    bark=lambda P: (.035*noise(P*V(1,.22,1),7,1)+.018*noise(P*V(1,.3,1),16,2))*np.clip((4.45-P[...,1])/.35,.12,1)
    build('gallowgast',p,B,vox=.024,tris=26000,wsoft=.12,ao=.6,pad=.12,disp=bark)
def assessor():
    B={'root':(None,(0,0,0)),'chest':('root',(0,1.9,0)),'head':('chest',(0,2.35,0)),'armR':('chest',(-.2,2.1,0)),'foreR':('armR',(-.26,1.75,.0))}
    p=[lathe((0,0,0),[(0,.36),(.8,.27),(1.6,.21),(2.05,.2),(2.25,.1)],folds=14,famp=.12,sq=(1,.8),bone='root',alb=1,k=.01,fseed=1),ell((0,2.02,0),(.23,.17,.15),bone='chest',alb=1,k=.05),
       ell((0,2.42,.01),(.1,.155,.11),bone='head',alb=1,k=.02,hatch=1),lathe((0,0,-.01),[(2.46,.13),(2.62,.12),(2.8,.125)],bone='head',alb=1,k=.004,hatch=3),
       cone((-.2,2.08,0),(-.26,1.75,.02),.07,.05,bone='armR',alb=1,k=.03),cone((-.26,1.75,.02),(-.24,1.72,.36),.05,.03,bone='foreR',alb=1,k=.02),ell((-.24,1.71,.4),(.03,.03,.05),bone='foreR',alb=1,k=.01),
       cone((-.24,1.7,.42),(-.24,.75,.42),.004,.004,bone='foreR',alb=1,k=0),cone((-.24,.75,.42),(-.24,.62,.42),.035,.004,bone='foreR',alb=1,k=0),
       cone((.24,2.08,0),(.27,1.5,.03),.07,.05,bone='chest',alb=1,k=.03)]
    build('assessor',p,B,vox=.0145,tris=9000,wsoft=.05,ao=.25)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
