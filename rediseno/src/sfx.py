# Synthesised sound effects, timed to the film's scene clock.
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
R=48000;D=44.9;N=int(R*D);out=np.zeros((N,2));rng=np.random.default_rng(7)
def add(s,t,g=1,pan=0):
    i=int(t*R);s=s[:max(0,N-i)];a=(pan+1)*np.pi/4;out[i:i+len(s),0]+=s*g*np.cos(a);out[i:i+len(s),1]+=s*g*np.sin(a)
T=lambda d:np.arange(int(R*d))/R
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def whoosh(d,lo=250,hi=2600):
    t=T(d);n=rng.standard_normal(len(t));k=np.sin(np.pi*t/d)**2
    a=bp(n,lo,lo*3);b=bp(n,hi/3,hi);return (a*(1-k)*.7+b*k)*k*1.6
def note(f,d=.9):
    t=T(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-9*t)+.12*np.sin(6.01*np.pi*f*t)*np.exp(-16*t))*np.exp(-5*t)*np.minimum(1,t/.004)
def click():
    t=T(.06);return bp(rng.standard_normal(len(t)),1500,6000)*np.exp(-130*t)+.5*np.sin(2*np.pi*1700*t)*np.exp(-160*t)
def thunk(f=85):
    t=T(.4);return np.sin(2*np.pi*(f*t+14*(1-np.exp(-30*t))/10))*np.exp(-13*t)*np.minimum(1,t/.002)+.5*bp(rng.standard_normal(len(t)),300,1400)*np.exp(-50*t)
def sheet():
    t=T(.3);e=np.minimum(1,t/.05)*np.exp(-11*t);u=T(.05);s=bp(rng.standard_normal(len(t)),1400,5200)*e;s[:len(u)]+=.5*np.sin(2*np.pi*190*u)*np.exp(-70*u);return s
def slide(d):
    t=T(d);return bp(rng.standard_normal(len(t)),350,1500)*np.sin(np.pi*t/d)**.7*(1+.25*np.sin(2*np.pi*34*t))
INK=[293.66,369.99,440,587.33]
for base in (0.0,41.5):
    for i,f in enumerate(INK):add(note(f),base+.12+i*.16,.22,-.6+i*.4);add(click(),base+.12+i*.16,.12,-.6+i*.4)
for f in (146.83,220,293.66,440):add(note(f,2.4),42.35,.13)
add(whoosh(.9),2.2,.28)
# one paper feed per printed page: 140 pages a minute, louder while the door is open
n=0
while (t:=2.6+n*60/140)<17.7:
    op=np.interp(t,[2.6,6.9,8.2,12.6,13.8,17,17.7],[.10,.10,.22,.22,.10,.09,.0]);add(sheet(),t,op,np.interp(t,[2.6,18],[.25,.3]));n+=1
add(click(),6.85,.35,.2);add(whoosh(1.2,180,1500),6.8,.26,-.1);add(thunk(),8.05,.3,-.2)
add(whoosh(.9,180,1500),12.5,.18,-.1);add(thunk(95),13.15,.34,0);add(slide(.85),13.2,.3,.1);add(thunk(70),14.0,.32,.1)
add(whoosh(1.3),17.65,.3)
for t in (20.6,22.8):
    add(click(),t,.5,.35)
    for i in range(4):add(note(INK[i]*2,.35),t+.05+i*.07,.06,-.4+i*.25)
for t in (25.0,28.8,31.9):add(whoosh(1.3),t,.24)
add(whoosh(.7),35.15,.28);add(note(440,.6),35.55,.16,.1);add(note(587.33,.7),35.68,.16,.5)
for t in (36.75,39.25):add(whoosh(1.1,220,1900),t,.18,.3)
add(whoosh(.8),41.1,.26)
# quiet room, then a low pad that stays under the effects
ir=rng.standard_normal((int(R*1.1),2))*np.exp(-5.5*T(1.1))[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(out[:,c],ir[:,c])[:N] for c in(0,1)],1);out+=.16*wet
t=T(D)[:N]
for f,p in ((73.42,.0),(110,.3),(146.83,-.3),(185,.15)):
    for c in(0,1):out[:,c]+=.011*np.sin(2*np.pi*f*(1+c*.0012)*t+p)*(.8+.2*np.sin(2*np.pi*.07*t+p*5))*np.minimum(1,t/1.5)*np.minimum(1,(D-t)/1.6)
out*=np.minimum(1,(D-t)/.5)[:,None];wavfile.write('sfx.wav',R,(out/np.abs(out).max()*.8*32767).astype(np.int16))
