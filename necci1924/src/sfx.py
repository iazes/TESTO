# Cafe waltz with table sounds, timed to the film.
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
from scipy.io import wavfile
R=48000;D=51.0;N=int(R*D);mus=np.zeros((N,2));fx=np.zeros((N,2));rng=np.random.default_rng(24)
def add(b,s,t,g=1,pan=0):
    i=int(t*R)
    if i>=N:return
    s=s[:N-i];a=(pan+1)*np.pi/4;b[i:i+len(s),0]+=s*g*np.cos(a);b[i:i+len(s),1]+=s*g*np.sin(a)
T=lambda d:np.arange(int(R*d))/R
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x);lp=lambda x,a:sosfilt(butter(2,a,'low',fs=R,output='sos'),x);H=lambda m:440*2**((m-69)/12)
C={}
def pluck(m,d=1.9):   # nylon guitar
    if m not in C:
        p=int(R/H(m));x=np.zeros(int(R*d));x[:p]=lp(rng.uniform(-1,1,p),2600);a=np.zeros(p+2);a[0]=1;a[p]=-.5*.9965;a[p+1]=-.5*.9965;y=lfilter([1],a,x);y=lp(y,3600)*np.minimum(1,(d-T(d))/.3);C[m]=y/np.abs(y).max()
    return C[m]
def reed(m,d):        # soft accordion-like lead
    f=H(m);t=T(d);v=1+.004*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.4);ph=2*np.pi*f*np.cumsum(v)/R;return sum(np.sin(k*ph*(1+o))/k**1.5 for k in(1,2,3,4) for o in(0,.0022))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.12)*.4
def bass(m,d=1.3):
    f=H(m);t=T(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)*np.exp(-4*t))*np.minimum(1,t/.008)*np.exp(-2.6*t)
def brush():
    t=T(.16);return bp(rng.standard_normal(len(t)),2500,7000)*np.minimum(1,t/.02)*np.exp(-24*t)
def ding(f,d=1.6,k=3.2):return sum(a*np.sin(2*np.pi*f*r*T(d))*np.exp(-k*q*T(d)) for r,a,q in((1,1,1),(2.76,.45,2.2),(5.4,.2,4)))*np.minimum(1,T(d)/.001)
def cup():
    t=T(.25);return ding(2100,.25,16)*.6+lp(rng.standard_normal(len(t)),1800)*np.exp(-60*t)*.5
def thud():
    t=T(.25);return np.sin(2*np.pi*120*t)*np.exp(-26*t)+.3*lp(rng.standard_normal(len(t)),900)*np.exp(-50*t)
def tap(f=620):
    t=T(.09);return np.sin(2*np.pi*f*t)*np.exp(-55*t)*np.minimum(1,t/.002)
def bird(f):
    t=T(.16);return np.sin(2*np.pi*(f*t+1400*np.sin(np.pi*t/.16)*t*.35))*np.sin(np.pi*t/.16)**2
def air(d):
    t=T(d);return lp(bp(rng.standard_normal(len(t)),200,1400),1300)*np.sin(np.pi*t/d)**3
Q=.5;BAR=1.5
# G major, eight-bar loop: G Em Am D | G C D G
CH={'G':(43,[59,62,67]),'E':(40,[59,64,67]),'A':(45,[60,64,69]),'D':(38,[60,62,66]),'C':(36,[60,64,67])};PR='GEADGCDG'
MEL=[[(0,74,2),(2,71,1)],[(0,67,3)],[(0,72,1),(1,71,1),(2,69,1)],[(0,66,2),(2,69,1)],[(0,71,1),(1,74,1),(2,79,1)],[(0,76,2),(2,72,1)],[(0,69,1),(1,74,1),(2,66,1)],[(0,67,3)]]
for b in range(32):
    t=b*BAR+.1;r,v=CH[PR[b%8]];add(mus,bass(r),t,.2);add(mus,pluck(r+12),t,.16,-.2)
    for k in(1,2):
        for i,m in enumerate(v):add(mus,pluck(m),t+k*Q+i*.011,.10,-.35+i*.3)
        if b>=5:add(mus,brush(),t+k*Q,.035,.3)
    if 2<=b<8:                      # picked melody first, reed joins with the aperitivo
        for q,m,l in MEL[b%8]:add(mus,pluck(m),t+q*Q,.2,.2)
    elif b>=8 and not 12<=b<14:
        for q,m,l in MEL[b%8]:add(mus,reed(m,l*Q*.95),t+q*Q,.055 if b<26 else .07,.12);add(mus,pluck(m),t+q*Q,.09,.25)
E=48.1
for i,m in enumerate((43,55,59,62,67,74,79)):add(mus,pluck(m,2.8 if m not in C else 1.9),E+i*.05,.2,-.3+i*.1)
add(mus,reed(71,2.3),E,.05);add(mus,reed(79,2.3),E+.1,.04)
for t0 in(.5,1.3,3.0,3.5,4.4,4.6):add(fx,bird(3000+500*rng.random()),t0,.05,.6-1.2*rng.random());add(fx,bird(3500),t0+.14,.035,.4)
# plates land on the tiles
for t in(7.0,7.15,10.65,10.8,14.35,14.5):add(fx,thud(),t,.2,rng.uniform(-.3,.3));add(fx,cup(),t+.02,.09,rng.uniform(-.4,.4))
add(fx,cup(),3.4,.16,.3);add(fx,ding(1568,2,3.5),11.3,.075,-.2);add(fx,ding(1760,2,3.5),11.33,.06,.25)
for k in range(9):                  # crickets under the dinner scene
    for j in range(3):
        u=T(.04);add(fx,np.sin(2*np.pi*4300*u)*np.sin(np.pi*u/.04),14.6+k*.42+j*.055,.018,.5)
for t in(5.4,9.1,12.8,18.1,41.5,47.1):add(fx,air(1.3),t,.17)
for t in(19.5,20.0,21.1,22.4,26.7,30.6,32.9,36.6):add(fx,tap(),t,.2,.2);add(fx,tap(900),t+.04,.1,.2)
for i in range(12):add(fx,tap(1500),23.3+i*.1,.035,.1)
for i in range(12):add(fx,tap(1350),24.8+i*.09,.035,.1)
for t in(26.85,30.75):add(fx,ding(1318.5,1.8,3),t,.07);add(fx,ding(1975.5,1.8,3),t+.12,.06,.2)
for i in range(5):add(mus,pluck(67+[0,4,7,12,16][i]),36.7+i*.08,.08,-.3+i*.15)
ir=rng.standard_normal((int(R*1.4),2))*np.exp(-4.4*T(1.4))[:,None]
for c in(0,1):ir[:,c]=lp(ir[:,c],4200)
ir/=np.sqrt((ir**2).sum(0));rv=lambda b:np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1)
out=mus+.2*rv(mus)+fx+.2*rv(fx);t=np.arange(N)/R;out*=np.minimum(1,(D-t)/.9)[:,None];wavfile.write('sfx.wav',R,(out/np.abs(out).max()*.8*32767).astype(np.int16))
