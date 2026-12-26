"""A small orchestra: plays notes with the public-domain VSCO 2 Community Edition samples (CC0), then a hall."""
import zipfile,io,re,os,json,numpy as np,soundfile as sf,subprocess
from scipy import signal as S
DL=os.environ.get('SAMPLES',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../dl')); SR=44100; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../public/assets/audio'); os.makedirs(OUT,exist_ok=True)
Z=zipfile.ZipFile(f'{DL}/vsco.zip'); NAMES=[i for i in Z.namelist() if i.lower().endswith('.wav')]
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
D={'vc':'Strings/Cello Section/susvib','vcs':'Strings/Cello Section/spic','vct':'Strings/Cello Section/trem','cb':'Strings/Solo Contrabass/SusVib','cbt':'Strings/Solo Contrabass/Trem','cbp':'Strings/Solo Contrabass/Pizz','va':'Strings/Viola Section/susvib','vas':'Strings/Viola Section/spic','vap':'Strings/Viola Section/pizz','vn':'Strings/Violin Section/susVib','vnt':'Strings/Violin Section/Trem','vns':'Strings/Violin Section/Spic','sv':'Strings/Solo Violin/Arco Vib','hn':'Brass/F Horn/sus','tb':'Brass/Tenor Trombone/sus','tu':'Brass/Tuba/sus','hp':'Strings/Harp','cl':'Woodwinds/Clarinet/susLong','bn':'Woodwinds/Bassoon/vib','fl':'Woodwinds/Flute/susvib'}
CACHE=f'{DL}/f0.json'
_w={}
def wav(p):
    if p not in _w: y,sr=sf.read(io.BytesIO(Z.read(p)),always_2d=True); y=y.mean(1); y=y if sr==SR else S.resample_poly(y,SR,sr); a=np.abs(y); i=np.argmax(a>.03*a.max()); _w[p]=y[max(0,i-200):]
    return _w[p]
