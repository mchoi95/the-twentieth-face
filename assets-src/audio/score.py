import sys; from orch import *
# The main theme, D minor. Everything is made out of it.
TH=[(0,3,62),(3,1,69),(4,2,70),(6,1,69),(7,1,67),(8,3,69),(11,1,65),(12,1.5,67),(13.5,.5,65),(14,2,64),(16,3,62),(19,1,69),(20,2,72),(22,1,70),(23,1,69),(24,1.5,70),(25.5,.5,67),(26,2,69),(28,4,62)]
CH=[(0,[50,57,65]),(4,[43,58,62]),(8,[41,57,60]),(12,[48,55,64]),(14,[45,57,61]),(16,[50,57,65]),(20,[41,57,60]),(24,[43,55,58]),(26,[45,55,61]),(28,[50,57,62])]
def durs(C,end): return [(a[0],(C[i+1][0] if i+1<len(C) else end)-a[0],a[1]) for i,a in enumerate(C)]
def dying():
    s=Song(60,16); s.play('cb',[(0,8,26,.2),(8,8,26,.25)],g=.9,att=1.5,rel=2); s.play('vc',[(0,8,38,.12),(8,8,39,.12)],g=.5,att=2,rel=2); s.play('sv',[(4,5,86,.1),(11,4,85,.1)],g=.16,att=1.5,rel=1.5,send=1)
    for b in range(0,16,2): s.drum('EthnicLargeMallet_hit_pp',[(b,.5),(b+.32,.32)],g=1.1,pitch=-5,send=.25)
    return s.mix(lufs=-25)
def title():
    s=Song(72,20,5); s.drum('gong_hit_ff.wav',[(1.3,.8)],g=.8,pitch=-5); s.drum('gong_hit_mf.wav',[(0,.35)],g=.6,pitch=-9); s.drum('EthnicLargeMallet_hit_ff',[(1.3,1),(5.3,.7),(9.3,.8),(13.3,.6),(13.8,.7)],g=1.1,pitch=-3); s.drum('Timpani1_Hit_v3',[(1.3,1),(9.3,.8)],g=.8)
    s.play('vnt',[(0,1.3,[74,81],.5)],g=.5,att=1,rel=.1); A=[(b,d,p) for b,d,p in TH if b<16]; s.play('hn',A,t0=1.3,vel=.85,g=1.1,pan=-.3); s.play('tb',A,t0=1.3,vel=.8,g=.7,oct=-12,pan=.3); s.play('vn',A,t0=1.3,vel=.8,g=.7,oct=12,pan=-.4); s.play('tu',[(b,d,c[0]-12 if c[0]>40 else c[0]) for b,d,c in durs(CH[:5],16)],t0=1.3,vel=.7,g=.8); s.play('vc',[(b,d,c) for b,d,c in durs(CH[:5],16)],t0=1.3,vel=.7,g=.55,pan=.3); s.play('cb',[(b,d,c[0]-12) for b,d,c in durs(CH[:5],16)],t0=1.3,vel=.8,g=.8)
    y=s.mix(False,lufs=-15); n=int(14.5*SR); y=y[:n+3*SR]; y[n:]*=np.linspace(1,0,len(y)-n)[:,None]**2; return y
def camp():
    s=Song(63,64); C=durs(CH,32)
    for t in(0,32):
        s.play('cb',[(b,d,c[0]-12,.3) for b,d,c in C],t0=t,g=.65,att=.2,rel=.8); s.play('va',[(b,d,c[1:],.25) for b,d,c in C],t0=t,g=.36,att=.6,rel=1,pan=.35)
        for b,d,c in C:
            ar=[c[0],c[1],c[2],c[1]+12,c[2]+12,c[1]+12,c[2],c[1]]
            for i in range(int(d*2)): s.play('hp',[(b+i*.5,1.6,ar[i%8],.32+.14*(i%4==0))],t0=t,g=.42,pan=-.35,rel=.8,send=.5)
    s.play('vc',TH,t0=0,vel=.42,g=.95,oct=-12,att=.12,rel=.5,pan=.1,leg=1.08); s.play('cl',[(b,d,p) for b,d,p in TH if b<16],t0=32,vel=.35,g=.42,att=.08,pan=-.15); s.play('vc',[(b,d,p) for b,d,p in TH if b>=16],t0=32,vel=.5,g=.95,oct=-12,att=.1,leg=1.08); s.play('sv',[(16,4,81),(20,4,77),(24,4,79),(28,4,74)],t0=32,vel=.2,g=.2,att=.8,rel=1.2,send=.9)
    return s.mix(lufs=-23.5)
