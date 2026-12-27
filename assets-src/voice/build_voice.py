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
        for w,t in re.findall(r"(?<![\w.$])([nhbmcaewdkjf])`([^`$]*)`",open(f).read()): L[key(w+'|'+t)]=(w,t)
    return L
CAST={'n':dict(mix={'bm_lewis':.45,'bm_george':.55},speed=.9,pitch=-1.2,room=.10),'h':dict(mix={'bf_alice':.4,'bm_fable':.6},speed=.9,pitch=3.3,room=.07,lively=1),
 'b':dict(mix={'bf_emma':.65,'bf_isabella':.35},speed=.86,pitch=-2.6,room=.08),            # Bet: big, low, unhurried
 'm':dict(mix={'bf_lily':.55,'bf_isabella':.45},speed=.88,pitch=.9,room=.07,old=1),          # Maud: dry, old, amused
 'c':dict(mix={'bm_daniel':.8,'bm_fable':.2},speed=.95,pitch=-.6,room=.07),                  # Crake
 'a':dict(mix={'bm_george':.5,'bf_emma':.5},speed=.84,pitch=0,room=.05,flat=1),              # the ones in white: every word weighed, none of them meant
 'e':dict(mix={'bf_emma':1.0},speed=.82,pitch=-.4,room=.16,flat=.55),                        # the Evenhand
 'w':dict(mix={'bf_emma':1.0},speed=.93,pitch=.8,room=.12),
 'd':dict(mix={'bm_lewis':.45,'bm_george':.55},speed=.82,pitch=-4.0,room=.5,huge=1),
 'k':dict(mix={'bf_lily':.7,'bf_alice':.3},speed=.98,pitch=4.0,room=.07),
 'j':dict(mix={'bm_fable':.8,'bm_daniel':.2},speed=.95,pitch=.8,room=.08),
 'f':dict(mix={'bm_daniel':.5,'bm_lewis':.5},speed=.95,pitch=.3,room=.08,crowd=1)}
FOLK=[({'bm_daniel':.5,'bm_lewis':.5},-.5),({'bf_isabella':.7,'bf_alice':.3},-.8),({'bm_fable':.6,'bm_george':.4},.9),({'bf_emma':.6,'bf_lily':.4},.6),({'bm_george':.6,'bm_daniel':.4},-1.8)]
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
def flat(y,k):  # take the tune out of a voice, and leave the words
    import parselmouth; from parselmouth.praat import call
    q=parselmouth.Sound(y.astype('f8'),SR); m=call(q,'To Manipulation',.01,75,500); pt=call(m,'Extract pitch tier'); med=call(q.to_pitch(None,75,500),'Get quantile',0,0,.5,'Hertz')
    if not med or med!=med: return y
    call(pt,'Formula',f'{med}*(self/{med})^{1-k:.2f}'); call([m,pt],'Replace pitch tier'); return call(m,'Get resynthesis (overlap-add)').values[0]
def aged(y):  # a little shake, and a little air
    t=np.arange(len(y))/SR; d=.00042*np.sin(2*np.pi*5.1*t+1.3*np.sin(2*np.pi*.7*t)); y=np.interp(t+d,t,y); return y*(1+.07*np.sin(2*np.pi*5.1*t+.6))
def huge(y):  # as big as a mountain: an octave underneath, a long way for it to come back from, and the consonants lifted so that you can still follow it
    r=np.random.default_rng(4); n=len(y); t=np.arange(n)/SR; e=np.sqrt(S.lfilter(*S.butter(1,16/(SR/2)),y**2).clip(0)); f0=np.sign(np.sin(2*np.pi*41*t+.6*np.sin(2*np.pi*3*t))); sub=S.lfilter(*S.butter(2,170/(SR/2)),f0*e)*1.1; hi=S.lfilter(*S.butter(2,[1500/(SR/2),4800/(SR/2)],'band'),y)*.8; low=S.lfilter(*S.butter(1,700/(SR/2)),y); y=y+low*.3*np.sin(2*np.pi*41*t)+hi+sub; m=int(SR*2.4); tt=np.arange(m)/SR; ir=r.normal(size=m)*np.exp(-tt*2.6)*(1-np.exp(-tt*40)); b,a=S.butter(2,[90/(SR/2),1900/(SR/2)],'band'); ir=S.lfilter(b,a,ir); ir/=np.sqrt((ir**2).sum()); p=np.pad(y,(0,int(SR*1.6))); d=int(.07*SR); w=S.fftconvolve(p,ir)[:len(p)]; return p+np.concatenate([np.zeros(d),w[:-d]])*.33
def make(who,text):
    m=re.match(r'Shh[.,]?\s*',text)
    if m:
        a=hush(.72 if len(text)<6 else .55); rest=text[m.end():]
        if not rest: return np.pad(a,(int(.02*SR),int(.12*SR)))
        return np.concatenate([a,np.zeros(int(.16*SR)),make(who,rest[0].upper()+rest[1:])])
    import tts
    from kokoro_onnx.tokenizer import Tokenizer
    c=dict(CAST[who]); t=text.replace('“','').replace('”','').replace('’',"'").replace('…','...'); tk=make.tk=getattr(make,'tk',None) or Tokenizer(); p=tk.phonemize(t,'en-gb')
    for a,b in FIX: p=p.replace(a,b)
    if c.get('crowd'): c['mix'],c['pitch']=FOLK[int(key(text),16)%len(FOLK)]
    ms,mp=mood(text) if c.get('lively') else (1,0)
    y,sr=tts.say(p,c['mix'],c['speed']*ms,phon=True); y=np.asarray(y); e=np.abs(y); i=np.nonzero(e>.012)[0]; y=y[max(0,i[0]-600):i[-1]+1800]
    y=tighten(y) if c.get('lively') else y; y=flat(np.asarray(y,'f8'),c['flat']) if c.get('flat') else y; y=shift(y,c['pitch']+mp); y=aged(y) if c.get('old') else y; y=eq(y,'n' if who=='d' else who); y=comp(y); y=huge(y) if c.get('huge') else y; y=room(y,min(.16,c['room'])); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f*8:]*=np.linspace(1,0,f*8)
    act=y[np.abs(y)>.02*np.abs(y).max()]; y=y/np.sqrt((act**2).mean())*10**(-19/20); pk=np.abs(y).max(); y=np.tanh(y*1.05)/1.05 if pk>.8 else y; return y
if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2]); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); L=lines(); todo=[(a,b) for i,(a,b) in enumerate(L.items()) if i%n==k]; done=0
    for h,(w,t) in todo:
        if w not in CAST or os.path.exists(f'{OUT}/{h}.m4a'): continue
        y=make(w,t); subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','40k','-movflags','+faststart',f'{OUT}/{h}.m4a'],input=y.astype('<f4').tobytes(),check=True); open(f'{OUT}/{h}.len','w').write(f'{len(y)/SR:.2f}'); done+=1
    print('part',k,'made',done)
