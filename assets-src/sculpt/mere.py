import sys; from kit import *
R1={'root':(None,(0,0,0))}
sd=lambda s:'L' if s>0 else 'R'
def snuffler():
    """as big as a cottage: a mole's hands, a mole's nose, and every light it has ever swallowed showing through its belly"""
    rng=np.random.default_rng(12); B={'root':(None,(0,0,0)),'hips':('root',(0,1.5,-1.2)),'chest':('hips',(0,1.8,.4)),'head':('chest',(0,2.0,1.5)),'nose':('head',(0,1.75,3.0)),'jaw':('head',(0,1.45,1.7))}
    for s in(1,-1): n=sd(s); B.update({f'arm{n}':('chest',(s*1.15,1.6,.9)),f'hand{n}':(f'arm{n}',(s*1.7,.75,1.7)),f'leg{n}':('hips',(s*1.1,.9,-1.7))})
    p=[ell((0,1.75,-1.1),(1.85,1.7,1.95),bone='hips',alb=.5,k=.4),ell((0,1.85,.6),(1.5,1.45,1.35),bone='chest',alb=.5,k=.5),ell((0,2.3,-.6),(1.3,1.25,1.7),bone='chest',alb=.45,k=.4),
       cone((0,2.0,1.3),(0,1.78,2.75),1.05,.46,bone='head',alb=.55,k=.35),ell((0,1.75,2.95),(.36,.33,.3),bone='nose',alb=.85,k=.12,hatch=1),
       cone((0,1.42,1.5),(0,1.36,2.5),.5,.24,bone='jaw',alb=.55,k=.1,hatch=1),ell((0,1.5,2.3),(.62,.05,.75),op='sub',k=.05),
       ell((.12,1.76,3.24),(.07,.09,.08),op='sub',k=.03),ell((-.12,1.76,3.24),(.07,.09,.08),op='sub',k=.03)]
    for i in range(16): # the star
        a=i/16*2*np.pi+.1; L=.42+.12*rng.random(); d=V(np.cos(a),np.sin(a),.55); d/=np.linalg.norm(d); c=V(0,1.75,3.08)+V(np.cos(a)*.27,np.sin(a)*.27,0); p+=[cone(c,c+d*L*.6,.075,.06,bone='nose',alb=.95,k=.03,hatch=2),cone(c+d*L*.6,c+d*L+V(0,0,.12),.06,.035,bone='nose',alb=1,k=.02,hatch=2)]
    for s in(1,-1):
        n=sd(s); p+=[ell((s*.52,2.32,2.02),(.09,.09,.09),op='sub',k=.04),ell((s*.5,2.3,1.98),(.05,.05,.05),bone='head',alb=.05,k=.01),cone((s*1.05,1.7,.8),(s*1.65,.85,1.55),.62,.42,bone=f'arm{n}',alb=.5,k=.2),ell((s*1.78,.42,1.95),(.55,.24,.52),R=rot(12,s*-14,0),bone=f'hand{n}',alb=.8,k=.14,hatch=1)]
        for i in range(5): x=s*1.78+(i-2)*.23; p.append(cone((x,.38,2.3),(x+(i-2)*.05,.12,2.95),.11,.02,bone=f'hand{n}',alb=1,k=.04,hatch=3))
        p+=[ell((s*1.15,.6,-1.7),(.62,.62,.8),bone=f'leg{n}',alb=.5,k=.25),ell((s*1.3,.16,-1.1),(.36,.16,.55),bone=f'leg{n}',alb=.8,k=.1,hatch=1)]
    p.append(cone((0,1.0,-2.9),(0,.5,-3.7),.22,.05,bone='hips',alb=.8,k=.2,hatch=2))
    for i in range(70): # the lights inside it
        a=rng.uniform(0,2*np.pi); e=rng.uniform(-.75,.15); c=V(np.cos(a)*np.cos(e)*1.84,1.75+np.sin(e)*1.68,-1.1+np.sin(a)*np.cos(e)*1.94); r=rng.uniform(.03,.12)
        if c[2]<.1: p.append(ell(c,(r,r,r),bone='hips',alb=1,k=.02,glow=.35+.65*rng.random()))
    build('snuffler',p,B,vox=.052,tris=15000,ao=1.0,pad=.2,wsoft=.25,disp=lambda P:.05*noise(P*V(1,.5,1),3.2,1)+.028*noise(P*V(1.4,.5,1.4),8,2))