def dread():
    s=Song(60,40); s.play('cbt',[(0,10,26,.3),(10,10,27,.35),(20,10,26,.4),(30,10,25,.35)],g=1,att=2,rel=2); s.play('vnt',[(4,6,[74,75],.15),(14,6,[75,76],.2),(24,7,[74,75,81],.25),(34,5,[73,74],.2)],g=.35,att=2.5,rel=2,pan=-.4,send=.8); s.play('tu',[(2,3,38,.35),(6,3,39,.4),(18,3,38,.4),(22,4,39,.5),(32,3,38,.35),(36,3,37,.4)],g=.6,att=.4,rel=1); s.play('vct',[(10,8,[38,45],.2),(28,8,[39,44],.3)],g=.5,att=2,rel=2,pan=.4)
    for b in range(0,40,5): s.drum('EthnicLargeMallet_hit_mf',[(b,.55),(b+.6,.3)],g=.9,pitch=-7)
    s.drum('gong_hit_mf_2',[(12,.4),(31,.5)],g=.6,pitch=-12); s.play('cl',[(8,1,50,.3),(9,2.5,51,.3),(28,1,50,.3),(29,3,49,.3)],g=.3,att=.2,pan=-.2,send=.8)
    return s.mix(lufs=-22)
OST=[38,38,41,38,39, 38,38,43,38,41, 38,38,41,38,39, 38,45,43,41,39]
def fight():
    s=Song(150,80)
    for bar in range(16):
        t=bar*5; sh=0 if bar%8<4 else (-4 if bar%8<6 else -2)
        for i in range(10): p=OST[(bar%2)*10+i] if i<10 else 38; s.play('vcs',[(i*.5,.4,p+sh,.55+.3*(i in(0,3,6)))],t0=t,g=.8,pan=.25,rel=.12,att=.004,send=.25); (s.play('vas',[(i*.5,.35,p+sh+12,.5+.3*(i in(0,3,6)))],t0=t,g=.5,pan=-.3,rel=.1,att=.004,send=.25) if bar%8>=2 else 0)
        s.drum('EthnicLargeMallet_hit_f_1',[(t,1),(t+1.5,.6),(t+3,.85),(t+4.5,.5)],g=.85,pitch=-2,send=.25); s.drum('Timpani1_Hit_v1',[(t+.0,.6),(t+3,.5)],g=.5)
        s.play('cb',[(0,2.8,26+sh,.7),(3,1.9,27+sh if bar%2==0 else 26+sh,.7)],t0=t,g=.7,rel=.2)
        if bar%4==3: s.drum('EthnicLargeMallet_hit_mf',[(t+3.5,.6),(t+4,.75),(t+4.25,.7),(t+4.5,.9),(t+4.75,.9)],g=.8,pitch=1)
    s.play('tu',[(0,4,26,.7),(10,4,27,.7),(20,4,22,.7),(30,4,24,.7),(40,4,26,.7),(50,4,27,.7),(60,4,22,.7),(70,4,24,.8)],g=.6,rel=.5)
    return s.mix(lufs=-19)
def fight2():
    s=Song(150,80); X=[(b*1.25,d*1.25,p) for b,d,p in TH]; s.play('hn',X,vel=.85,g=1,pan=-.25,rel=.3); s.play('hn',X,t0=40,vel=.9,g=.9,pan=-.25,rel=.3); s.play('tb',X,t0=40,vel=.8,g=.6,oct=-12,pan=.35,rel=.3); s.play('vn',X,t0=40,vel=.8,g=.65,oct=12,pan=-.4,rel=.3)
    for bar in range(16): 
        for i in range(10): s.play('vns',[(i*.5,.3,(74 if i%3 else 77)+(0 if bar%4<2 else -2),.5)],t0=bar*5,g=.35,pan=-.5,rel=.08,att=.003,send=.3)
        s.drum('Timpani1_Hit_v3',[(bar*5,.9),(bar*5+3,.7),(bar*5+4.5,.5)],g=.6)
    return s.mix(lufs=-20)
