import sys; from kit import *
R1={'root':(None,(0,0,0))}; rng=np.random.default_rng(31)
wood=dict(alb=.62,hatch=0)
def shell():
    """the common room: x -5.5..5.5, z -5.4..5, back wall with the hearth hole, left wall with windows, stairs on the right"""
    p=[]
    for i in range(16): x=-5.6+i*.75; p.append(box((x+.36,-.06,0),(.345,.06,5.4),r=.012,alb=.5+.16*rng.random(),hatch=4,k=.004)) # floorboards
    p+=[box((0,1.8,-5.55),(5.8,1.9,.15),r=.02,alb=.5,k=.01,hatch=0),box((-5.75,1.8,0),(.15,1.9,5.6),r=.02,alb=.5,k=.01),box((5.75,1.8,0),(.15,1.9,5.6),r=.02,alb=.5,k=.01)]
    # timbers
    for x in(-5.4,-2.7,2.7,5.4): p.append(box((x,1.75,-5.35),(.12,1.8,.1),r=.02,alb=.75,k=.01,hatch=2))
    p.append(box((0,2.05,-5.35),(5.5,.1,.08),r=.02,alb=.75,k=.01)); 
    for z in(-4,-1.6,.8,3.2): p+=[box((0,3.45,z),(5.7,.16,.15),r=.03,alb=.75,k=.01,hatch=2),box((-5.55,1.75,z),(.1,1.8,.12),r=.02,alb=.75,k=.01),box((5.55,1.75,z),(.1,1.8,.12),r=.02,alb=.75,k=.01),cone((-5.4,2.6,z),(-4.5,3.35,z),.09,.09,alb=.75,k=.02),cone((5.4,2.6,z),(4.5,3.35,z),.09,.09,alb=.75,k=.02)]
    for x in np.arange(-5.4,5.5,.55): p.append(box((x,3.66,0),(.05,.05,5.5),r=.01,alb=.5,k=.01))
    p.append(box((0,3.78,0),(5.7,.05,5.5),r=.01,alb=.35,k=.01))
    # windows on the left
    for z in(-2.8,2.0): p+=[box((-5.7,1.75,z),(.4,.55,.5),r=.0,op='sub',k=.01),box((-5.6,1.75,z),(.05,.55,.025),r=.004,alb=.8),box((-5.6,1.75,z),(.05,.025,.5),r=.004,alb=.8),box((-5.55,1.15,z),(.16,.05,.62),r=.02,alb=.8)]
    # chimney hole
    p.append(box((-.6,.95,-5.5),(1.05,1.0,.5),r=.0,op='sub',k=.01))
    build('inn_shell',p,R1,vox=.05,tris=17000,ao=.6,pad=.2)
def hearth():
    p=[box((-.6,1.75,-5.35),(1.75,2.0,.42),r=.05,alb=.8,k=.05),box((-.6,2.15,-4.95),(1.95,.12,.42),r=.04,alb=.95,k=.02,hatch=2),box((-.6,.04,-4.75),(1.8,.09,.75),r=.03,alb=.8,k=.02)]
    def arch(P): q=P-V(-.6,.9,0); return np.maximum(np.maximum(np.minimum(np.hypot(q[...,0],q[...,1])-1.02,np.maximum(np.abs(q[...,0])-1.02,q[...,1])),-(P[...,1]-.14)),np.maximum(P[...,2]+4.6,-5.62-P[...,2]))
    p.append(Part(arch,(-1.7,.1,-5.7),(.5,2,-4.5),op='sub',k=.03)); build('inn_hearth',p,R1,vox=.045,tris=5000,ao=.6)