def roof(h,rh,w,d,x0=0):
    D=d+.5; L=np.hypot(rh,D)
    def f(P): y=P[...,1]-h; return np.maximum(np.maximum(((y-rh)*D+np.abs(P[...,2])*rh)/L,-(y+.2+.05*np.sin(P[...,0]*2.3))),np.abs(P[...,0]-x0)-(w+.38+.06*np.sin(P[...,1]*3)))
    return Part(f,(x0-w-.6,h-.4,-D-.2),(x0+w+.6,h+rh+.1,D+.2),alb=.62,k=.03,hatch=1)
def house(name,w,d,h,rh,wins,door,open_=False,seed=1):
    rng=np.random.default_rng(seed); p=[box((0,h/2,0),(w,h/2,d),r=.06,alb=.88,k=.02,hatch=3),box((0,.12,0),(w+.1,.22,d+.1),r=.05,alb=.6,k=.03,hatch=2),roof(h,rh,w,d),box((w*.62,h+rh*.78,-.1),(.34,rh*.42,.34),r=.04,alb=.7,k=.02,hatch=2),box((w*.62,h+rh*1.2,-.1),(.42,.09,.42),r=.03,alb=.8,k=.02,hatch=2),cone((-w-.3,h+rh+.02,0),(w+.3,h+rh+.02,0),.13,.13,alb=.8,k=.08,hatch=2)]
    for x in(-w,w): p+=[box((x,h/2,d+.02),(.1,h/2,.06),r=.02,alb=.45,k=.008,hatch=0)]
    p.append(box((0,h-.08,d+.03),(w,.1,.06),r=.02,alb=.45,k=.008,hatch=2))
    if h>3.4: p.append(box((0,h*.52,d+.03),(w,.09,.06),r=.02,alb=.45,k=.008,hatch=2))
    for x,y in wins: p+=[box((x,y,d+.02),(.42,.46,.05),r=.015,alb=.5,k=.006,hatch=2),box((x,y,d+.05),(.34,.38,.2),r=0,op='sub',k=.006),box((x,y,d+.0),(.02,.38,.03),r=.004,alb=.6,k=.004),box((x,y,d+.0),(.34,.02,.03),r=.004,alb=.6,k=.004),box((x,y-.54,d+.12),(.5,.05,.13),r=.02,alb=.7,k=.01,hatch=2)]
    x=door; p+=[box((x,1.0,d+.04),(.6,1.08,.06),r=.02,alb=.5,k=.006,hatch=0),box((x,.95,d),(.48,1.0,1.5 if open_ else .22),r=0,op='sub',k=.006),box((x,.06,d+.32),(.7,.08,.34),r=.03,alb=.8,k=.01,hatch=2)]
    if not open_: p+=[box((x,.95,d-.1),(.48,1.0,.05),r=.01,alb=.6,k=.004,hatch=0),ell((x+.36,.95,d-.02),(.035,.035,.035),alb=1,k=.003)]
    build(name,p,R1,vox=.055,tris=7000,ao=.9,pad=.2,disp=lambda P:.018*noise(P,2.6,seed)+.03*noise(P*V(1,.4,1),7,seed+1)*np.clip((P[...,1]-h)*3,0,1))
