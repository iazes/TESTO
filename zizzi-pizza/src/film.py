# One continuous take of the whole site. The page is stepped frame by frame, so the take can be rendered in parts that join without a visible cut.
import sys,subprocess,os
from playwright.sync_api import sync_playwright
U='file:///home/claude/zizzi/redesign-zizzi-pizza.html?ora=2026-12-17T18:40';END=62.0
def E(k):k=max(0,min(1,k));return k*k*k*(k*(6*k-15)+10)
def bz(x):
  x=max(0,min(1,x));lo,hi=0,1
  for _ in range(30):
    u=(lo+hi)/2
    if 3*(1-u)**2*u*.68+3*(1-u)*u*u*.19+u**3<x:lo=u
    else:hi=u
  return 3*(1-u)*u*u+u**3
def enc(o):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',o],stdin=subprocess.PIPE)
CUR="""(()=>{const c=document.createElement('div');c.id='cur';c.innerHTML='<svg width="40" height="40" viewBox="0 0 24 24"><path d="M4 2l6 18 3-7 7-3z" fill="#1b1816" stroke="#fff" stroke-width="1.6"/></svg>';c.style.cssText='position:fixed;left:0;top:0;z-index:99;display:none;pointer-events:none;transform-origin:0 0';document.body.append(c);const s=document.createElement('style');s.textContent='html{scroll-behavior:auto!important}*{transition:none!important;animation:none!important}:focus-visible{outline:none!important}';document.head.append(s);
window.TOP=i=>{const e=document.getElementById(i);return i=='end'?document.documentElement.scrollHeight-innerHeight:Math.min(e.offsetTop-68,document.documentElement.scrollHeight-innerHeight)}})()"""
# (arrives at, from section, to section, seconds of travel)
BOC='<svg viewBox="0 0 400 400"><circle cx="200" cy="200" r="190" pathLength="100"/><text x="200" y="214">Zizzi Pizza</text></svg>'
MV=[(18.6,'day','menu',1.6),(25.6,'menu','impasti',1.6),(28.8,'impasti','fratelli',1.5),(31.6,'fratelli','ordina',1.6),(44.6,'ordina','dove',1.6),(46.2,'dove','end',.8)]
ACT=[(20.2,'#ml [data-add="margherita|24"]',0),(21.2,'#ml [data-add="bufala|33"]',0),(22.3,'[data-c="4"]',0),(23.4,'[data-add="alicip|0"]',0),(32.6,'[data-m=c]',0),(33.7,'#ot button',3),(41.9,'#send',0),(47.3,'footer a',0),(49.6,'#side [data-nx]',0),(51.4,'[data-v=tavoli]',0),(53.6,'[data-v=vendite]',0),(58.0,'[data-v=menu]',0),(59.6,'#main label:has([data-it=margherita]) i',0)]
JS="""([sel,i])=>{let e=sel[0]=='T'?document.querySelector(`#bslots [data-t="${sel.slice(1)}"]`):document.querySelectorAll(sel)[i];return e}"""
def run(a,b,out,st=None):
  with sync_playwright() as p:
    br=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=br.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e));g.goto(U);g.wait_for_selector('#boc',state='detached');g.evaluate(CUR);g.evaluate('setT(0)');H=g.evaluate('dy.offsetHeight-pin.offsetHeight')
    if a==0:g.evaluate("(()=>{const b=document.createElement('button');b.id='boc';b.innerHTML=BOC;document.body.append(b)})()".replace('BOC',repr(BOC))+"")
    o=None if st else enc(out+'.tmp.mp4');k=0;pos=[1500,820];src=pos[:];tgt=None;t0=0;bo=False;vt=None;N=round(END*30)
    for n in range(round(a*30),N if b is None else round(b*30)):
      t=n/30
      if a==0 and t<2.2:
        q=bz((t-1.15)/.95);c=100*(1-E((t-.05)/1.0))
        if q>=1:g.evaluate("document.getElementById('boc')?.remove()")
        else:g.evaluate(f"(()=>{{const b=document.getElementById('boc');if(b){{b.style.setProperty('--c','{c}');b.style.setProperty('--a','{130*q}%');b.querySelector('text').style.opacity={max(0,1-max(0,t-1.15)/.25)}}}}})()")
      if not bo:
        if t<17:
          y=H*max(0,min(1,(t-3.4)/13.2));u=max(0,min(1,(t-3.4)/13.2));y=H*(u+ .0*u);g.evaluate(f'scrollTo(0,{y});setT({t})')
        else:
          y=None
          for at,fr,to,d in MV:
            if t>=at-d:y=(fr,to,E((t-at+d)/d))
          fr,to,q=y if y else ('day','menu',0);f=f"{H}" if fr=='day' else f"TOP('{fr}')"
          extra=''
          g.evaluate(f"(()=>{{const a={f},b=TOP('{to}');scrollTo(0,a+(b-a)*{q}{extra})}})()"+(f";setT({t})" if t<19 else ''))
      while k<len(ACT) and ACT[k][0]<t-.04:k+=1
      if t>=19.3 and k<len(ACT):
        tc,sel,i=ACT[k]
        if t>=tc-.8:
          r=g.evaluate("a=>{const e=("+JS+")(a);if(!e)return null;const r=e.getBoundingClientRect();return[r.x+Math.min(r.width*.6,r.width-12),r.y+r.height*.6]}",[sel,i])
          if tgt is None:src=pos[:];t0=t;tgt=1
          if r:q=E((t-t0)/.68);pos=[src[0]+(r[0]-src[0])*q,src[1]+(r[1]-src[1])*q]
        if t>=tc-.001:
          g.evaluate("a=>("+JS+")(a).click()",[sel,i]);g.evaluate("document.querySelectorAll('.ok').forEach(e=>e.id=='ok'||e.classList.remove('ok'))");k+=1;tgt=None
          if sel=='footer a':g.wait_for_timeout(300);bo=True
          if 'vendite' in sel:vt=t
      if 34.4<=t<41.8:
        ty=lambda s,a:s[:max(0,int((t-a)/.1))]
        g.evaluate("([a,b,c,z])=>{const f=document.querySelector('#of');f.nome.value=a;f.tel.value=b;f.via.value=c;if(z)f.zona.value='Celio'}",[ty('Anna Moretti',34.6),ty('333 000 4512',36.1),ty('Via di esempio 12',39.0),t>38.2])
      if vt is not None:
        q=1-(1-min(1,(t-vt)/.8))**3;g.evaluate(f"document.querySelectorAll('.brs i').forEach(b=>{{b.style.transformOrigin='bottom';b.style.transform='scaleY({q})'}});document.querySelectorAll('.hb i').forEach(b=>{{b.style.transformOrigin='left';b.style.transform='scaleX({q})'}})")
      pr=.84 if any(0<=t-x[0]<.12 for x in ACT) else 1
      g.evaluate(f"cur.style.display={'`block`' if 19.3<t<24.2 or t>31.8 else '`none`'};cur.style.transform='translate({pos[0]}px,{pos[1]}px) scale({pr})'")
      if st:
        if any(round(x*30)==n for x in st):g.screenshot(path=f'sf_{n:04d}.png')
      else:o.stdin.write(g.screenshot(type='jpeg',quality=92))
    if o:
      o.stdin.close()
      if o.wait()==0:os.rename(out+'.tmp.mp4',out+'.mp4')
    br.close()
P={'p1':(0,9),'p2':(9,18.6),'p3':(18.6,None)}
if __name__=='__main__':
  s=sys.argv[1];run(*P[s],s,[float(x) for x in sys.argv[2:]] or None)
