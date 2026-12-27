import sys; from orch import *; from sfx import R,T,bp,lp,nz,modes,env,hall,add,vs,out
def wood(k,d=.5): return modes([140*k,233*k,390*k,610*k,980*k],[16,22,30,42,60],[1,.8,.6,.4,.3],d)
def iron(k,d=.3): return modes([720*k,1130*k,1790*k,2600*k,4100*k],[26,34,46,60,90],[.8,1,.7,.5,.3],d)
def ch2():
    y=env(bp(nz(.28),500,3000),.12,.05)*.5; y=add(y,wood(1.6,.25),.26,1.2); y=add(y,iron(1.2,.12),.27,.3); out('hatch',hall(y,.7,.2),.6)
    y=np.zeros(10)
    for i in range(3): y=add(y,env(bp(nz(.16),900,5200),.05,.04)*.35,i*.52); y=add(y,iron(.8+.08*i,.3),i*.52+.15,1); y=add(y,wood(.8,.3),i*.52+.15,1.1)
    y=add(y,env(bp(nz(.9)*(1+.6*np.sin(T(.9)*70)),250,900),.2,.4)*.5,1.7); out('bolts',hall(y,1,.25),.7)
    y=env(lp(nz(1.4),1400),.01,1.2)*1.2+env(bp(nz(1.4),1500,7000),.03,1.2)*.8; y=add(y,modes([70,110],[9,14],[1,.6],.5),0,1.4)
    for i in range(26): q=T(.09); f=R.uniform(500,1800); y=add(y,np.sin(2*np.pi*(f*q+f*3*q*q))*np.exp(-q*45),R.uniform(.25,1.5),R.uniform(.08,.3))
    out('splash',hall(y,1.4,.3),.85)
    y=np.zeros(10)
    for t in(0,.26,.52): y=add(y,wood(1.3,.3),t,1); y=add(y,bp(nz(.02)*np.exp(-T(.02)*220),900,5000),t,.8)
    out('knock',hall(y,.7,.22),.75)
    y=np.zeros(10)
    for i in range(16): y=add(y,wood(R.uniform(.6,2.4),.4),R.uniform(0,.55)**1.3,R.uniform(.3,1))
    for i in range(9): y=add(y,iron(R.uniform(1.4,3.2),.25),R.uniform(.05,.7),R.uniform(.08,.3))
    y=add(y,modes([64,98],[14,20],[1,.6],.5),0,1.5); out('crash',hall(y,1,.28),.9)
    y=add(wood(.55,.7),modes([48,77,120],[9,13,20],[1,.7,.4],.8),0,1.5); y=add(y,lp(nz(.5)*np.exp(-T(.5)*11),900),0,1)
    for i in range(5): y=add(y,wood(R.uniform(1,2),.3),.12+i*.09,.5)
    out('slam',hall(y,1.4,.32),.95)
    y=add(modes([410,612,1180],[13,20,40],[1,.6,.3],.5),wood(2.2,.2),0,.9); out('bonk',hall(y,.6,.15),.7)
    t=T(4.6); g=1-np.exp(-t*3.5); y=env(lp(nz(4.6),700),.35,3.6)*2.2*g+env(bp(nz(4.6),700,5200),.25,3.8)*.8; y=add(y,modes([28,41,57,83],[1.6,2.2,3.2,5],[1.2,1,.7,.4],4),.55,2.6); y=add(y,lp(nz(2)*np.exp(-T(2)*3),1500),.55,1.6); y=add(np.zeros(len(y)),y,0)
    for i in range(60): y=add(y,bp(nz(.012),1200,9000),R.uniform(.9,4),R.uniform(.1,.7))
    pre=env(bp(nz(.6),300,2600),.56,.03,3)*.5; out('fireball',hall(add(pre,y,.42),3,.5,2600),.97)
    y=add(iron(.55,.35),wood(.7,.4),0,1.4); y=add(y,bp(nz(.05)*np.exp(-T(.05)*90),1200,9000),0,1.2); y=add(y,modes([55],[12],[1],.5),0,1); out('nail',hall(y,1.6,.35),.95)
    y=np.zeros(10)
    for i in range(46): k=R.uniform(1,3.4); y=add(y,modes([1900*k,3100*k,4700*k],[24,34,50],[1,.6,.4],.3),abs(R.normal())*.35,R.uniform(.1,.7))
    y=add(y,wood(.9,.4),0,2); y=add(y,bp(nz(.3)*np.exp(-T(.3)*16),2500,12000),0,2); out('glass',hall(y,1,.25),.8)
    y=np.zeros(10)
    for i,p in enumerate([74,81,86,90,93]): f=440*2**((p-69)/12); y=add(y,modes([f,f*2.01,f*3.02],[3,5,8],[.6,.25,.1],1.6)*np.minimum(1,T(1.6)*30),i*.055)
    y=add(y,env(bp(nz(1.2),1800,8000),.5,.6)*.22,0); out('spell',hall(y,1.8,.5),.5)
