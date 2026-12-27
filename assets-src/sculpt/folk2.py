import sys; from kit import *; from people import person,sd
R1={'root':(None,(0,0,0))}
def hair(w,L=.95,a=.95,front=1):  # long, straight and very well brushed
    q=[ell((0,1.672,-.02),(.112,.106,.118),bone='head',alb=a,k=.015,hatch=0),cone((0,1.62,-.085),(0,L,-.17),.095,.12*w,flat=((0,0,1),2.6),bone='head' if L>1.35 else 'cl1',alb=a,k=.05,hatch=0)]
    if front:
        for s in(1,-1): q+=[cone((s*.09,1.66,.03),(s*.115,1.46,.06),.034,.036,flat=((0,0,1),1.6),bone='head',alb=a,k=.02,hatch=0),cone((s*.115,1.46,.06),(s*.12,L+.12,.115),.036,.022,flat=((0,0,1),1.7),bone='chest',alb=a,k=.02,hatch=0)]
    return q
def sleeves(w,a,both=1):
    q=[]
    for s in(1,-1): n=sd(s); q.append(cone((s*.255,1.2,0),(s*.29,.98,.05),.06,.125,flat=((1,0,0),1.35),bone=f'fore{n}',alb=a,k=.03,hatch=2)); q.append(ell((s*.292,.93,.06),(.07,.05,.1),op='sub',k=.02)); q.append(ell((s*.292,.875,.075),(.034,.045,.038),bone=f'hand{n}',alb=.8,k=.01,hatch=1))
    return q
def evenhand():
    def ex(w): return hair(w,.72)+sleeves(w,1)+[lathe((0,0,0),[(1.4,.15),(1.47,.105),(1.55,.1),(1.585,.125)],sq=(1,.95),hollow=.16,bone='chest',alb=1,k=.006,hatch=2),torus((0,1.725,.0),.106,.007,R=rot(-8,0,0),bone='head',alb=1,k=.002,hatch=3),cone((0,1.36,.115),(0,.2,.25),.012,.02,bone='hips',alb=1,k=.01,hatch=2),
        lathe((0,0,-.05),[(.0,.42),(.35,.33),(.8,.23),(1.05,.165)],folds=22,famp=.07,sq=(1,.95),bone='cl3x',alb=1,k=.02,fseed=2,hatch=0)]
    person('evenhand',w=.9,head='bald',skirted=1,alb=(1,1,1),tris=13000,vox=.0112,extra=ex,seed=4)
def wren():
    def ex(w): return hair(w,1.18)+[torus((0,1.49,.0),.1,.03,R=rot(12,0,0),bone='chest',alb=.9,k=.02,hatch=2),ell((.292,.865,.075),(.042,.042,.044),bone='handL',alb=.85,k=.01,hatch=1)]
    person('wren',w=.88,head='bald',shawl=0,alb=(.62,.6,.75),tris=10000,vox=.0112,extra=ex,seed=5)
def jory():
    def ex(w):
        r=np.random.default_rng(3); q=[ell((0,1.68,-.02),(.11,.1,.118),bone='head',alb=.6,k=.02,hatch=1)]
        for i in range(16): a=r.uniform(0,6.28); e=r.uniform(.2,1.3); d=V(np.cos(a)*np.cos(e),np.sin(e),np.sin(a)*np.cos(e)-.3); c=V(0,1.68,-.01)+d*.09; q.append(cone(c,c+d*.05+V(.02,.015,0),.028,.008,bone='head',alb=.7,k=.012,hatch=1))
        q+=[torus((0,1.485,0),.1,.036,R=rot(10,0,6),bone='chest',alb=1,k=.02,hatch=2),cone((-.07,1.46,.1),(-.12,1.12,.17),.035,.045,flat=((0,0,1),2),bone='chest',alb=1,k=.02,hatch=2),cone((-.1,1.4,.12),(.16,1.02,.12),.013,.013,bone='chest',alb=.95,k=.004,hatch=3)]; return q
    person('jory',w=1.04,head='bald',cloak=1,alb=(.6,.6,.8),tris=11000,vox=.0118,extra=ex,seed=8)
def coat():
    r=np.random.default_rng(2); L=lathe((0,0,0),[(0,.46),(.05,.42),(.12,.3),(.2,.2),(.27,.09),(.3,.02)],folds=9,famp=.2,sq=(1,.72),hem=.012,alb=.75,k=.02,fseed=3)
    p=[L,cone((.2,.16,.12),(.46,.06,.3),.075,.06,flat=((0,1,0),1.5),alb=.75,k=.04,hatch=1),cone((.46,.06,.3),(.5,.02,.46),.06,.05,flat=((0,1,0),1.5),alb=.75,k=.03,hatch=1),torus((-.05,.27,.0),.09,.025,R=rot(28,0,10),alb=.85,k=.02,hatch=2),*[ell((-.02+.09*i,.2-.055*i,.17+.045*i),(.016,.016,.01),alb=1,k=.002,hatch=3) for i in range(4)]]
    build('coat',p,R1,vox=.0125,tris=2600,ao=.15,disp=lambda P:.012*noise(P*V(1,1.6,1),9,2))
def chair():
    p=[box((0,.47,0),(.23,.022,.22),r=.012,alb=1,hatch=2),*[box((x,.23,z),(.02,.23,.02),r=.006,alb=1,k=.005) for x in(-.2,.2) for z in(-.19,.19)],*[box((x,.95,-.2),(.02,.5,.02),r=.006,alb=1,k=.005) for x in(-.2,.2)],*[box((0,y,-.2),(.2,.035,.012),r=.006,alb=1,k=.005,hatch=2) for y in(.78,1.0,1.22,1.42)]]
    build('chair',p,R1,vox=.0145,tris=1500,ao=.2)
def flowers():
    r=np.random.default_rng(5); p=[cone((0,-.1,0),(0,.12,0),.03,.07,alb=.8,k=.01,hatch=2)]
    for i in range(9): a=r.uniform(0,6.28); q=r.uniform(.02,.09); h=r.uniform(.2,.32); c=V(np.cos(a)*q,h,np.sin(a)*q); p+=[cone((0,.05,0),c,.006,.005,alb=.7,k=.004),ell(c,(.032,.024,.032),alb=1,k=.006,hatch=3)]
    build('flowers',p,R1,vox=.0075,tris=1100,ao=.08,pad=.02)
def bird(): build('bird',[ell((0,0,0),(.05,.05,.1),alb=.8,k=.02),ell((0,.045,.09),(.035,.035,.04),alb=.85,k=.02,hatch=1),cone((0,.045,.12),(0,.035,.17),.014,.002,alb=1,k=.004),cone((0,.0,-.08),(0,.02,-.2),.03,.02,flat=((0,1,0),3),alb=.8,k=.02,hatch=2),*[ell((s*.13,.05,-.02),(.12,.012,.06),R=rot(0,0,s*24),alb=.9,k=.02,hatch=2) for s in(1,-1)]],R1,vox=.0075,tris=900,ao=.06,pad=.02)
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
