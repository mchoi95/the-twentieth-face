"""The second half: chapters four to six, and what comes after."""
import sys; from orch import *; from score import TH,CH,durs,glass,MAJ; from score2 import strict,bell
mj=lambda p:MAJ.get(p,p); W3=lambda seq,k=1.5:[(b*k,d*k,*r) for b,d,*r in seq]
def song():  # the walking song: the same old tune, in three, with everybody joining in low at the end
    s=Song(104,96,5); T=W3(TH,1.5); C=W3(durs(CH,32),1.5)
    for t in(0,48):
        for b in range(0,48,3):
            c=[x[2] for x in C if x[0]<=b+.01][-1]; s.play('cbp',[(b,1.4,c[0]-12,.55)],t0=t,g=.8,rel=.3); s.play('vap',[(b+1,.7,c[1:],.4),(b+2,.7,c[1:],.36)],t0=t,g=.42,rel=.2,pan=.3,send=.25)
    s.play('sv',T,vel=.42,g=.6,oct=12,att=.03,rel=.2,leg=1,send=.35,pan=-.2); s.play('sv',T,t0=48,vel=.5,g=.6,oct=12,att=.03,rel=.2,leg=1,send=.35,pan=-.2); s.play('vc',T,t0=48,vel=.45,g=.8,oct=-12,att=.1,rel=.4,leg=1.05,pan=.15); s.play('va',[(b,d,p-5 if p>62 else p-3) for b,d,p in T],t0=48,vel=.3,g=.4,att=.08,rel=.3,pan=.35)
    s.play('tu',[(90,6,26,.4)],g=.8,att=.8,rel=2,send=.8); s.play('cb',[(88,8,26,.4)],g=.7,att=1,rel=2); return s.mix(lufs=-22.5)
def stand(): return strict(120,96,1,-19.5)
def stone():  # one cello, with nobody else in the room
    s=Song(48,36,5); s.play('vc',[(b+1,d,p) for b,d,p in TH],vel=.36,g=1.15,oct=-12,att=.16,rel=.9,leg=1.08,send=.55); s.play('cb',[(17,8,26,.14),(25,9,26,.16)],g=.5,att=2,rel=3); s.play('vn',[(25,10,[86],.06)],g=.16,att=3,rel=3,send=1); return s.mix(lufs=-25,rt=3.2)
def court():  # lovely, and exactly the same every time
    s=Song(72,48,5); P=[[62,69,74,78,81,78,74,69],[59,66,71,74,78,74,71,66],[55,62,67,71,74,71,67,62],[57,64,69,73,76,73,69,64]]
    for bar in range(12):
        c=P[bar%4]
        for i in range(8): s.play('hp',[(i*.5,1.4,c[i],.34)],t0=bar*4,g=.5,rel=.9,hum=0,send=.8,pan=-.25)
        s.put(bell(440*2**((c[4]+12-69)/12),3,.05),bar*4*s.b,.8,.3,1); s.play('vn',[(0,4,[c[4],c[2]+12],.1)],t0=bar*4,g=.24,att=.5,rel=.5,hum=0,send=1,pan=.3)
    T=[(b,d,mj(p)) for b,d,p in TH]; s.play('fl',[(b,d,p) for b,d,p in T],t0=16,vel=.28,g=.3,oct=12,att=.1,rel=.4,hum=0,send=.9); return s.mix(lufs=-25,rt=4)
def offer():  # everything you want, in D major
    s=Song(56,64); T=[(b,d,mj(p)) for b,d,p in TH if b<14]+[(14,2,64),(16,3,66),(19,1,69),(20,2,74),(22,1,73),(23,1,71),(24,2,69),(26,2,66),(28,4,69)]; CC=durs([(0,[50,57,66]),(4,[47,59,62]),(8,[43,59,62]),(12,[45,57,61]),(16,[50,57,66]),(20,[47,59,62]),(24,[43,59,62]),(26,[45,57,61]),(28,[50,57,66])],32)
    for t in(0,32): s.play('va',[(b,d,c[1:],.22) for b,d,c in CC],t0=t,g=.45,att=1,rel=1.4,pan=.3); s.play('cb',[(b,d,c[0]-12,.2) for b,d,c in CC],t0=t,g=.5,att=.8,rel=1.4); s.play('vnt',[(b,d,[c[1]+24],.07) for b,d,c in CC],t0=t,g=.25,att=1,rel=1.4,pan=-.4,send=1)
    s.play('sv',T,vel=.33,g=.55,oct=12,att=.14,rel=.7,leg=1.06,send=.7); s.play('vc',[(b,d,p) for b,d,p in T],t0=32,vel=.35,g=.8,att=.14,rel=.7,leg=1.06); return s.mix(lufs=-24.5,rt=3.2)