def dog():
    p=[ell((0,.26,-.06),(.13,.17,.15),alb=.7,k=.05,hatch=0),ell((0,.42,.05),(.1,.13,.1),alb=.75,k=.05,hatch=0),ell((0,.6,.1),(.085,.08,.095),alb=.75,k=.03,hatch=1),cone((0,.59,.17),(0,.575,.27),.045,.028,alb=.8,k=.02,hatch=1),ell((0,.59,.28),(.018,.015,.012),alb=.1,k=.005),*[ell((s*.08,.61,.04),(.022,.07,.045),R=rot(0,0,s*24),alb=.45,k=.01,hatch=1) for s in(1,-1)],*[cone((s*.06,.34,.1),(s*.065,.02,.13),.04,.03,alb=.75,k=.02) for s in(1,-1)],*[ell((s*.1,.1,-.02),(.055,.1,.12),alb=.7,k=.03) for s in(1,-1)],cone((0,.12,-.2),(.05,.3,-.36),.03,.014,alb=.9,k=.02),*[ell((s*.035,.625,.175),(.012,.012,.01),alb=.05,k=.003) for s in(1,-1)]]
    build('dog',p,R1,vox=.012,tris=1800,ao=.15,pad=.03,disp=lambda P:.004*noise(P*V(1,.5,1),26,3))
def bits():
    rng=np.random.default_rng(8); p=[]
    for i in range(13): a=rng.uniform(0,6.28); r=rng.uniform(.02,.16); t=rng.uniform(.12,.34); h=rng.uniform(.35,.8); p+=[cone((np.cos(a)*r,-.05,np.sin(a)*r),(np.cos(a)*(r+t*.4),h*.6,np.sin(a)*(r+t*.4)),.017,.013,alb=.8,k=.004,hatch=0),cone((np.cos(a)*(r+t*.4),h*.6,np.sin(a)*(r+t*.4)),(np.cos(a)*(r+t),h,np.sin(a)*(r+t)),.013,.004,alb=.9,k=.004,hatch=0)]
    build('grass',p,R1,vox=.015,tris=520,ao=.12,pad=.03)
    build('fence',[*[box((x,.5,0),(.05,.55,.05),r=.015,R=rot(0,0,rng.uniform(-4,4)),alb=.65,hatch=0) for x in(-1.4,0,1.4)],box((0,.78,.05),(1.55,.045,.02),r=.01,alb=.75,hatch=2),box((0,.42,.05),(1.55,.045,.02),r=.01,R=rot(0,0,2),alb=.75,hatch=2)],R1,vox=.025,tris=700,ao=.25)
    build('fiddle',[ell((0,.09,0),(.095,.1,.022),alb=.8,k=.02,hatch=0),ell((0,.25,0),(.078,.085,.022),alb=.8,k=.02,hatch=0),box((0,.42,.012),(.013,.16,.008),r=.004,alb=.5,k=.006),ell((0,.59,.0),(.018,.035,.02),alb=.6,k=.008),box((0,.17,.03),(.03,.004,.012),r=.002,alb=1,k=.002),*[ell((s*.1,.17,0),(.03,.035,.05),op='sub',k=.008) for s in(1,-1)]],R1,vox=.006,tris=900,ao=.05,pad=.02)
    build('bow',[cone((0,0,0),(0,.62,0),.006,.005,alb=.7),cone((.022,.02,0),(.022,.6,0),.003,.003,alb=1)],R1,vox=.0045,tris=240,ao=.03,pad=.015)
    build('stone',[box((0,.42,0),(.34,.5,.09),r=.05,alb=.8,k=.04,hatch=3),ell((0,.85,0),(.34,.22,.13),alb=.8,k=.06,hatch=3),ell((.36,.95,.1),(.12,.1,.2),op='sub',k=.03)],R1,vox=.02,tris=1300,ao=.25,disp=lambda P:.012*noise(P,7,2))
    build('plaque',[cone((0,-.1,0),(0,1.0,0),.035,.035,alb=1),box((0,1.12,.02),(.34,.24,.02),r=.012,R=rot(-14,0,0),alb=1,k=.004,hatch=3)],R1,vox=.014,tris=500,ao=.15)
if __name__=='__main__':
    J={'a':[snuffler],'b':[lambda:house('house0',3.1,2.3,2.7,2.7,[(-1.9,1.35),(1.9,1.35)],0,True,1)],'c':[lambda:house('house1',2.4,2.2,4.6,2.4,[(-1.25,3.4),(1.25,3.4),(1.25,1.3)],-.9,False,2),dog],'d':[lambda:house('house2',2.7,2.1,2.5,2.9,[(1.5,1.3),(-1.7,1.3)],.1,False,3),bits]}
    for k in sys.argv[1:]: [f() for f in J[k]]