def bits():
    build('table',[box((0,.76,0),(.85,.035,.48),r=.015,alb=.75,hatch=2),*[cone((sx*.7,.74,sz*.34),(sx*.76,0,sz*.4),.045,.035,alb=.65) for sx in(-1,1) for sz in(-1,1)],box((0,.3,0),(.7,.03,.03),r=.01,alb=.65)],R1,vox=.02,tris=1300,ao=.3)
    build('bench',[box((0,.44,0),(.8,.03,.15),r=.012,alb=.7,hatch=2),*[cone((sx*.62,.42,sz*.08),(sx*.68,0,sz*.14),.035,.03,alb=.65) for sx in(-1,1) for sz in(-1,1)]],R1,vox=.018,tris=900,ao=.25)
    build('stool',[lathe((0,0,0),[(.42,.19),(.46,.19)],alb=.75,hatch=2),*[cone((np.cos(a)*.1,.43,np.sin(a)*.1),(np.cos(a)*.17,0,np.sin(a)*.17),.025,.02,alb=.65) for a in(0,2.1,4.2)]],R1,vox=.014,tris=700,ao=.2)
    build('mug',[lathe((0,0,0),[(0,.045),(.12,.042)],alb=.9,hatch=3,k=.002),ell((0,.1,0),(.033,.05,.033),op='sub',k=.002),torus((.058,.065,0),.03,.008,R=rot(90,0,0),alb=.9)],R1,vox=.0065,tris=500,ao=.05,pad=.02)
    build('bottle',[lathe((0,0,0),[(0,.045),(.15,.045),(.2,.018),(.28,.016),(.285,.022),(.3,.02)],alb=.8,hatch=3)],R1,vox=.007,tris=420,ao=.05,pad=.02)
    build('barrel',[lathe((0,0,0),[(0,.27),(.2,.33),(.42,.35),(.65,.33),(.85,.27)],alb=.7,hatch=1),torus((0,.16,0),.325,.014,alb=1,hatch=3,k=.004),torus((0,.69,0),.325,.014,alb=1,hatch=3,k=.004),torus((0,.36,0),.348,.012,alb=1,hatch=3,k=.004)],R1,vox=.018,tris=1200,ao=.25)
    build('candle',[cone((0,0,0),(0,.09,0),.018,.014,alb=1),lathe((0,0,0),[(-.01,.05),(.005,.055)],alb=.8,hatch=3)],R1,vox=.006,tris=300,ao=.05,pad=.02)
    build('bar',[box((0,.52,0),(1.75,.5,.26),r=.02,alb=.55,k=.01,hatch=1),box((0,1.06,0),(1.9,.04,.38),r=.02,alb=.9,k=.01,hatch=2),*[box((x,.5,.27),(.03,.46,.02),r=.01,alb=.8,k=.004) for x in np.linspace(-1.6,1.6,7)],box((0,1.55,-1.2),(1.8,.025,.16),r=.01,alb=.8,hatch=2),box((0,2.1,-1.2),(1.8,.025,.16),r=.01,alb=.8,hatch=2),box((-1.75,1.5,-1.25),(.04,1.1,.12),r=.01,alb=.8),box((1.75,1.5,-1.25),(.04,1.1,.12),r=.01,alb=.8)],R1,vox=.028,tris=3000,ao=.3)
    build('chand',[torus((0,0,0),.75,.05,alb=.8,hatch=3),*[cone((np.cos(a)*.75,0,np.sin(a)*.75),(0,1.1,0),.012,.012,alb=.7) for a in np.arange(0,6.28,1.571)],*[cone((np.cos(a)*.75,.02,np.sin(a)*.75),(np.cos(a)*.75,.13,np.sin(a)*.75),.022,.018,alb=1) for a in np.arange(0,6.28,.785)]],R1,vox=.02,tris=2200,ao=.2)
    # Bet's front door: planks, bands, a knocker, a letter slot, burned along one edge
    def burn(P): return (.47+.03*np.sin(P[...,1]*9)+.025*np.sin(P[...,1]*23+1))-P[...,0]
    d=[box((-.36+i*.18,1.0,0),(.086,.98,.032),r=.008,alb=.7+.08*(i%2),k=.003,hatch=1) for i in range(5)]+[box((0,1.0,-.045),(.42,.05,.016),r=.006,alb=.8,k=.003),box((0,.35,-.045),(.42,.06,.016),r=.006,alb=.8,k=.003),box((0,1.65,-.045),(.42,.06,.016),r=.006,alb=.8,k=.003),box((-.18,.4,.04),(.28,.035,.012),r=.006,alb=1,k=.003,hatch=3),box((-.18,1.62,.04),(.28,.035,.012),r=.006,alb=1,k=.003,hatch=3),torus((0,1.3,.065),.06,.014,R=rot(80,0,0),alb=1,k=.003,hatch=3),ell((0,1.36,.05),(.03,.03,.03),alb=1,k=.004,hatch=3),box((0,.98,.034),(.1,.02,.012),r=.004,alb=1,k=.003,hatch=3),ell((.33,1.0,.07),(.03,.03,.035),alb=1,k=.004,hatch=3),torus((.33,1.0,-.08),.03,.01,R=rot(90,0,0),alb=1,k=.003)]
    d.append(Part(lambda P:burn(P),(.3,0,-.2),(.6,2,.2),op='sub',k=.01)); d.append(ell((.47,1.95,0),(.2,.22,.2),op='sub',k=.02))
    build('door',d,R1,vox=.0115,tris=6500,ao=.08,pad=.03)
    build('stick',[*chain([(0,0,0),(.02,.5,.01),(-.01,1.0,0),(.03,1.32,.02)],[.016,.018,.02,.03],alb=.85),*chain([(.03,1.32,.02),(.1,1.42,.03),(.07,1.5,.0),(-.02,1.47,-.02)],[.03,.028,.024,.018],alb=.45)],R1,vox=.009,tris=900,ao=.06,pad=.03)
    build('pie',[lathe((0,0,0),[(0,.12),(.05,.15),(.055,.155),(.075,.13),(.09,.03)],folds=16,famp=.03,alb=.95,hatch=1)],R1,vox=.009,tris=600,ao=.05,pad=.02)
    build('rope',[torus((0,.03+.035*i,0),.15-.01*i,.02,R=rot(3*i,20*i,2),alb=.9,k=.004,hatch=2) for i in range(4)],R1,vox=.009,tris=1300,ao=.06,pad=.02)
    build('jug',[lathe((0,0,0),[(0,.07),(.06,.09),(.14,.085),(.2,.05),(.24,.055)],alb=.9,hatch=3),ell((0,.22,0),(.04,.06,.04),op='sub',k=.004),torus((.09,.13,0),.05,.01,R=rot(90,0,0),alb=.9)],R1,vox=.009,tris=700,ao=.06,pad=.02)