def f0(y,guess):
    n=min(len(y),SR//2+4000); a=y[4000:n] if n>12000 else y; a=a*np.hanning(len(a)); X=np.abs(np.fft.rfft(a,1<<18)); fr=SR/(1<<18); best=None
    for o in(-24,-12,0,12,24): # which octave is it really in?
        f=440*2**((guess+o-69)/12); c=np.arange(f*.965,f*1.035,fr*2)
        if f<25 or f>4200: continue
        s=np.zeros(len(c)); tot=0
        for h in range(1,9): s+=X[np.minimum((c*h/fr).round().astype(int),len(X)-1)]/h**.3
        half=sum(X[np.minimum((c*(h-.5)/fr).round().astype(int),len(X)-1)] for h in range(1,5)); q=s-1.2*half; i=int(np.argmax(q)); v=q[i]
        if best is None or v>best[0]: best=(v,c[i])
    return 69+12*np.log2(best[1]/440)
def bank(k):
    J=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    if k in J: return J[k]
    d=D[k]; L=[]
    for p in NAMES:
        if f'/{d}/' not in p: continue
        m=re.search(r'_([A-G])(#?)(-?\d)',p.split('/')[-1]); 
        if not m: continue
        g=NN[m[1]]+(1 if m[2] else 0)+12*(int(m[3])+1); v=re.search(r'_v(\d)',p); v=int(v[1]) if v else {'pp':1,'p':1,'mp':2,'mf':2,'f':3,'ff':4}.get((re.search(r'_(pp|p|mp|mf|f|ff)\.',p) or [0,'mf'])[1],2); y=wav(p); L.append([p,g,float(f0(y,g)),v,float(np.sqrt((y[2000:SR]**2).mean()))])
    off=np.median([12*round((a[2]-a[1])/12) for a in L]); # one octave decision per instrument
    L=[[p,g+off+((m-g-off+6)%12-6 if abs((m-g-off+6)%12-6)<.6 else 0),v,r] for p,g,m,v,r in L]; J=json.load(open(CACHE)) if os.path.exists(CACHE) else {}; J[k]=L; json.dump(J,open(CACHE,'w')); return L
rng=np.random.default_rng(5)
def note(k,midi,dur,vel=.6,att=.03,rel=.35):
    B=bank(k); vs=sorted({b[2] for b in B}); want=vs[min(len(vs)-1,int(vel*len(vs)))]; c=sorted(B,key=lambda b:abs(b[1]-midi)*1.0+abs(b[2]-want)*2.5+rng.random()*.4)[0]; y=wav(c[0]); r=2**((midi-c[1])/12); n=int((dur+rel)*SR); src=np.arange(n+8)*r
    if src[-1]>=len(y)-2: # hold long notes by crossfading back into the steady part
        a,b=int(len(y)*.35),int(len(y)*.72); X=int(min(.35*SR,(b-a)*.45)); seg=y[a:b].copy(); parts=y[:b].copy(); t=np.linspace(0,1,X)
        while len(parts)<src[-1]+4: parts[-X:]=parts[-X:]*np.cos(t*np.pi/2)+seg[:X]*np.sin(t*np.pi/2); parts=np.concatenate([parts,seg[X:]])
        y=parts
    o=np.interp(src[:n],np.arange(len(y)),y); e=np.ones(n); A=max(1,int(att*SR)); e[:A]=np.sin(np.linspace(0,np.pi/2,A))**2; R=int(rel*SR); e[-R:]*=np.cos(np.linspace(0,np.pi/2,R))**2
    return o*e/(c[3]+1e-6)*.1*(.25+.95*vel**1.4)
def hit(sub,vel=1,pitch=0,length=None):
    c=[p for p in NAMES if sub in p]; assert c,sub; y=wav(c[int(rng.integers(len(c)))]); 
    if pitch: r=2**(pitch/12); y=np.interp(np.arange(int(len(y)/r)-2)*r,np.arange(len(y)),y)
    if length: n=int(length*SR); y=y[:n].copy(); y[-n//4:]*=np.linspace(1,0,n//4) if len(y)==n else 1
    return y/(np.abs(y).max()+1e-6)*.5*vel
class Song:
    def __init__(s,bpm,beats,tail=4): s.b=60/bpm; s.L=int(round(beats*s.b*SR)); s.n=s.L+int(tail*SR); s.dry=np.zeros((s.n,2)); s.wet=np.zeros((s.n,2))
    def put(s,y,t,g=1,pan=0,send=.35):
        i=int(t*SR); 
        if i<0: y=y[-i:]; i=0
        y=y[:max(0,s.n-i)]; a=(pan+1)*np.pi/4; st=np.stack([y*np.cos(a),y*np.sin(a)],1)*g*1.3; s.dry[i:i+len(y)]+=st; s.wet[i:i+len(y)]+=st*send
    def play(s,k,seq,t0=0,g=1,pan=0,send=.4,vel=.6,oct=0,leg=1.04,att=.05,rel=.4,hum=.012): # seq: [(beat,dur,midi or [midis],vel?)]
        for e in seq:
            v=e[3] if len(e)>3 else vel
            for m in (e[2] if isinstance(e[2],(list,tuple)) else [e[2]]): s.put(note(k,m+oct,e[1]*s.b*leg,min(1,max(.05,v+rng.normal()*.03)),att,rel),(t0+e[0])*s.b+abs(rng.normal())*hum,g,pan,send)
    def drum(s,sub,beats,g=1,pan=0,send=.4,pitch=0,length=None):
        for b in beats: b,v=(b if isinstance(b,tuple) else (b,1)); s.put(hit(sub,v,pitch,length),b*s.b+abs(rng.normal())*.004,g,pan,send)
    def mix(s,loop=True,gain=1,rt=2.4,lufs=-20):
        n=int(rt*SR); t=np.arange(n)/SR; r=np.random.default_rng(9); ir=r.normal(size=(n,2))*np.exp(-t*6.9/rt)[:,None]; ir[:int(.018*SR)]=0; f=S.butter(1,[160/(SR/2),5200/(SR/2)],'band'); ir=S.lfilter(*f,ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([S.fftconvolve(s.wet[:,c],ir[:,c]) for c in(0,1)],1); y=np.zeros((s.n+n,2)); y[:s.n]+=s.dry; y[:len(w)]+=w[:len(y)]*.95
        if loop: # the ring-out of the end folds over the start, so it repeats for ever without a seam
            z=np.zeros((s.L,2)); 
            for i in range(0,len(y),s.L): q=y[i:i+s.L]; z[:len(q)]+=q
            y=z
        hp=S.butter(2,28/(SR/2),'high'); y=S.lfilter(*hp,np.concatenate([y[-SR:],y]) if loop else y,axis=0); y=y[SR:] if loop else y; a=np.sqrt((y**2).mean()+1e-12) if loop else np.sqrt(np.sort((y**2).mean(1))[-int(3*SR):].mean()); y=y*gain*10**(lufs/20)/a; return np.tanh(y*1.1)/1.1
def save(name,y,loop=False,br=112):
    if loop: y=np.concatenate([y,y[:int(.4*SR)]]) # play with loopStart .2 and loopEnd .2+length
    y=np.atleast_2d(y.T).T; subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac',str(y.shape[1]),'-i','-','-c:a','aac','-b:a',f'{br}k','-movflags','+faststart',f'{OUT}/{name}.m4a'],input=y.astype('<f4').tobytes(),check=True)
    L=(len(y)-int(.4*SR))/SR if loop else 0; json.dump({'len':round(len(y)/SR,3),'loop':L},open(f'{OUT}/{name}.json','w')); print(f'{name}: {len(y)/SR:.1f}s peak {np.abs(y).max():.2f} rms {20*np.log10(np.sqrt((y**2).mean())):.1f} dB')
