import sys; from kit import *
# People: one body, many clothes. Same joints as the hero, so every pose works on everybody. No faces, on purpose: hats, hoods and shadow.
sd=lambda s:'L' if s>0 else 'R'
def bones(cl=True):
    B={'root':(None,(0,0,0)),'hips':('root',(0,.95,0)),'spine':('hips',(0,1.08,0)),'chest':('spine',(0,1.28,0)),'head':('chest',(0,1.52,.02))}
    if cl: B.update({'cl1':('chest',(0,1.1,-.14)),'cl2':('cl1',(0,.7,-.2)),'cl3':('cl2',(0,.35,-.25))})
    for s in(1,-1):
        n=sd(s); B.update({f'arm{n}':('chest',(s*.19,1.42,0)),f'fore{n}':(f'arm{n}',(s*.27,1.15,.0)),f'hand{n}':(f'fore{n}',(s*.29,.9,.06)),f'thigh{n}':('hips',(s*.09,.92,0)),f'shin{n}':(f'thigh{n}',(s*.11,.5,.01)),f'foot{n}':(f'shin{n}',(s*.12,.1,0))})
    return B
def skirt(p,w,top=.5,hem=.02,alb=.55,y1=1.1,fs=5,r0=.3,h=0,y0=.12,folds=11):
    """a skirt that sits down when its owner does: the front follows the knees"""
    L=lathe((0,0,0),[(y0,r0*w),(.5,r0*w*.86),(.86,.2*w),(1.0,.17*w),(y1,.15*w)],folds=folds,famp=.13,sq=(1,.82),hem=hem,bone='hips',alb=alb,k=.02,fseed=fs,hatch=h); g=L.f
    L.bone='cl3x'; p.append(L)
    def reg(bone,x0,x1,ylo,yhi,zlo=-9,zhi=9): p.append(Part(lambda P:np.maximum.reduce([g(P),x0-P[...,0],P[...,0]-x1,ylo-P[...,1],P[...,1]-yhi,zlo-P[...,2],P[...,2]-zhi]),(-.6,0,-.6),(.6,1.2,.6),bone=bone,op='w'))
    reg('hips',-9,9,.84,9); reg('hips',-9,9,-9,.84,-9,-.07)
    for s in(1,-1): n=sd(s); a,b=(0,9) if s>0 else (-9,0); reg(f'thigh{n}',a,b,.5,.84,-.07); reg(f'shin{n}',a,b,-9,.5,-.07)