def front():
    """the outside of the inn: a tower stump with a lit door in it, and the inside of that wall"""
    p=[box((0,3.2,0),(6.2,3.4,.35),r=.1,alb=.8,k=.1),box((0,-.2,1.6),(1.5,.2,1.4),r=.05,alb=.8,k=.05),box((0,-.5,2.6),(2.0,.25,1.4),r=.05,alb=.8,k=.05)]
    def dr(P): q=P-V(0,1.55,0); return np.maximum(np.minimum(np.hypot(q[...,0],q[...,1])-.62,np.maximum(np.abs(q[...,0])-.62,q[...,1])),np.maximum(-P[...,1],np.abs(P[...,2])-.8))
    p+=[Part(dr,(-.7,0,-1),(.7,2.3,1),op='sub',k=.02),box((3.1,2.0,0),(.5,.6,.8),r=0,op='sub',k=.02),box((-3.4,2.0,0),(.5,.6,.8),r=0,op='sub',k=.02),box((2.4,5.0,0),(.4,.5,.8),r=0,op='sub',k=.02)]
    build('inn_front',p,R1,vox=.055,tris=6500,ao=.6)
    q=[box((-.45+i*.3,1.0,0),(.143,1.12,.045),r=.01,alb=.7,k=.004,hatch=1) for i in range(4)]+[box((0,.35,.06),(.58,.05,.02),r=.008,alb=1,k=.004,hatch=3),box((0,1.75,.06),(.5,.05,.02),r=.008,alb=1,k=.004,hatch=3)]
    q.append(Part(lambda P:np.maximum(np.hypot(P[...,0],P[...,1]-1.55)-.59,-(P[...,1]-1.55)-9)*-1 if 0 else -(np.minimum(np.hypot(P[...,0],P[...,1]-1.55)-.59,np.maximum(np.abs(P[...,0])-.59,P[...,1]-1.55))),(-1,0,-.3),(1,2.3,.3),op='sub',k=.01)); q+=[box((0,1.52,0),(.17,.09,.2),r=0,op='sub',k=.004),box((0,1.63,.07),(.2,.015,.03),r=.005,alb=1),torus((.4,1.05,.08),.05,.012,R=rot(90,0,0),alb=1)]
    build('inn_door',q,R1,vox=.018,tris=4200,ao=.12)
G=dict(shell=shell,hearth=hearth,bits=bits,front=front)
if __name__=='__main__':
    for n in sys.argv[1:]: G[n]()