def ch3():
    t=T(2.6); f=74+22*np.sin(t*5.2)*np.exp(-t*.3); y=lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.4,420)*env(np.ones(len(t)),.4,1.2)
    for i in range(7): y=add(y,env(bp(nz(.17),260,2100),.09,.07,1.6)*.8,.15+i*.21+R.uniform(-.02,.02),1)
    y=add(y,env(bp(nz(1),120,900),.3,.6),1.6,.9); out('snuffle',hall(y,1.2,.3,2400),.75)
    y=np.zeros(10)
    for i in range(70): f=440*2**((R.choice([74,76,81,83,86,88,93,95,98])-69)/12); y=add(y,modes([f,f*2.76],[4,8],[.5,.14],1.1)*np.minimum(1,T(1.1)*60),4.2*(i/70)**1.5+R.uniform(0,.1),R.uniform(.12,.5))
    out('stars',hall(y,3,.6,7000),.6)
    t=T(1.3); y=env(lp(nz(1.3),900),.05,.06)*2+env(bp(nz(1.3),900,6000),.08,.05); fd=np.sin(2*np.pi*np.cumsum(np.where((t*7).astype(int)%2==0,587,659)*(1+.02*np.sin(t*40)))/SR); y=y+.35*bp(np.sign(fd),400,3000)*(t>.15); bk=lambda: env(bp(np.sign(np.sin(2*np.pi*np.cumsum(420*np.exp(-T(.12)*3))/SR)),300,2600),.005,.08); y=add(y,bk(),.2,.8); y=add(y,bk(),.48,.8); y=add(y,bk(),.95,.8); out('roar',y,.85)
    y=modes([2450,5380,8200],[2.2,4,8],[1,.5,.2],2.2)*np.minimum(1,T(2.2)*900); y=y*(1+.4*np.sin(2*np.pi*11*T(2.2))); out('coin',hall(y,1,.2),.5)
    t=T(6); g=np.clip(t/1.7,0,1)**2; y=lp(nz(6),260)*2.6*g+bp(nz(6),260,1500)*1.2*g+bp(nz(6),1500,8000)*.5*np.clip((t-.9)/1.0,0,1); y*=np.where(t>3.2,np.exp(-(t-3.2)*1.1),1); y=add(y,modes([24,35,52],[1.2,1.8,3],[1.3,1,.6],3.5),1.8,3)
    for i in range(24): y=add(y,wood(R.uniform(.35,1.6),.5),1.9+R.uniform(0,1.8),R.uniform(.5,1.6))
    out('flood',hall(y,3,.4,2400),.97)
    y=add(iron(1.3,.2)*.5,wood(.7,.5),.02,1.2); out('latch',hall(y,.9,.25),.6)
def level():
    s=Song(92,8,4); s.play('hp',[(i*.16,2,p,.55) for i,p in enumerate([50,57,62,66,69,74,78,81])],g=.7,rel=1.2,hum=0); s.play('hn',[(1.3,1,62,.6),(2.3,1,69,.7),(3.3,3,74,.75)],g=.9,rel=.8,att=.04); s.play('vn',[(3.3,3,[78,81],.5)],g=.5,att=.2,rel=1.2); s.play('vc',[(1.3,5,[50,57],.5)],g=.6,att=.3,rel=1.2); s.drum('EthnicLargeMallet_hit_mf',[(3.3,.8)],pitch=-4); y=s.mix(False,lufs=-18); n=int(5.6*SR); y=y[:n]; y[-SR:]*=np.linspace(1,0,SR)[:,None]; save('level',y)
def seam(y,sec): # loop a noise bed without a join
    n=int(sec*SR); f=np.linspace(0,1,SR)[:,None]; z=y[:n].copy(); z[:SR]=y[:SR]*np.sqrt(f)+y[n:n+SR]*np.sqrt(1-f); return z