def person(name,w=1,legs=True,skirted=False,head='hood',beard=0,apron=0,shawl=0,belly=0,cloak=0,sleeve=1,alb=(.55,.62,.75),tris=8000,vox=.0125,extra=None,bust=0,seed=3):
    B=bones(); a0,a1,a2=alb; B['cl3x']=('hips',(0,.6,-.1))
    p=[ell((0,1.0,0),(.155*w,.13,.115*w),bone='hips',alb=a0,k=.05),ell((0,1.18,.0),(.145*w,.16,.105*w),bone='spine',alb=a0,k=.06),ell((0,1.36,-.005),(.185*w,.15,.125*w),bone='chest',alb=a0,k=.06),torus((0,1.045,0),.152*w,.018,R=rot(3,0,-4),bone='hips',alb=.85,k=.006,hatch=3)]
    if bust: p+=[ell((s*.065*w,1.34,.09*w),(.07*w,.075,.055*w),bone='chest',alb=a0,k=.05) for s in(1,-1)]
    if belly: p.append(ell((0,1.1,.07),(.18*w,.17,.15*belly),bone='spine',alb=a0,k=.06))
    if skirted: skirt(p,w,alb=a0*.95,fs=seed)
    elif not cloak: p.append(lathe((0,0,0),[(.74,.215*w),(.86,.195*w),(1.0,.17*w),(1.1,.15*w)],folds=9,famp=.1,sq=(1,.8),hem=.02,bone='hips',alb=a0,k=.02,fseed=seed))
    if apron:
        g=lathe((0,0,.0),[(.35,.29*w),(.86,.215*w),(1.03,.18*w),(1.22,.165*w),(1.38,.17*w)],folds=5,famp=.05,sq=(1,.86),hollow=.09,bone='hips',alb=.92,k=.004,fseed=2,hatch=2); g0=g.f; g.f=lambda P:np.maximum(g0(P),np.maximum(np.abs(P[...,0])-.15*w-.03*np.clip(1.1-P[...,1],0,1),.02-P[...,2])); g.bone='cl3x'; p.append(g)
        p.append(Part(lambda P:np.maximum(g.f(P),.84-P[...,1]),(-.4,.3,-.4),(.4,1.4,.4),bone='spine',op='w')); p.append(Part(lambda P:np.maximum.reduce([g.f(P),P[...,1]-.84,-P[...,0]]),(-.4,.3,-.4),(.4,1.4,.4),bone='thighL',op='w')); p.append(Part(lambda P:np.maximum.reduce([g.f(P),P[...,1]-.84,P[...,0]]),(-.4,.3,-.4),(.4,1.4,.4),bone='thighR',op='w'))
    # neck and head
    p+=[cone((0,1.46,0),(0,1.56,.01),.055*w**.5,.05*w**.5,bone='head',alb=.5,k=.03,hatch=1)]
    face=[ell((0,1.62,.015),(.088,.112,.1),bone='head',alb=.13,k=.02,hatch=1),cone((0,1.63,.1),(0,1.6,.135),.018,.02,bone='head',alb=.3,k=.02,hatch=1),ell((0,1.655,.1),(.06,.014,.02),bone='head',alb=.16,k=.014,hatch=1),ell((.036,1.632,.108),(.022,.016,.02),op='sub',k=.012),ell((-.036,1.632,.108),(.022,.016,.02),op='sub',k=.012)]
    if head=='hood': p+=[ell((0,1.635,.0),(.118,.15,.14),bone='head',alb=a1,k=.04,hatch=1),cone((0,1.5,-.01),(0,1.6,0),.12,.11,bone='head',alb=a1,k=.05,hatch=1),torus((0,1.63,.085),.098,.02,R=rot(83,0,0),bone='head',alb=.8,k=.02,hatch=1),ell((0,1.62,.135),(.08,.105,.12),op='sub',k=.02),ell((0,1.6,.05),(.07,.09,.075),bone='head',alb=.12,k=.004)]
    elif head=='shawl': p+=face+[ell((0,1.65,-.02),(.112,.13,.125),bone='head',alb=a2,k=.03,hatch=0),cone((0,1.52,-.02),(0,1.62,-.03),.115,.11,bone='head',alb=a2,k=.05,hatch=0),ell((0,1.61,.13),(.074,.1,.1),op='sub',k=.02),ell((0,1.615,.035),(.074,.1,.075),bone='head',alb=.12,k=.004,hatch=1),cone((0,1.63,.1),(0,1.6,.13),.014,.018,bone='head',alb=.3,k=.02,hatch=1)]
    elif head=='hat': p+=face+[lathe((0,0,0),[(1.69,.24),(1.7,.235),(1.708,.115),(1.78,.105),(1.83,.08),(1.845,.03)],sq=(1,1.05),bone='head',alb=a2,k=.004,hatch=2),ell((0,1.66,-.06),(.098,.09,.07),bone='head',alb=.4,k=.02,hatch=1)]
    elif head=='cap': p+=face+[ell((0,1.71,-.01),(.108,.06,.118),bone='head',alb=a2,k=.02,hatch=2),ell((0,1.69,.1),(.075,.012,.06),bone='head',alb=a2,k=.01,hatch=2)]
    elif head=='bald': p+=face
    elif head=='bun': p+=face+[ell((0,1.66,-.03),(.1,.1,.1),bone='head',alb=.8,k=.015,hatch=2),ell((0,1.76,-.07),(.055,.05,.055),bone='head',alb=.8,k=.02,hatch=1),ell((0,1.61,.12),(.066,.07,.07),op='sub',k=.02)]+face
    elif head=='plaits': 
        p+=face+[ell((0,1.675,-.025),(.118,.108,.122),bone='head',alb=.95,k=.015,hatch=2),*[ell((s*.098,1.61,.0),(.03,.075,.06),bone='head',alb=.95,k=.02,hatch=2) for s in(1,-1)],ell((0,1.6,.14),(.072,.088,.07),op='sub',k=.02)]+face
        for s in(1,-1):
            for i in range(8): t=i/7; p.append(ell((s*(.105+.045*np.sin(t*2)),1.58-.44*t,.05+.21*min(1,t*1.5)),(.046-.012*t,.04,.046-.012*t),bone='chest' if t>.35 else 'head',alb=1,k=.006,hatch=3 if i%2 else 2))
    if beard: p+=[ell((0,1.545,.09),(.07,.09*beard,.05),bone='head',alb=.92,k=.02,hatch=0),cone((0,1.55,.09),(0,1.55-.18*beard,.12),.05,.015,bone='head',alb=.92,k=.03,hatch=0)]
    if shawl: p+=[lathe((0,0,-.01),[(1.08,.31*w),(1.22,.28*w),(1.36,.22*w),(1.46,.13*w),(1.5,.1)],folds=10,famp=.12,sq=(1,.8),hem=.035,bone='chest',alb=a2,k=.02,fseed=8,hatch=2),torus((0,1.46,.0),.11,.024,R=rot(14,0,0),bone='chest',alb=a2,k=.02,hatch=2)]
    if cloak:
        L=lathe((0,0,-.03),[(.05,.44*w),(1.44,.17*w)],folds=8,famp=.15,sq=(1,.66),hem=.02,bone='cl2',alb=a1,k=.03,fseed=11); g=L.f; L.f=lambda P:np.maximum(g(P),(P[...,2]*.7-np.abs(P[...,0])*.35-.05)*.8); p.append(L)
        for b_,y,hh in(('chest',1.36,.05),('cl1',1.0,.12),('cl3',.18,.16)): p.append(Part((lambda P,y=y,hh=hh:np.maximum(L.f(P),np.abs(P[...,1]-y)-hh)),(-.6,0,-.6),(.6,1.4,.6),bone=b_,op='w'))
    for s in(1,-1):
        n=sd(s); W=w**.7; sa=a0 if sleeve else .8
        p+=[ell((s*.185*w,1.41,0),(.075*W,.07*W,.075*W),bone=f'arm{n}',alb=sa,k=.04),cone((s*.2*w,1.4,0),(s*.27*(1+(w-1)*.8),1.15,.0),.062*W,.05*W,bone=f'arm{n}',alb=sa,k=.03,hatch=0 if sleeve else 1),cone((s*.27*(1+(w-1)*.8),1.15,0),(s*.29*(1+(w-1)*.8),.92,.06),.05*W,.037*W,bone=f'fore{n}',alb=.7 if not sleeve else sa,k=.02,hatch=1 if not sleeve else 0),ell((s*.292*(1+(w-1)*.8),.86,.075),(.032*W,.055,.036*W),bone=f'hand{n}',alb=.72,k=.015,hatch=1)]
        if not sleeve: p.append(torus((s*.262*(1+(w-1)*.8),1.19,0),.055*W,.014,R=rot(0,0,s*-12),bone=f'arm{n}',alb=a0,k=.01))
        if legs: p+=[cone((s*.09,.92,0),(s*.11,.5,.01),.088*W,.06*W,bone=f'thigh{n}',alb=.42,k=.03),cone((s*.11,.5,.01),(s*.12,.12,0),.058*W,.046*W,bone=f'shin{n}',alb=.42,k=.02)]
        p+=[cone((s*.12,.34,.0),(s*.125,.09,-.005),.07*W,.058*W,bone=f'shin{n}',alb=.8,k=.012),cone((s*.125,.055,.0),(s*.135,.05,.15),.056*W,.05*W,bone=f'foot{n}',alb=.8,k=.03)]
    if extra: p+=extra(w)
    B={k:v for k,v in B.items() if k!='cl3x'}
    for q in p:
        if q.bone=='cl3x': q.bone='_c'
    B['_c']=('root',(0,0,0)); import kit; kit.GHOST='_c'; kit.build(name,p,B,vox=vox,tris=tris,wsoft=.045,ao=.2,pad=.04); kit.GHOST=None