def seats():  # the breath that has been held for fifty years
    s=Song(60,32); n=s.L; s.play('vn',[(0,32,[86],.08)],g=.2,att=2,rel=2,send=1); s.play('vnt',[(0,16,[74,81],.06),(16,16,[74,80],.06)],g=.18,att=2.5,rel=2.5,send=1,pan=.4); s.play('cb',[(0,32,26,.12)],g=.5,att=2,rel=2); s.play('hp',[(3,3,62,.28),(6,1.5,69,.28),(7,4,70,.26),(18,3,62,.26),(21,1.5,69,.26),(22,4,70,.24)],g=.5,rel=2.4,send=1); y=s.mix(lufs=-28,rt=4); return y
def deep():  # something very large, breathing
    s=Song(44,32); s.play('cb',[(0,8,26,.3),(8,8,24,.3),(16,8,26,.3),(24,8,21+2,.3)],g=1,att=2.5,rel=2.5); s.play('tu',[(1,6,26,.25),(9,6,27,.25),(17,6,26,.28),(25,5,33-7,.25)],g=.8,att=2,rel=2,send=.8); s.play('vct',[(0,16,[38,39],.08),(16,16,[38,45],.08)],g=.4,att=4,rel=3,pan=.3); s.drum('EthnicLargeMallet_hit_pp',[(b,.6) for b in range(0,32,8)],pitch=-12,g=1.4); s.drum('gong_hit_mf_2',[(4,.3),(20,.35)],g=.5,pitch=-14); return s.mix(lufs=-24,rt=4.5)
def eye():  # the big one
    s=Song(60,20,8); s.play('cbt',[(0,3,26,.5)],g=.9,att=2.4,rel=.4); s.play('tu',[(2.4,.6,38,.6),(3,7,26,1),(10,9,26,.7)],g=1.2,att=.05,rel=2.5); s.play('tb',[(3,3,[38,50],1),(6,1,[45,57],1),(7,2,[46,58],1),(9,8,[45,57,62],.8)],g=1,att=.03,rel=2.5,pan=.3); s.play('hn',[(3,3,[50,62],1),(6,1,[57,69],1),(7,2,[58,70],1),(9,8,[57,65,69],.8)],g=1.2,att=.03,rel=2.5,pan=-.3); s.play('vnt',[(0,3,[62,63],.3),(3,14,[74,81,86],.75)],g=.45,att=.2,rel=4,pan=-.4); s.play('cb',[(3,16,[26,38],.9)],g=.9,att=.05,rel=4)
    s.drum('EthnicLargeMallet_hit_ff',[(3,1),(3.08,1),(7,.8),(9,1),(13,.6)],pitch=-9,g=1.4); s.drum('gong_hit_fff',[(3,1)],pitch=-12,g=1); s.drum('gong_hit_ff.wav',[(9,.7)],pitch=-7,g=.7); return s.mix(False,lufs=-14.5,rt=4.5)
def him():  # the voice you have known all along, with the lights on
    s=Song(56,64); C=durs(CH,32)
    for t in(0,32): s.play('cb',[(b,d,c[0]-12,.3) for b,d,c in C],t0=t,g=.8,att=.5,rel=1.2); s.play('tu',[(b,d,c[0]-(12 if c[0]>42 else 0),.18) for b,d,c in C],t0=t,g=.5,att=.8,rel=1.2); s.play('va',[(b,d,c[1:],.18) for b,d,c in C],t0=t,g=.36,att=1,rel=1.4,pan=.35)
    s.play('vc',TH,vel=.5,g=1.2,oct=-12,att=.14,rel=.8,leg=1.08); s.play('hn',TH,t0=32,vel=.25,g=.7,oct=-12,att=.2,rel=.8,leg=1.05,pan=-.25,send=.7); s.play('vc',[(b,d,p) for b,d,p in TH if b>=16],t0=32,vel=.45,g=.8,oct=-12,att=.14,rel=.8,leg=1.08); return s.mix(lufs=-23.5,rt=3.4)
def wren():
    s=Song(52,32); s.play('vc',[(b,d,p) for b,d,p in TH],vel=.3,g=.9,att=.16,rel=.8,leg=1.08,pan=.1); s.play('vn',[(0,16,[81],.07),(16,16,[86],.07)],g=.2,att=3,rel=2,send=1); s.play('hp',[(b,3,c[0],.25) for b,d,c in durs(CH,32)],g=.5,rel=2,send=.8,pan=-.3); s.play('va',[(b,d,c[1],.12) for b,d,c in durs(CH,32)],g=.35,att=1.2,rel=1.5,pan=.35); return s.mix(lufs=-26,rt=3.2)
def last():  # a heart, and one note that will not come down
    s=Song(56,16); s.play('vnt',[(0,16,[86],.09)],g=.3,att=1.5,rel=1.5,send=1); s.play('cb',[(0,16,26,.16)],g=.8,att=1.5,rel=1.5)
    for b in range(0,16,2): s.drum('EthnicLargeMallet_hit_pp',[(b,.7),(b+.3,.4)],g=1.3,pitch=-5,send=.3)
    return s.mix(lufs=-25)
