# Seamless paper tile: soft mottling, fine grain and stray fibres, as black/white specks with alpha.
import numpy as np
from PIL import Image
S=640;r=np.random.default_rng(1924);fy=np.fft.fftfreq(S)[:,None];fx=np.fft.fftfreq(S)[None];q=np.hypot(fx,fy)
def noise(lo,hi):
    n=np.fft.ifft2(np.fft.fft2(r.standard_normal((S,S)))*np.exp(-(q/hi)**2)*(1-np.exp(-(q/lo)**2))).real;return n/n.std()
v=.007*noise(.004,.02)+.020*noise(.08,.2)+.036*noise(.22,.5)
emb=noise(.02,.07);v+=.012*(emb-np.roll(emb,(2,2),(0,1)))          # pressed relief, lit from the top left
f=np.zeros((S,S))
for _ in range(260):
    x,y,a=r.random()*S,r.random()*S,r.random()*6.283;c=r.choice([-1,1],p=[.6,.4])*r.uniform(.05,.13);k=r.normal(0,.045)
    for _ in range(int(r.uniform(14,60))):
        f[int(y)%S,int(x)%S]=c;x+=np.cos(a);y+=np.sin(a);a+=k+r.normal(0,.05)
v=np.clip(v+f,-.26,.26);im=np.zeros((S,S,4),np.uint8);im[...,:3]=np.where(v>0,255,30)[...,None];im[...,3]=(np.abs(v)*255).astype(np.uint8)
Image.fromarray(im).save('paper.webp',quality=55,alpha_quality=70,method=6)
