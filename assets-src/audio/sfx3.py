"""Sounds for the second half."""
import sys; from orch import *; from sfx import R,T,bp,lp,nz,modes,env,hall,add,vs,out; from sfx2 import wood,iron
def ch4():
    f=196; t=T(1.6); y=sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*(2+h*1.1))/h for h in range(1,12))*.6*np.minimum(1,t*2000); y=add(y,bp(nz(.03)*np.exp(-T(.03)*150),1500,9000),0,2); y=add(y,wood(.7,.3),.32,.9); out('snap',hall(y,1.6,.35),.8)
def ch5():
    t=T(1.2); y=np.zeros(10)  # a stone caught before it breaks
    y=add(env(bp(nz(.5),300,2400),.02,.45)*.5,modes([310,520],[14,20],[1,.6],.4),.02,.8); out('catch',hall(y,.8,.2),.6)
    y=np.zeros(10)
    for i in range(12): y=add(y,modes([1800*R.uniform(.9,1.2),2900],[60,80],[1,.5],.08),R.uniform(0,.35),R.uniform(.2,.6))
    out('pages',hall(add(y,env(bp(nz(.5),1200,6000),.2,.25)*.3,0),.7,.2),.35)
    y=modes([880,1318.5,1760],[2.4,3.2,5],[1,.6,.3],3)*np.minimum(1,T(3)*3); out('light',hall(y,2.4,.5,7000),.45)
def ch6():
    t=T(5.4); b=(np.sin(np.pi*np.clip(t/2.3,0,1))**1.3+.9*np.sin(np.pi*np.clip((t-2.7)/2.6,0,1))**1.2); y=(lp(nz(5.4),240)*2.4+bp(nz(5.4),200,900)*.45)*b; g=np.sign(np.sin(2*np.pi*np.cumsum(27+3*np.sin(t*2))/SR)); y=y+lp(g,120)*.8*b; out('breath',hall(y,3,.5,1200),.9)
    t=T(6); f=31+4*np.sin(t*1.3); g=np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sign(np.sin(2*np.pi*np.cumsum(f*1.5)/SR)); y=lp(g,180)*(.6+.4*np.sin(2*np.pi*13*t)**2); y=env(y,1.2,3); y=y+env(bp(nz(6),60,420)*(np.sin(2*np.pi*9*t)>.2),1.2,3)*.7; out('purr',hall(y,2.6,.4,900),.9)
    y=np.zeros(10)  # an eyelid the size of a door
    for i in range(60): y=add(y,wood(R.uniform(.25,.9),.4),R.uniform(0,2.2),R.uniform(.1,.5))
    y=add(y,env(lp(nz(3),320),1.2,1.4)*2.4,0); y=add(y,env(bp(nz(3),400,1800),1,1.6)*.5,0); y=add(y,modes([22,33,49],[1.4,2,3],[1.2,1,.6],3.4),1.9,2); out('lid',hall(y,3.4,.5,1600),.97)
    y=np.zeros(10)  # one beat of the wings
    t=T(2.0); w=np.exp(-((t-.55)/.24)**2); y=lp(nz(2),420)*3*w+bp(nz(2),420,1800)*.7*np.exp(-((t-.62)/.16)**2); y=add(y,modes([26,41],[3,5],[1,.6],1.6),.35,1.6); out('wing',hall(y,2.4,.45,1500),.95)
    t=T(5); y=lp(nz(5),900)*np.clip(t/.5,0,1)*np.exp(-t*.55)*2.2; g=np.sign(np.sin(2*np.pi*np.cumsum(58+30*np.exp(-t*1.2)+6*np.sin(t*23))/SR)); y=y+lp(g,900)*np.clip(t/.25,0,1)*np.exp(-t*.7)*1.5; y=y+bp(g*nz(5),300,3400)*.7*np.exp(-t*.8); y=add(y,modes([29,44,61],[.8,1.3,2],[1,.8,.5],5),0,1.6); y=env(y,.06,1.5); out('dragon',hall(y,4.2,.6,2600),.98)
    y=np.zeros(10)  # rock letting go
    for i in range(50): u=(i/50)**1.5*3; y=add(y,wood(R.uniform(.25,1.3),.6),u,R.uniform(.3,1))
    y=add(y,lp(nz(4)*np.exp(-T(4)*.9),320),.2,2.2); y=add(y,modes([23,37,55],[1.4,2.2,3.4],[1.2,1,.6],4),.3,1.8); out('rock',hall(y,3.4,.5,1800),.97)
if __name__=='__main__': [globals()[a]() for a in sys.argv[1:]]