def won():
    s=Song(76,24,5); T=[(b,d,p) for b,d,p in TH if b>=16]; T=[(b-16,d,p) for b,d,p in T]; s.drum('gong_hit_f.wav',[(0,.7)],g=.7,pitch=-5); s.drum('EthnicLargeMallet_hit_ff',[(0,1),(8,.6)],pitch=-4); s.play('hn',T,vel=.7,g=1,pan=-.3); s.play('vn',T,vel=.6,g=.6,oct=12,pan=-.4); s.play('vc',[(b-16,d,c) for b,d,c in durs(CH,32) if b>=16],vel=.55,g=.6); s.play('cb',[(b-16,d,c[0]-12) for b,d,c in durs(CH,32) if b>=16],vel=.6,g=.7); s.play('vc',[(15,2,50,.3),(17,1,57,.3),(18,5,58,.25)],g=.8,att=.3,rel=2); y=s.mix(False,lufs=-19); return y
MAJ={65:66,70:71,72:73,58:59,53:54,41:42,60:61}
def peace():
    s=Song(60,36,6); mj=lambda p:MAJ.get(p,p)
    T=[(b,d,mj(p)) for b,d,p in TH if b<14]+[(14,2,64),(16,3,62),(19,1,69),(20,2,74),(22,1,73),(23,1,71),(24,2,69),(26,2,66),(28,6,62)]
    CC=[(0,[50,57,66]),(4,[43,59,62]),(8,[42,57,62]),(12,[45,57,61]),(16,[50,57,66]),(20,[47,59,62]),(24,[43,59,62]),(26,[45,57,61]),(28,[50,57,66])]
    s.play('sv',T,vel=.4,g=.8,oct=12,att=.12,rel=.7,send=.7); s.play('vc',T[:9],vel=.35,g=.6,oct=-12,att=.15); C=durs(CC,35); s.play('va',[(b,d,c[1:],.3) for b,d,c in C],g=.4,att=.7,rel=1.5,pan=.3); s.play('cb',[(b,d,c[0]-12,.3) for b,d,c in C],g=.6,att=.3,rel=1.5)
    for b,d,c in C:
        for i in range(int(d*2)): s.play('hp',[(b+i*.5,2,[c[0],c[1],c[2],c[1]+12,c[2]+12,c[1]+24,c[2]+12,c[1]+12][i%8],.35)],g=.45,pan=-.35,rel=1)
    return s.mix(False,lufs=-20)
def left():
    s=Song(50,20,6); s.play('vc',[(1,3,50,.4),(4,1,57,.4),(5,3,58,.4),(8,1,57,.3),(9,2,53,.3),(11,6,50,.25)],g=1,att=.2,rel=1.5,leg=1.08); s.play('cb',[(1,8,26,.25),(9,9,26,.2)],g=.7,att=1.5,rel=3); s.play('sv',[(9,8,81,.12)],g=.2,att=2,rel=3,send=1); return s.mix(False,lufs=-22)
def hung():
    s=Song(96,32); INV=[(b,d,62-(p-62)) for b,d,p in TH]; 
    for b,d,p in INV: s.play('bn',[(b,min(d,1.2),p+12-(12 if p>56 else 0),.45)],g=.6,att=.03,rel=.15,pan=-.2)
    for b in range(32): s.play('cbp',[(b,.7,[38,33,38,32][b%4],.6)],g=.9,rel=.3); (s.play('vap',[(b+.5,.4,[62,65],.4)],g=.45,rel=.2,pan=.4))
    s.drum('EthnicLargeMallet_hit_pp',[(b,.4) for b in range(0,32,4)],pitch=2,g=.6); return s.mix(lufs=-22)
