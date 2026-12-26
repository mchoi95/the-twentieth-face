import sys; from orch import *
R=np.random.default_rng(11); T=lambda d: np.arange(int(d*SR))/SR
def bp(y,lo,hi,o=2): lo=max(lo,20); return S.lfilter(*S.butter(o,[lo/(SR/2),min(hi,20000)/(SR/2)],'band'),y)
def lp(y,f,o=2): return S.lfilter(*S.butter(o,f/(SR/2)),y)
def nz(d): return R.normal(size=int(d*SR))
def modes(fs,ds,am,d): t=T(d); return sum(a*np.sin(2*np.pi*f*t+R.uniform(0,6))*np.exp(-t*k) for f,k,a in zip(fs,ds,am))
def env(y,a,r,p=1): n=len(y); e=np.ones(n); A=int(a*SR); e[:A]=np.linspace(0,1,A)**p; B=int(r*SR); e[-B:]*=np.linspace(1,0,B)**1.6; return y*e
def hall(y,rt=1.4,w=.35,dark=4000):
    n=int(rt*SR); t=np.arange(n)/SR; ir=R.normal(size=(n,2))*np.exp(-t*6.9/rt)[:,None]; ir=np.stack([bp(ir[:,c],140,dark) for c in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); y=y if y.ndim==2 else np.stack([y,y],1); o=np.zeros((len(y)+n,2)); o[:len(y)]+=y
    for c in(0,1): q=S.fftconvolve(y[:,c],ir[:,c]); o[:len(q),c]+=q*w
    return o
def add(a,b,t,g=1): i=int(t*SR); n=max(len(a),i+len(b)); o=np.zeros(n); o[:len(a)]+=a; o[i:i+len(b)]+=b*g; return o
def vs(sub,p=0): y=hit(sub,1,p); return y
def out(name,y,peak=.7,br=80):
    y=y/np.abs(y).max()*peak; k=np.nonzero(np.abs(y if y.ndim==1 else y.max(1))>.0015)[0][-1]; y=y[:min(len(y),k+2000)]; n=min(1500,len(y)//4); f=np.linspace(1,0,n); y=y.copy(); y[-n:]=(y[-n:].T*f).T; save(name,y,br=br)
def die(i): # carved bone landing on horn: a hard click, a hollow body, a little skitter
    r=np.random.default_rng(100+i); k=r.uniform(.92,1.1); y=modes([1180*k,1930*k,3080*k,4650*k,6900*k],[55,75,110,160,240],[1,.75,.55,.4,.25],.22); y+=modes([212*k,338*k,520*k],[24,34,48],[1.1,.7,.45],.22)*.9; c=nz(.012)*np.exp(-T(.012)*500); y=add(y,bp(c,1800,12000),0,1.6); return hall(y,.7,.16,5000)
def fx():
    for i in range(6): out(f'die{i}',die(i),.75)
    t=T(3); r=np.zeros(len(t)); # rattle while you hold it
    for k in range(70): j=k*3/70+R.uniform(-.012,.012); q=die(k%6)[:int(.12*SR),0]*R.uniform(.25,.8); a=int(max(0,j)*SR); q=q[:len(r)-a]; r[a:a+len(q)]+=q
    r=np.roll(r,0); out('rattle',lp(r,5200),.35)
    y=env(bp(nz(1.5),300,1400),1.3,.12,2.2)*.5+env(np.sin(2*np.pi*np.cumsum(np.linspace(55,82,len(T(1.5))))/SR),1.3,.12,2); out('hold',hall(y,.8,.2),.5)
    b=modes([48,71,96],[9,14,20],[1,.5,.3],.5)*np.minimum(1,T(.5)*90); out('beat',add(b,b*.7,.29),.8)
    y=env(bp(nz(1.25),500,5200),.95,.18,1.7)+.35*env(bp(nz(1.25),180,600),1.,.2,1.7); out('gasp',hall(y,.9,.2),.55)
    y=modes([31,44,67,103],[5,7,10,18],[1,.8,.5,.3],1.6); y=add(y,lp(nz(.5)*np.exp(-T(.5)*9),420),0,.7); c=sum(np.roll(np.pad(bp(nz(.02)*np.exp(-T(.02)*200),500,4000),(0,SR)),int(R.uniform(0,.35)*SR))*R.uniform(.1,.4) for _ in range(9)); y=add(y,c,.02,.7); out('step',hall(y,2,.4,1800),.85)
    t=T(4.2); f=46+9*np.sin(t*2.1)+4*np.sin(t*5.3); g=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.4+np.sin(2*np.pi*np.cumsum(f*.5)/SR); cr=(np.sin(2*np.pi*np.cumsum(9+5*np.sin(t*1.7))/SR)>.985).astype(float); cr=bp(cr*R.uniform(.4,1,len(t)),200,2600)*9; y=lp(g,300,2)+.8*cr+.4*bp(nz(4.2),90,380); y=env(y,.9,2,1.5); y=add(y,vs('gong_hit_mf_2',-14)[:4*SR],.4,.9); out('reveal',hall(y,2.6,.6,1800),.85)
    t=T(.45); y=env(bp(nz(.45),1200,7000),.004,.4)*np.exp(-t*9)+.7*env(np.sin(2*np.pi*np.cumsum(620*np.exp(-t*3))/SR),.004,.3)*np.exp(-t*8); out('sneeze',hall(add(env(bp(nz(.2),900,4000),.18,.02)*.25,y,.24),.6,.2),.6)
    t=T(1.6); y=env(lp(nz(1.6),900),.12,1.2)*1.2+env(bp(nz(1.6),900,5000),.05,1.4)*.5; k=sum(np.roll(np.pad(bp(nz(.01),1500,9000),(0,int(1.5*SR))),int(R.uniform(0,1)*SR))*R.uniform(.2,1) for _ in range(24)); out('whoosh',hall(add(y,k,0,.6),1.2,.25),.75)
    t=T(.7); w=np.exp(-((t-.32)/.12)**2); y=bp(nz(.7),120,900)*w+.4*bp(nz(.7),900,3000)*np.exp(-((t-.36)/.07)**2); out('swing',hall(y,1,.25),.7)
    def wood(k,d=.5): return modes([140*k,233*k,390*k,610*k,980*k],[16,22,30,42,60],[1,.8,.6,.4,.3],d)
    y=add(wood(1),bp(nz(.09)*np.exp(-T(.09)*60),700,7000),0,1.1); y=add(y,wood(1.7,.3),.05,.4); out('hit',hall(y,.9,.25),.85)
    y=add(y,vs('EthnicLargeMallet_hit_ff',-3),0,1.3); 
    for j in range(7): y=add(y,wood(R.uniform(1.2,3),.25),.03+j*.05,R.uniform(.2,.5))
    out('bighit',hall(y,1.8,.4),.95)
    y=add(modes([62,95,140],[14,20,28],[1,.7,.4],.5),lp(nz(.2)*np.exp(-T(.2)*24),900),0,.9); out('hurt',hall(y,.8,.2),.9)
    y=np.zeros(10); 
    for j in range(34): u=(j/34)**1.4*2.3; y=add(y,wood(R.uniform(.5,2.2),.5),u,R.uniform(.3,.9)*(1.2-.6*j/34))
    y=add(y,modes([34,52,78],[3.5,5,8],[1,.7,.4],2),1.9,2.2); y=add(y,lp(nz(1.6)*np.exp(-T(1.6)*3),700),1.9,.8); out('fall',hall(y,2.4,.45,2600),.95)
    y=np.zeros(10)
    for j in range(17): k=R.uniform(.7,1.3); q=modes([95*k,170*k,310*k],[28,36,50],[1,.6,.4],.2)+.0; y=add(y,add(q,bp(nz(.03),400,2500)*.5,0),R.uniform(0,1.3),R.uniform(.4,1))
    out('boots',hall(y,1,.25),.75)
    t=T(2.6); y=env(bp(nz(2.6),200,3200),2.35,.05,3)+env(np.sin(2*np.pi*np.cumsum(np.linspace(110,880,len(t)))/SR)*.3,2.35,.05,3); out('still',hall(y,.3,.05),.6)
    y=modes([2600,4100],[90,120],[1,.4],.12); out('cut',y,.5)
    y=bp(nz(.09),1800,8000)*np.exp(-T(.09)*38)+.4*modes([380],[60],[1],.09); out('tap',y,.32)
    y=env(bp(nz(.35)*(.6+.4*np.sin(T(.35)*90)),2500,9000),.03,.25); out('scratch',y,.2)
    y=modes([523.25,783.99,1046.5,1567.98],[3,4,5,7],[.8,.6,.5,.3],1.6)*np.minimum(1,T(1.6)*40); out('note',hall(y,1.6,.4),.35)
def loops():
    n=12*SR; y=lp(R.normal(size=n+SR),420)*.5+bp(R.normal(size=n+SR),500,1800)*.08; y=y*(.8+.2*lp(R.normal(size=n+SR),2,1)*60).clip(.4,1.4)
    for _ in range(150): i=int(R.uniform(0,n-3000)); k=R.uniform(.002,.012); c=bp(nz(k+.004),R.uniform(700,2500),R.uniform(4000,11000))*np.exp(-T(k+.004)*R.uniform(150,500)); y[i:i+len(c)]+=c[:len(y)-i]*R.uniform(.4,2.4)*.8
    f=np.linspace(0,1,SR); z=y[:n].copy(); z[:SR]=y[:SR]*np.sqrt(f)+y[n:n+SR]*np.sqrt(1-f); z2=np.stack([z,np.roll(z,int(.011*SR))*.85],1); save('a_fire',z2/np.abs(z2).max()*.42,loop=True,br=80)
    n=20*SR; t=np.arange(n)/SR; w=np.zeros((n,2)); base=R.normal(size=(n,2))
    for c in(0,1):
        X=np.fft.rfft(base[:,c]); fr=np.fft.rfftfreq(n,1/SR); X*=1/(1+(fr/260)**1.6)*(fr>50); q=np.fft.irfft(X,n); X2=np.fft.rfft(np.roll(base[:,c],77)); X2*=np.exp(-((fr-520)/90)**2)+.6*np.exp(-((fr-790)/70)**2); h=np.fft.irfft(X2,n); g=.5+.5*np.sin(2*np.pi*t*2/20+c); g2=(.5+.5*np.sin(2*np.pi*t*3/20+1.3*c))**2; w[:,c]=q/q.std()*(.55+.45*g)+h/h.std()*.35*g2
    save('a_wind',w/np.abs(w).max()*.4,loop=True,br=64)
if __name__=='__main__': [globals()[a]() for a in sys.argv[1:]]