def maudx(w):
    q=[lathe((0,0,0),[(1.665,.4),(1.675,.39),(1.69,.13),(1.8,.105),(1.9,.075),(1.98,.04),(1.99,.01)],sq=(1,1),bone='head',alb=.75,k=.01,hatch=2,lean=(0,0)),torus((.042,1.63,.125),.034,.007,R=rot(90,0,0),bone='head',alb=1,k=.002,hatch=3),torus((-.042,1.63,.125),.034,.007,R=rot(90,0,0),bone='head',alb=1,k=.002,hatch=3),cone((-.01,1.635,.13),(.01,1.635,.13),.005,.005,bone='head',alb=1,k=.002),
       ell((0,1.6,-.07),(.12,.1,.08),bone='head',alb=.95,k=.03,hatch=1),*[ell((s*.105,1.56,.0),(.035,.075,.05),bone='head',alb=.95,k=.03,hatch=1) for s in(1,-1)]]
    return q
def crakex(w): return [torus((0,1.05,.02),.165*w,.012,bone='hips',alb=1,k=.004)]
def betx(w): return [cone((-.17,1.45,.06),(.16,1.08,.14),.018,.018,bone='chest',alb=.95,k=.006,hatch=3),box((.0,1.045,.19),(.035,.03,.008),r=.008,bone='hips',alb=1,k=.004,hatch=3)]
WHO=dict(
 bet=lambda:person('bet',w=1.42,head='plaits',sleeve=0,apron=1,bust=1,alb=(.5,.6,.8),tris=12000,vox=.0115,extra=betx),
 maud=lambda:person('maud',w=.94,head='bald',skirted=1,shawl=1,alb=(.5,.55,.85),tris=12000,vox=.0105,extra=maudx,seed=9),
 crake=lambda:person('crake',w=1.12,head='cap',apron=1,beard=1.5,belly=1.35,alb=(.5,.6,.8),extra=crakex),
 folkm=lambda:person('folkm',w=1.05,head='hat',beard=1,alb=(.5,.6,.8)),
 folkw=lambda:person('folkw',w=.98,head='shawl',skirted=1,shawl=1,bust=1,alb=(.55,.6,.8),seed=6),
 folkc=lambda:person('folkc',w=1.08,head='cap',alb=(.6,.6,.75),seed=7),
 folkb=lambda:person('folkb',w=1.0,head='bun',skirted=1,bust=1,apron=1,alb=(.5,.6,.8),seed=12),
 kid=lambda:person('kid',w=.98,head='cap',alb=(.7,.6,.85),tris=7000),
 girl=lambda:person('girl',w=.92,head='bun',skirted=1,alb=(.75,.6,.85),tris=7000,seed=15))
if __name__=='__main__':
    for n_ in sys.argv[1:]: WHO[n_]()