def glass(f,n,a): t=np.arange(n)/SR; return a*(np.sin(2*np.pi*f*t)+.2*np.sin(2*np.pi*f*2.0*t)+.05*np.sin(2*np.pi*f*3*t))
def white():
    s=Song(60,16); n=s.L; y=np.zeros((n,2)); 
    for i,(f,a) in enumerate([(220,.05),(330,.05),(440,.035),(660,.025),(880,.018),(55,.09)]): f=round(f*16)/16; g=glass(f,n,a); y[:,0]+=g*(1 if i%2 else .7); y[:,1]+=g*(.7 if i%2 else 1)
    tk=np.zeros(int(.05*SR)); t=np.arange(len(tk))/SR; tk=np.sin(2*np.pi*2600*t)*np.exp(-t*220)+.5*np.sin(2*np.pi*4100*t)*np.exp(-t*300)
    for b in range(16): i=b*SR; y[i:i+len(tk)]+=tk[:,None]*.09
    return y*.9
def sting(kind):
    s=Song(90,6,4)
    if kind=='crit': s.play('hp',[(i*.09,2,p,.6) for i,p in enumerate([50,57,62,66,69,74,78,81,86])],g=.7,rel=1.2,hum=0); s.play('hn',[(.55,4,[62,66,69],.95)],g=1,att=.02,rel=1.5); s.play('tb',[(.55,4,[50,57],.9)],g=.7,att=.02,rel=1.5); s.play('vn',[(.55,4,[74,78,81,86],.9)],g=.55,att=.02,rel=1.5); s.drum('EthnicLargeMallet_hit_ff',[(.55,1)],pitch=-4); s.drum('gong_hit_ff.wav',[(.55,.7)],g=.6); s.play('tu',[(.55,4,38,.9)],g=.8,rel=1.4)
    if kind=='doom': s.play('tu',[(0,3.5,26,.95)],g=1.1,att=.01,rel=1.4); s.play('cb',[(0,3.5,[26,27],.9)],g=1,att=.01,rel=1.4); s.play('tb',[(0,2.6,[38,39,44],.9)],g=.8,att=.01,rel=1.2); s.drum('EthnicLargeMallet_hit_ff',[(0,1),(.12,.8)],pitch=-9,g=1.2); s.drum('gong_hit_fff',[(0,.8)],pitch=-12,g=.8); s.play('vnt',[(0,3,[62,63],.7)],g=.3,rel=1.6)
    if kind=='yes': s.play('hp',[(0,1.4,62,.6),(.1,1.4,69,.6),(.2,1.6,74,.65)],g=.9,rel=.8,hum=0); s.play('vn',[(.1,1.2,[69,74],.5)],g=.4,att=.05,rel=.8); s.play('hn',[(.1,1.2,[57,62],.6)],g=.6,att=.04,rel=.8)
    if kind=='no': s.play('cbp',[(0,1,33,.8),(.35,1.2,32,.8)],g=1.2,rel=.6,hum=0); s.play('bn',[(0,.3,45,.6),(.35,1,44,.6)],g=.7,rel=.4,hum=0); s.play('vc',[(.35,1.2,[44,50],.4)],g=.4,rel=.6)
    if kind=='spark': s.play('hp',[(i*.07,2,p,.5) for i,p in enumerate([74,78,81,85,90])],g=.8,rel=1.2,hum=0); s.play('sv',[(.2,2,93,.2)],g=.2,att=.3,rel=1)
    y=s.mix(False,lufs={'crit':-14,'doom':-14,'yes':-20,'no':-20,'spark':-22}[kind]); n=int({'crit':5.5,'doom':5,'yes':2.6,'no':2.6,'spark':3}[kind]*SR); y=y[:n]; y[-n//3:]*=np.linspace(1,0,n//3)[:,None]**1.5; return y
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n in('crit','doom','yes','no','spark'): save('st_'+n,sting(n))
        else: save('m_'+n,globals()[n](),loop=n in('dying','camp','dread','fight','fight2','hung','white'))
