# Warm score and soft effects. One beat = two printed pages at 140 ppm, so the printer keeps time.
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
R=48000;D=44.9;N=int(R*D);mus=np.zeros((N,2));fx=np.zeros((N,2));rng=np.random.default_rng(7)
def add(b,s,t,g=1,pan=0):
    i=int(t*R);s=s[:max(0,N-i)];a=(pan+1)*np.pi/4;b[i:i+len(s),0]+=s*g*np.cos(a);b[i:i+len(s),1]+=s*g*np.sin(a)
T=lambda d:np.arange(int(R*d))/R
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
lp=lambda x,a:sosfilt(butter(2,a,'low',fs=R,output='sos'),x)
H=lambda m:440*2**((m-69)/12)
def keys(m,d=2.6,v=1):   # electric piano: soft FM tine
    f=H(m);t=T(d);return np.sin(2*np.pi*f*t+v*.9*np.exp(-5*t)*np.sin(2*np.pi*f*t)+.12*np.exp(-18*t)*np.sin(14*np.pi*f*t))*np.exp(-1.7*t)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.2)
def mallet(m,d=1.1):     # wooden mallet
    f=H(m);t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-5*t)+.22*np.sin(2*np.pi*3.93*f*t)*np.exp(-22*t))*np.minimum(1,t/.003)
def pad(m,d):
    f=H(m);t=T(d);e=np.minimum(1,t/.9)*np.minimum(1,(d-t)/.9);return sum(np.sin(2*np.pi*f*k*(1+o)*t+k)/k**2 for k in(1,2,3) for o in(-.0016,.0016))*e*.5
def bass(m,d):
    f=H(m);t=T(d);return (np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*np.minimum(1,t/.02)*np.exp(-1.1*t)*np.minimum(1,(d-t)/.1)
def kick():
    t=T(.35);return np.sin(2*np.pi*(52*t+3.2*(1-np.exp(-28*t))/2))*np.exp(-11*t)*np.minimum(1,t/.004)
def air(d):              # breath of air instead of a hard whoosh
    t=T(d);return lp(bp(rng.standard_normal(len(t)),200,1500),1300)*np.sin(np.pi*t/d)**3
def tap(f=520):
    t=T(.12);return np.sin(2*np.pi*f*t)*np.exp(-45*t)*np.minimum(1,t/.002)
def thud(f=72):
    t=T(.35);return lp(np.sin(2*np.pi*f*t)*np.exp(-14*t)+.2*rng.standard_normal(len(t))*np.exp(-45*t),900)*np.minimum(1,t/.004)
def paper():
    t=T(.22);return lp(bp(rng.standard_normal(len(t)),900,3600),3200)*np.minimum(1,t/.035)*np.exp(-15*t)
def slide(d):
    t=T(d);return bp(rng.standard_normal(len(t)),250,900)*np.sin(np.pi*t/d)
Q=60/70;G0=2.6;BAR=4*Q
CH=dict(D=(38,[57,61,64,66]),B=(35,[57,59,62,66]),G=(31,[55,59,62,66]),A=(33,[57,59,62,64]))
INK=[62,66,69,74]
for i,m in enumerate(INK):add(mus,mallet(m),.15+i*Q/2,.2,-.5+i*.33);add(mus,keys(m,2.2,.5),.15+i*Q/2,.1,-.5+i*.33)
for m in(50,57,62):add(mus,pad(m,3.6),0,.045)
for b,c in enumerate('DBGADBGADBGA'):
    t=G0+b*BAR;L=BAR if b<11 else 2*Q;root,vo=CH[c]
    for i,m in enumerate(vo):add(mus,pad(m,L+.8),t,.034,-.4+i*.27);add(mus,keys(m),t+i*.018,.085,-.35+i*.23)
    if L==BAR:
        for i,m in enumerate(vo[1:]):add(mus,keys(m,1.6,.5),t+2.5*Q+i*.012,.05,.3-i*.2)
    if b>=1:add(mus,bass(root,L),t,.17)
    arp=[vo[0]+12,vo[2]+12,vo[3]+12,vo[1]+12]
    for k in range(int(L/Q)*2):
        if b>=2:add(mus,mallet(arp[k%4]),t+k*Q/2,(.035 if b<5 else .06)*(1.25 if k%4==0 else 1),.45*np.sin(k*1.7))
    if b>=5:
        for k in range(int(L/Q)):
            if k%2==0:add(mus,kick(),t+k*Q,.2)
            add(mus,paper(),t+(k+.5)*Q,.07,.25)
# a simple tune enters with the product comparison
for bt,m in((0,78),(1.5,76),(2,74),(4,71),(5.5,74),(6,73),(8,69),(9.5,71),(10,74),(12,78),(13.5,76),(14,74),(16,74)):add(mus,keys(m,2,.7),G0+5*BAR+bt*Q,.085,.1)
E=G0+11*BAR+2*Q
for i,m in enumerate((38,50,57,62,66,69,74)):add(mus,keys(m,2.9,.6),E+i*.045,.12,-.3+i*.1);add(mus,pad(m,2.9),E,.03)
n=0
while (t:=G0+n*60/140)<17.6:
    add(fx,paper(),t,np.interp(t,[2.6,6.9,8.2,12.6,13.8,17,17.7],[.05,.05,.12,.12,.05,.04,0]),np.interp(t,[2.6,18],[.25,.3]));n+=1
add(fx,air(1.4),6.7,.2);add(fx,thud(),8.05,.2,-.2);add(fx,thud(80),13.15,.22);add(fx,slide(.9),13.2,.1,.1);add(fx,thud(64),14.02,.2,.1)
for t in (2.2,17.65,25.0,28.8,31.9,35.1,41.0):add(fx,air(1.3),t,.2)
for t in (36.75,39.25):add(fx,air(1.1),t,.13,.3)
for t in (20.6,22.8):add(fx,tap(),t,.22,.35);add(fx,tap(780),t+.045,.12,.35)
ir=rng.standard_normal((int(R*1.9),2))*np.exp(-3.4*T(1.9))[:,None]
for c in(0,1):ir[:,c]=lp(ir[:,c],3800)
ir/=np.sqrt((ir**2).sum(0));rv=lambda b:np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1)
out=mus+.3*rv(mus)+fx+.18*rv(fx)
for c in(0,1):out[:,c]=lp(out[:,c],9000)
t=np.arange(N)/R;out*=np.minimum(1,(D-t)/1.2)[:,None];wavfile.write('sfx.wav',R,(out/np.abs(out).max()*.8*32767).astype(np.int16))