def flight():  # wings
    s=Song(96,96,8); T=[(b*1.5,d*1.5,mj(p)) for b,d,p in TH if b<14]+[(21,3,64),(24,4.5,62),(28.5,1.5,69),(30,3,74),(33,1.5,73),(34.5,1.5,71),(36,3,69),(39,3,66),(42,6,74)]; CC=[(b*1.5,d*1.5,c) for b,d,c in durs([(0,[50,57,66]),(4,[43,59,62]),(8,[42,57,62]),(12,[45,57,61]),(16,[50,57,66]),(20,[47,59,62]),(24,[43,59,62]),(26,[45,57,61]),(28,[50,57,66])],32)]
    for r,t in enumerate((0,48)):
        s.play('hn',T,t0=t,vel=.85,g=1.1,att=.04,rel=.4,pan=-.25); s.play('vn',T,t0=t,vel=.75,g=.75,oct=12,att=.06,rel=.4,pan=-.4); s.play('tb',[(b,d,c,.6) for b,d,c in CC],t0=t,g=.45,att=.08,rel=.4,pan=.35); s.play('tu',[(b,d,c[0]-12 if c[0]>40 else c[0],.75) for b,d,c in CC],t0=t,g=.8,att=.05,rel=.4); s.play('cb',[(b,d,c[0]-12,.7) for b,d,c in CC],t0=t,g=.7,rel=.4)
        for b,d,c in CC:
            for i in range(int(d*2)): s.play('vcs',[(b+i*.5,.4,[c[0],c[1],c[2],c[1]][i%4],.55)],t0=t,g=.55,rel=.1,att=.004,pan=.25); s.play('vas',[(b+i*.5,.35,[c[2],c[1]+12,c[2]+12,c[1]+12][i%4],.5)],t0=t,g=.42,rel=.1,att=.004,pan=-.3)
            s.drum('Timpani1_Hit_v3',[(t+b,.9),(t+b+d-1,.5)],g=.6); s.drum('EthnicLargeMallet_hit_f_1',[(t+b+j*1.5,.7) for j in range(int(d/1.5))],g=.6,pitch=-3)
        if r: s.play('fl',[(b,d,p) for b,d,p in T],t0=t,vel=.7,g=.35,oct=24,att=.04,rel=.3,pan=.4)
    s.drum('gong_hit_ff.wav',[(0,.8),(48,.7),(90,.6)],g=.7,pitch=-5); return s.mix(False,lufs=-16.5,rt=3)
def end(tempo=60,hum=.012,cold=0):
    s=Song(tempo,64,5); T=[(b,d,mj(p)) for b,d,p in TH if b<14]+[(14,2,64),(16,3,62),(19,1,69),(20,2,74),(22,1,73),(23,1,71),(24,2,69),(26,2,66),(28,4,62)]; CC=durs([(0,[50,57,66]),(4,[43,59,62]),(8,[42,57,62]),(12,[45,57,61]),(16,[50,57,66]),(20,[47,59,62]),(24,[43,59,62]),(26,[45,57,61]),(28,[50,57,62])],32)
    for t in(0,32):
        for b,d,c in CC:
            for i in range(int(d*2)): s.play('hp',[(b+i*.5,1.8,[c[0],c[1],c[2],c[1]+12,c[2]+12,c[1]+12,c[2],c[1]][i%8],.3)],t0=t,g=.45,pan=-.3,rel=1,send=.6,hum=hum)
        if not cold: s.play('va',[(b,d,c[1:],.2) for b,d,c in CC],t0=t,g=.42,att=.9,rel=1.4,pan=.3); s.play('cb',[(b,d,c[0]-12,.25) for b,d,c in CC],t0=t,g=.6,att=.4,rel=1.2)
    if cold:
        for t in(0,32):
            for b,d,p in T: s.put(bell(440*2**((p+12-69)/12),2.8,.16),(t+b)*s.b,.8,.1,.9)
        s.play('vn',[(0,64,[86,93],.06)],g=.16,att=2,rel=2,send=1,hum=0); return s.mix(lufs=-26,rt=3.4)
    s.play('vc',T,vel=.42,g=1.05,oct=-12,att=.13,rel=.7,leg=1.07); s.play('sv',T,t0=32,vel=.36,g=.5,oct=12,att=.13,rel=.7,leg=1.06,send=.7,pan=-.2); s.play('vc',[(b,d,p) for b,d,p in T if b>=16],t0=32,vel=.35,g=.7,oct=-12,att=.13,rel=.7); return s.mix(lufs=-23,rt=2.8)
def smooth(): return end(60,0,1)
ONCE=('eye','flight')
if __name__=='__main__':
    for n in sys.argv[1:]: save('m_'+n,globals()[n](),loop=n not in ONCE,br=96)
