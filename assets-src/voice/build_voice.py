"""Finds every spoken line in src/story, speaks it with the open Kokoro voices, treats it, and saves one small file per line.
Run: build_voice.py <part> <parts>   (several parts can run side by side; finished lines are skipped)"""
import re,sys,glob,os,json,subprocess,numpy as np
from scipy import signal as S
os.environ.setdefault('OMP_NUM_THREADS','1')
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'); OUT=f'{R}/public/assets/voice'; os.makedirs(OUT,exist_ok=True)
def key(t):
    h=0x811c9dc5
    for c in t.encode('utf-8'): h=((h^c)*0x01000193)&0xffffffff
    return f'{h:08x}'
def lines():
    L={}
    for f in sorted(glob.glob(f'{R}/src/story/*.js')):
        for w,t in re.findall(r"(?<![\w.$])([nhbmg])`([^`$]*)`",open(f).read()): L[key(w+'|'+t)]=(w,t)
    return L
CAST={'n':dict(mix={'bm_lewis':.45,'bm_george':.55},speed=.9,pitch=-1.2,room=.10),'h':dict(mix={'bf_alice':.4,'bm_fable':.6},speed=.9,pitch=3.3,room=.07,lively=1)}
FIX=[('hˈiəliz','hɛɹˈiːliːz'),('hˈiəlˌiz','hɛɹˈiːliːz'),('ɡˈaləʊɡˌast','ɡˈaləʊɡˌɑːst')]
SR=24000
def shift(y,st):  # resample: size of the creature as well as pitch
    if not st: return y
    r=2**(st/12); return S.resample_poly(y,1000,int(round(1000*r)))
def room(y,amt,seed=1):
    r=np.random.default_rng(seed); n=int(SR*.5); t=np.arange(n)/SR; ir=r.normal(size=n)*np.exp(-t*11)*(1-np.exp(-t*300)); b,a=S.butter(2,[200/(SR/2),3800/(SR/2)],'band'); ir=S.lfilter(b,a,ir); ir/=np.sqrt((ir**2).sum()); w=S.fftconvolve(np.pad(y,(0,n)),ir)[:len(y)+n]; return np.pad(y,(0,n))+w*amt*4*.3
def tighten(y,most=.24):  # somebody who chatters does not leave a full stop's worth of silence between two thoughts
    n=int(SR*.01); e=np.sqrt(np.convolve(y**2,np.ones(n)/n,'same')); q=e<.012*max(1e-6,np.abs(y).max()); out=[]; i=0; N=len(y); keep=int(most*SR)
    while i<N:
        j=i
        while j<N and q[j]==q[i]: j+=1
        seg=y[i:j]
        if q[i] and j-i>keep:
            a=seg[:keep//2].copy(); b=seg[-(keep-keep//2):].copy(); f=min(len(a),len(b),240); a[-f:]*=np.linspace(1,0,f); b[:f]*=np.linspace(0,1,f); seg=np.concatenate([a,b])
        out.append(seg); i=j
    return np.concatenate(out)
def mood(t):  # quick when he is excited, slow when he is not
    x=t.count('!')/max(1,len(re.findall(r'[.!?]',t))); return (1.07 if x>.4 else 1.0 if '?' in t else .95),(.7 if x>.4 else .3 if '?' in t else -.3)
def eq(y,who):
    b,a=S.butter(2,70/(SR/2),'high'); y=S.lfilter(b,a,y)
    if who=='n': b,a=S.butter(1,190/(SR/2)); y=y+.35*S.lfilter(b,a,y); b,a=S.butter(1,7500/(SR/2)); y=S.lfilter(b,a,y)*.85+y*.15
    return y
def comp(y):
    e=np.sqrt(S.lfilter(*S.butter(1,12/(SR/2)),y**2).clip(1e-9)); g=(np.maximum(e,.05)/.05)**-.35; return y*g
def hush(sec=.62,seed=3):  # a real 'shh': the voice model reads the letters out, so this one is made from breath
    r=np.random.default_rng(seed); n=int(SR*sec); x=r.normal(size=n); b,a=S.butter(2,[2300/(SR/2),6800/(SR/2)],'band'); y=S.lfilter(b,a,x); b,a=S.iirpeak(3300/(SR/2),2.2); y=y+1.6*S.lfilter(b,a,y); t=np.arange(n)/SR; e=np.minimum(1,t/.07)*np.minimum(1,(sec-t)/.24)**1.3*(1+.12*np.sin(t*23)); return y*e/np.abs(y*e).max()*.34
def make(who,text):
    m=re.match(r'Shh[.,]?\s*',text)
    if m:
        a=hush(.72 if len(text)<6 else .55); rest=text[m.end():]
        if not rest: return np.pad(a,(int(.02*SR),int(.12*SR)))
        return np.concatenate([a,np.zeros(int(.16*SR)),make(who,rest[0].upper()+rest[1:])])
    import tts
    from kokoro_onnx.tokenizer import Tokenizer
    c=CAST[who]; t=text.replace('“','').replace('”','').replace('’',"'").replace('…','...'); tk=make.tk=getattr(make,'tk',None) or Tokenizer(); p=tk.phonemize(t,'en-gb')
    for a,b in FIX: p=p.replace(a,b)
    ms,mp=mood(text) if c.get('lively') else (1,0)
    y,sr=tts.say(p,c['mix'],c['speed']*ms,phon=True); y=np.asarray(y); e=np.abs(y); i=np.nonzero(e>.012)[0]; y=y[max(0,i[0]-600):i[-1]+1800]
    y=tighten(y) if c.get('lively') else y; y=shift(y,c['pitch']+mp); y=eq(y,who); y=comp(y); y=room(y,c['room']); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f*8:]*=np.linspace(1,0,f*8)
    act=y[np.abs(y)>.02*np.abs(y).max()]; y=y/np.sqrt((act**2).mean())*10**(-19/20); pk=np.abs(y).max(); y=np.tanh(y*1.05)/1.05 if pk>.8 else y; return y
if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2]); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); L=lines(); todo=[(a,b) for i,(a,b) in enumerate(L.items()) if i%n==k]; done=0
    for h,(w,t) in todo:
        if w not in CAST or os.path.exists(f'{OUT}/{h}.m4a'): continue
        y=make(w,t); subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','40k','-movflags','+faststart',f'{OUT}/{h}.m4a'],input=y.astype('<f4').tobytes(),check=True); open(f'{OUT}/{h}.len','w').write(f'{len(y)/SR:.2f}'); done+=1
    print('part',k,'made',done)
