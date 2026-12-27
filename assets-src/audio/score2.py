"""Chapter two onwards. Everything still comes out of the one theme."""
import sys; from orch import *; from score import TH,CH,durs,glass
def tune(bars,u=1):  # a jig, written as six eighths to the bar: a number is a note, 0 holds the last one, -1 is a rest
    out=[]; i=0
    for b in bars:
        for p in b:
            if p>0: out.append([i*u,u,p])
            elif p==0 and out: out[-1][1]+=u
            i+=1
    return [tuple(q) for q in out]
A=[[62,65,69,70,69,67],[69,0,65,62,64,65],[67,0,64,60,64,67],[65,64,62,61,0,57],[62,65,69,70,69,67],[69,0,74,72,70,69],[70,69,67,69,67,64],[62,0,0,62,0,-1]]
B=[[69,72,77,76,74,72],[74,0,70,65,0,70],[72,0,69,65,69,72],[70,69,67,64,0,60],[69,72,77,76,74,72],[74,76,77,74,0,69],[70,69,67,69,67,64],[62,0,0,62,0,-1]]
CA=[(38,[57,62,65]),(38,[57,62,65]),(36,[55,60,64]),(33,[57,61,64]),(38,[57,62,65]),(38,[57,62,65]),(43,[58,62,67]),(38,[57,62,65])]; CB=[(41,[57,60,65]),(34,[58,62,65]),(41,[57,60,65]),(36,[55,60,64]),(41,[57,60,65]),(34,[58,62,65]),(33,[57,61,64]),(38,[57,62,65])]
def night():
    s=Song(56,32); C=durs(CH,32); s.play('cb',[(b,d,c[0]-12,.28) for b,d,c in C],g=.7,att=.6,rel=1.5); s.play('vnt',[(0,8,[74,77],.12),(8,8,[72,77],.12),(16,8,[74,81],.14),(24,8,[73,76],.12)],g=.22,att=2.5,rel=2,pan=-.4,send=.9)
    s.play('bn',[(b,d,p) for b,d,p in TH if b<14],vel=.35,g=.5,oct=-12,att=.1,pan=.2); s.play('cl',[(b,d,p) for b,d,p in TH if b>=16],vel=.3,g=.4,att=.1,pan=-.2)
    for b in range(0,32,2): s.play('hp',[(b+.5,1.8,[62,65,69,65][(b//2)%4]+(0 if b%8<4 else 12),.25)],g=.5,pan=-.3,rel=1.2,send=.8)
    return s.mix(lufs=-25)
def inn():
    s=Song(350,384,3); L=tune(A+A+B+B)
    for r in(0,1):
        t=r*192; s.play('sv',[(b,d*.86,p) for b,d,p in L],t0=t,vel=.55,g=.62,oct=12,att=.012,rel=.09,leg=1,send=.22,pan=-.15)
        if r: s.play('cl',[(b,d*.8,p) for b,d,p in L],t0=t,vel=.5,g=.5,att=.015,rel=.08,leg=1,send=.2,pan=.3); s.play('fl',[(b,d*.8,p) for b,d,p in L if b>=96],t0=t,vel=.5,g=.34,oct=12,att=.015,rel=.08,leg=1,send=.25,pan=.45)
        for i,(bs,ch) in enumerate((CA+CA+CB+CB)):
            q=t+i*6; s.play('cbp',[(0,2,bs-12 if bs>38 else bs,.7),(3,2,(bs+7 if bs<37 else bs-5),.6)],t0=q,g=.8,rel=.2); s.play('vap',[(2,.8,ch,.5),(5,.8,ch,.45)],t0=q,g=.4,rel=.15,pan=.35,send=.2)
            s.drum('EthnicLargeMallet_hit_pp',[(q,.7),(q+3,.45),(q+5,.25)],g=.55,pitch=4,send=.15)
    return s.mix(lufs=-22,rt=1.2)
def brawl():
    s=Song(432,192,3); L=tune(A+B+A+B)
    s.play('vn',[(b,d*.8,p) for b,d,p in L],vel=.75,g=.6,oct=12,att=.008,rel=.07,leg=1,send=.25,pan=-.3); s.play('cl',[(b,d*.8,p) for b,d,p in L],vel=.7,g=.42,att=.01,rel=.07,leg=1,pan=.35); s.play('hn',[(b,d*.9,p) for b,d,p in L if b>=96 and d>=2 or b%6==0 and b>=96],vel=.8,g=.55,att=.01,rel=.1,leg=1,pan=.2)
    for i,(bs,ch) in enumerate((CA+CB)*2):
        q=i*6; s.play('tu',[(0,1.6,bs,.8),(3,1.6,bs-5,.75)],t0=q,g=.75,att=.01,rel=.12); s.play('vas',[(j,.5,ch,.55) for j in(1,2,4,5)],t0=q,g=.34,rel=.08,att=.004,pan=.3,send=.2); s.drum('EthnicLargeMallet_hit_f_1',[(q,.9),(q+3,.7)],g=.7,pitch=1,send=.2); s.drum('EthnicLargeMallet_hit_mf',[(q+2,.35),(q+5,.45)],g=.5,pitch=6,send=.2)
        if i%8==7: s.drum('Timpani1_Hit_v3',[(q+3,.8),(q+4,.6),(q+5,.9)],g=.6)
    return s.mix(lufs=-19.5,rt=1.3)
def hush():
    s=Song(60,32); s.play('vnt',[(0,10,[81,82],.1),(10,11,[80,81],.1),(21,11,[81,86],.1)],g=.2,att=3,rel=3,send=1,pan=-.3); s.play('cb',[(0,16,38,.2),(16,16,37,.2)],g=.7,att=2,rel=2)
    INV=[(b,d,150-p) for b,d,p in TH if b<30]; s.play('hp',[(b,2.4,p,.3) for b,d,p in INV],g=.6,rel=1.6,send=.9,pan=.1); return s.mix(lufs=-26,rt=3.4)
MJ={65:66,70:71,72:73,58:59,53:54,41:42,60:61}
def river():
    s=Song(116,192,5); T=[(b*3,d*3,p) for b,d,p in TH]; C=[(b*3,d*3,c) for b,d,c in durs(CH,32)]
    for t in(0,96):
        for b,d,c in C:
            ar=[c[0],c[1],c[2],c[1]+12,c[2],c[1]]; s.play('cb',[(b,d,c[0]-12,.3)],t0=t,g=.6,att=.3,rel=1)
            for i in range(int(d)): s.play('hp',[(b+i,2.6,ar[i%6],.28+.12*(i%6==0))],t0=t,g=.44,pan=-.3,rel=1,send=.5)
    s.play('vc',T,vel=.42,g=.9,att=.15,rel=.6,leg=1.05,pan=.15); s.play('va',[(b,d,c[1:],.22) for b,d,c in C],t0=96,g=.4,att=1,rel=1.2,pan=.3); s.play('fl',[(b,d,p) for b,d,p in T if b<48],t0=96,vel=.35,g=.35,oct=12,att=.12,rel=.5,send=.7,pan=-.2); s.play('sv',[(b,d,p) for b,d,p in T if b>=48],t0=96,vel=.35,g=.4,oct=12,att=.12,rel=.6,send=.7)
    return s.mix(lufs=-24)
def strict(bpm=120,beats=72,lift=0,lufs=-21):  # the ones in white: always six, never late, never louder
    s=Song(bpm,beats,3); rows=[38,38,45,38,38,44]
    for t in range(0,beats,6):
        k=(t//6)%4; sh=[0,0,1,-1][k]
        for i in range(12): s.play('vcs',[(i*.5,.35,rows[(i//2)%6]+sh,.6)],t0=t,g=.7,rel=.08,att=.003,hum=0,send=.2,pan=.2); (s.play('vns',[(i*.5,.3,[86,81][i%2]+sh,.4)],t0=t,g=.3,rel=.06,att=.003,hum=0,send=.3,pan=-.35) if lift else 0)
        s.play('cbp',[(0,1.5,26+sh+12,.8)],t0=t,g=.9,rel=.3,hum=0); s.drum('EthnicLargeMallet_hit_f_1',[(t,1)],g=.9,pitch=-5); s.drum('EthnicLargeMallet_hit_mf',[(t+3,.5)],g=.7,pitch=-3)
        s.play('vnt',[(0,6,[74+sh,75+sh],.15+.05*lift)],t0=t,g=.3,att=.02,rel=.05,hum=0,send=.6)
        if lift: s.play('hn',[(0,3,[50+sh,57+sh],.6),(3,3,[51+sh,57+sh],.6)],t0=t,g=.6,att=.02,rel=.1,hum=0); s.play('tu',[(0,6,26+sh,.7)],t0=t,g=.6,att=.02,rel=.1,hum=0)
    y=s.mix(lufs=lufs); n=len(y); t=np.arange(int(.05*SR))/SR; tk=np.sin(2*np.pi*2600*t)*np.exp(-t*220)+.5*np.sin(2*np.pi*4100*t)*np.exp(-t*300); b=60/bpm
    for i in range(beats): q=int(i*b*SR); m=min(len(tk),n-q); y[q:q+m]+=tk[:m,None]*.075
    return y
def stand1(): return strict()
ONCE=()
if __name__=='__main__':
    for n in sys.argv[1:]: save('m_'+n,globals()[n](),loop=n not in ONCE,br=96)