def loops2():
    n=14*SR; y=np.stack([bp(R.normal(size=n+SR),900,9000)*.35+lp(R.normal(size=n+SR),500)*.35 for _ in(0,1)],1)
    for _ in range(1500): i=int(R.uniform(0,n)); q=T(.012); f=R.uniform(1500,6500); c=np.sin(2*np.pi*f*q)*np.exp(-q*R.uniform(250,600))*R.uniform(.1,1.1); a=R.uniform(0,1); y[i:i+len(c),0]+=c*a; y[i:i+len(c),1]+=c*(1-a)
    z=seam(y,14); save('a_rain',z/np.abs(z).max()*.34,loop=True,br=72)
    n=16*SR; y=np.zeros((n+SR,2)); t=np.arange(n+SR)/SR
    for c in(0,1): y[:,c]=lp(R.normal(size=n+SR),340)*1.3*(1+.3*np.sin(2*np.pi*t*2/16+c))+bp(R.normal(size=n+SR),400,2200)*.16
    for _ in range(300): i=int(R.uniform(0,n)); d=R.uniform(.03,.11); q=T(d); f=R.uniform(260,900); c=np.sin(2*np.pi*(f*q+f*R.uniform(2,6)*q*q))*np.exp(-q*R.uniform(20,50))*R.uniform(.05,.3)*np.minimum(1,q*400); a=R.uniform(0,1); y[i:i+len(c),0]+=c*a; y[i:i+len(c),1]+=c*(1-a)
    z=seam(y,16); save('a_river',z/np.abs(z).max()*.42,loop=True,br=72)
    n=20*SR; t=np.arange(n)/SR; y=np.zeros((n,2))
    for c in(0,1):
        X_=np.fft.rfft(R.normal(size=n)); fr=np.fft.rfftfreq(n,1/SR); X_*=1/(1+(fr/70)**2.4)*(fr>18); q=np.fft.irfft(X_,n); y[:,c]=q/q.std()*(.6+.4*np.sin(2*np.pi*t*2/20+c*.7)); y[:,c]+=.5*np.sin(2*np.pi*round(41*20)/20*t+c)*(.5+.5*np.sin(2*np.pi*t*3/20))
    save('a_deep',y/np.abs(y).max()*.45,loop=True,br=64)
def crowd():  # thirty people talking at once: made out of the same voices, with the words worn off
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../voice')); import tts
    V=['bm_george','bm_daniel','bm_lewis','bm_fable','bf_emma','bf_alice','bf_isabella','bf_lily']; TX=["So I said to him, that's never your goat, that's my goat.","Pass the bread along, would you? No, the other bread.","It was twice the size of a house, and it had his hat on.","My wife's cousin saw the whole thing from the hill.","Go on, one more. It's free, isn't it? It's all free.","Ha! That's what they said about the last one!","I haven't been dry since the spring, and that's the truth.","He never paid me for the cart, and now he says he did."]
    n=16*SR; y=np.zeros((n+4*SR,2)); C=[]
    for i,t in enumerate(TX):
        q,_=tts.say(t,{V[i]:1.0},1.05); q=S.resample_poly(np.asarray(q),147,80); C.append(q/np.abs(q).max())
    for k in range(64):
        q=C[k%8]; r=R.uniform(.86,1.16); q=np.interp(np.arange(int(len(q)/r)-1)*r,np.arange(len(q)),q); far=R.uniform(.12,1); q=lp(q,900+2400*(1-far))*(1-.75*far); i=int(R.uniform(0,16)*SR); a=R.uniform(.1,.9); q=q[:len(y)-i]; y[i:i+len(q),0]+=q*a; y[i:i+len(q),1]+=q*(1-a)
    y[:4*SR]+=y[n:n+4*SR]; y=y[:n]; h=hall(y,1.1,.5,2600); z=h[:n].copy(); z[:len(h)-n]+=h[n:]
    for _ in range(26): i=int(R.uniform(0,15)*SR); q=iron(R.uniform(2,4.5),.14)*R.uniform(.02,.09); z[i:i+len(q)]+=q[:,None]
    save('a_crowd',z/np.abs(z).max()*.5,loop=True,br=72)
if __name__=='__main__': [globals()[a]() for a in sys.argv[1:]]
