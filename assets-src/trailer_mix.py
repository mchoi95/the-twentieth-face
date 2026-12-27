"""The trailer's sound: the game's own music, voices and noises, laid along the shot list. python assets-src/trailer_mix.py out.wav"""
import json,subprocess,sys,os,numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); A=R+'/public/assets/'; SR=48000
J=json.loads(subprocess.run(['node','-e',"import('./tools/trailer-shots.mjs').then(m=>console.log(JSON.stringify({len:m.LENGTH,shots:m.SHOTS.map(s=>[s.id,s.t0,s.dur]),vo:m.VO})))"],cwd=R,capture_output=True,text=True,check=True).stdout); D=json.load(open(R+'/tools/trailer-lines.json')); T={s[0]:s[1] for s in J['shots']}; N=int((J['len']+.5)*SR)
def load(f,sr=SR): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
music,amb,fx,vo=(np.zeros((N,2),np.float32) for _ in range(4))
def put(bus,x,t,g=1,dur=None,fi=.01,fo=.05,loop=False):
    if loop and dur: x=np.tile(x,(int(np.ceil(dur*SR/len(x))),1))
    if dur: x=x[:int(dur*SR)].copy()
    n=len(x); e=np.ones(n); a,b=min(n,int(fi*SR)),min(n,int(fo*SR)); e[:a]*=np.linspace(0,1,a); e[n-b:]*=np.linspace(1,0,b); i=int(t*SR); m=max(0,min(n,N-i)); bus[i:i+m]+=(x*e[:,None]*g)[:m]
def rms(x): return float(np.sqrt((x**2).mean()))+1e-9
M=lambda n,t,g,dur,fi=.5,fo=1.: (lambda x: put(music,x*(.09/rms(x)),t,g,dur,fi,fo,True))(load(A+f'audio/m_{n}.m4a'))
S=lambda n,t,g=.8: put(fx,load(A+f'audio/{n}.m4a'),t,g); W=lambda n,t,d,g: (lambda x: put(amb,x*(.05/rms(x)),t,g,d,.8,.8,True))(load(A+f'audio/a_{n}.m4a'))
for sid,off,w,q in J['vo']:
    d=[d for d in D if d['w']==w and d['text'].startswith(q)][0]; x=load(A+f"voice/{d['file']}.m4a"); put(vo,x*(.115/rms(x[np.abs(x).max(1)>.01])),T[sid]+off)
land=T['s23']+3.75
M('dying',0,.6,T['s05']-.2,2,1.2); W('wind',0,T['s04'],.9); W('fire',T['s02'],T['s04']-T['s02'],.8); S('boots',T['s02']+.3,.5)
S('rattle',T['s05']-.9,.5); [S(f'die{i%6}',T['s05']+t,.9) for i,t in enumerate([.22,.55,.95,1.35,1.75])]; S('hold',T['s05']+1.2,.5)
M('brawl',T['s06'],1.15,T['s18']-T['s06']+.15,.01,.25); S('bighit',T['s06'],.8); S('step',T['s06']+.7,.9); S('roar',T['s06']+.9,.45); W('crowd',T['s07'],T['s10']-T['s07'],.45)
for i,s in enumerate(['s10','s11','s12','s13']): S('slam',T[s],.75); S('beat',T[s],.7)
S('snuffle',T['s12']+.4,.5); S('swing',T['s13']+.2,.7); S('hit',T['s13']+.45,.8); S('scratch',T['s14']+.4,.35); S('spell',T['s14']+1.4,.4); S('crash',T['s15']+.1,.8); S('bonk',T['s15']+.6,.6); S('swing',T['s16']+.1,.6); S('glass',T['s16']+.5,.6); S('crash',T['s16']+1.0,.6)
S('fireball',T['s18']-.05,1.7); W('fire',T['s18'],7.6,1.6); W('rain',T['s18'],7.6,.7); M('after',T['s18']+2.2,.75,5.6,2,1.2); W('river',T['s19']-.4,5.2,1.1); M('river',T['s19']-.5,.85,T['s21']-T['s19']+.7,.8,.7)
S('still',T['s21'],.9); M('white',T['s21'],.8,T['s22']-T['s21']+.3,.3,.6); M('camp',T['s22']-.2,.7,T['s23']-T['s22']+.4,.8,.6); W('fire',T['s22'],4.6,.9)
[S(f'die{i%6}',T['s23']+t,1) for i,t in enumerate([.1,.42,.8,1.2])]; [S('beat',T['s23']+t,g) for t,g in [(1.7,.7),(2.35,.85),(3.0,1.)]]; S('st_crit',land,1.6); S('bighit',land,.7); M('title',T['s24'],1.0,J['len']-T['s24'],.05,1.6)
k=np.convolve(np.abs(vo).max(1),np.ones(SR//5)/(SR//5),'same'); duck=1-.55*np.clip(k/.03,0,1); mix=music*duck[:,None]+amb*(.6+.4*duck[:,None])+fx*.55+vo; mix=mix[:int(J['len']*SR)]; print('peak',np.abs(mix).max()); raw=mix.astype('f4').tobytes(); IN=['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-']
import re; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(IN+['-af','ebur128','-f','null','-'],input=raw,capture_output=True).stderr.decode())[-1]); print('was',I,'LUFS')
subprocess.run(IN+['-v','error','-af',f'volume={-15.5-I:.2f}dB,alimiter=limit=0.89:attack=3:release=80:level=0','-ar','48000',sys.argv[1]],input=raw,check=True)
