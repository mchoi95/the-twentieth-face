import sys; from kit import *
R1={'root':(None,(0,0,0))}
def pine(seed,name,H=11.):
    """tall and straight, with boughs that hang like wet sleeves"""
    rng=np.random.default_rng(seed); p=chain([(0,-.4,0),(.04,2.6,.02),(-.05,6,.0),(0,H,0)],[.3,.22,.15,.04],alb=.55,k=.05)
    for a in rng.uniform(0,6.28,5): p+=chain([(0,.35,0),(np.cos(a)*.35,.1,np.sin(a)*.35),(np.cos(a)*.75,-.08,np.sin(a)*.75)],[.12,.08,.02],alb=.55,k=.08)
    for y,a in zip(rng.uniform(1.6,3.4,5),rng.uniform(0,6.28,5)): p.append(cone((0,y,0),(np.cos(a)*rng.uniform(.4,.9),y-.05,np.sin(a)*rng.uniform(.4,.9)),.035,.012,alb=.5,k=.02))  # dead snags
    y=3.7; i=0
    while y<H-.4:
        L=(1-(y-3.2)/(H-2.4))*2.5+.25; m=6 if L>1 else 4
        for j in range(m):
            a=i*.9+j*6.283/m+rng.uniform(-.3,.3); l=L*rng.uniform(.72,1.1); d=V(np.cos(a),0,np.sin(a)); s=V(-d[2],0,d[0]); b=V(0,y,0); t=b+d*l+V(0,-.42*l-.05,0); mid=b+d*l*.5+V(0,-.1*l,0)
            p+=[cone(b,mid,.07,.16*l**.5,flat=((0,1,0),.62),alb=.8,k=.08,hatch=2),cone(mid,t,.2*l**.5,.03,flat=((0,1,0),.62),alb=.85,k=.08,hatch=2)]
            for q in(.45,.7): 
                for sg in(1,-1): c=b+d*l*q+V(0,-.28*l*q,0); p.append(cone(c,c+s*sg*l*.3+d*l*.16+V(0,-.2*l,0),.1*l**.5,.02,flat=((0,1,0),.7),alb=.85,k=.06,hatch=2))
        y+=.62+.05*i*.3; i+=1
    p.append(cone((0,H-.5,0),(0,H+.5,0),.12,.01,alb=.85,k=.05,hatch=2))
    build(name,p,R1,vox=.075,tris=4200,ao=.8,pad=.15,disp=lambda P:.07*noise(P*V(1,.6,1),4.5,seed)+.03*noise(P,11,seed+1))
def log():
    p=[cone((-1.1,.24,0),(1.1,.22,0),.25,.22,alb=.6,k=.04),cone((.5,.35,.1),(.75,.62,.2),.05,.03,alb=.6,k=.03),*[ell((s*1.13,.23,0),(.03,.22,.22),alb=1,k=.01,hatch=3) for s in(1,-1)]]
    build('log',p,R1,vox=.025,tris=1300,ao=.3,disp=lambda P:.016*noise(P*V(.3,1,1),11,2))
def twig(): build('twig',[*chain([(0,0,0),(.01,.09,0),(-.005,.17,.01),(.0,.24,0)],[.008,.007,.006,.004],alb=.9,k=.004),cone((.01,.1,0),(.045,.16,.01),.005,.003,alb=.9,k=.004)],R1,vox=.0045,tris=300,ao=.03,pad=.015)
def bits():
    twig(); log(); rng=np.random.default_rng(4)
    build('slate',[box((0,0,0),(.15,.018,.11),r=.012,alb=.75,k=.01,hatch=2),ell((.16,0,.1),(.05,.05,.05),op='sub',k=.01)],R1,vox=.007,tris=500,ao=.05,pad=.02,disp=lambda P:.004*noise(P,16,2))
    build('spoon',[ell((0,.19,0),(.028,.04,.012),alb=1,k=.008,hatch=3),ell((0,.19,.012),(.02,.032,.01),op='sub',k=.004),cone((0,.15,0),(0,0,0),.007,.01,flat=((0,0,1),1.6),alb=1,k=.008,hatch=3)],R1,vox=.0045,tris=400,ao=.03,pad=.015)
if __name__=='__main__':
    J=dict(p0=lambda:pine(3,'pine0'),p1=lambda:pine(8,'pine1',9.6),bits=bits)
    for k in sys.argv[1:]: J[k]()
