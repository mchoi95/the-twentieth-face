"""How long would a person have been playing? Adds up a robot's log: every spoken line at its real length, plus a guess for reading a
choice (4 words a second and 2.5 seconds to decide) and for each roll (9 seconds from picking the die up to hearing the answer).
python tools/time.py log.txt ... ; the guesses are guesses. They have not been checked against real people."""
import sys,os,re,json
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'../assets-src/voice')); import build_voice as b
L=b.lines(); M=json.load(open(b.OUT+'/index.json')); by={}
for h,v in L.items(): t=v[1] if isinstance(v,(list,tuple)) else v; by[re.sub(r'\s+',' ',t).strip()]=M.get(h,0)
tot={}
for f in sys.argv[1:]:
    talk=choose=roll=n=un=0; ch={}
    for l in open(f,encoding='utf8'):
        m=re.match(r'(\d+)s \[([^\]]*)\] (.*)',l)
        if m:
            t=re.sub(r'\s+',' ',m[3]).strip(); d=by.get(t,0)
            if not d: un+=1; d=len(t)*.05
            talk+=d+.42; n+=1; c=(m[2].split('.')[0] if '.' in m[2] else 'c1'); ch[c]=ch.get(c,0)+d+.42
        elif l.startswith('  >'): choose+=6; ch[c]=ch.get(c,0)+6
        elif l.startswith('  roll'): roll+=9; ch[c]=ch.get(c,0)+9
    print(f"{f.split('/')[-2]}: {(talk+choose+roll)/60:.1f} min  (talk {talk/60:.1f}, choosing {choose/60:.1f}, rolling {roll/60:.1f}; {n} lines, {un} unvoiced)  "+' '.join(f'{k} {v/60:.1f}' for k,v in ch.items()))
