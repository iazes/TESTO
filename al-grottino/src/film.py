# One continuous take of the whole site. The page is stepped frame by frame, so the take can be rendered in parts that join without a visible cut.
import sys,subprocess,os
from playwright.sync_api import sync_playwright
U='file:///home/claude/grottino/v2/v2.html?ora=2026-12-16T20:40';END=57.0
def E(k):k=max(0,min(1,k));return k*k*k*(k*(6*k-15)+10)
def bz(x):
  x=max(0,min(1,x));lo,hi=0,1
  for _ in range(30):
    u=(lo+hi)/2
    if 3*(1-u)**2*u*.68+3*(1-u)*u*u*.19+u**3<x:lo=u
    else:hi=u
  return 3*(1-u)*u*u+u**3
def enc(o):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',o],stdin=subprocess.PIPE)
CUR="""(()=>{const c=document.createElement('div');c.id='cur';c.innerHTML='<svg width="40" height="40" viewBox="0 0 24 24"><path d="M4 2l6 18 3-7 7-3z" fill="#24100a" stroke="#fff" stroke-width="1.6"/></svg>';c.style.cssText='position:fixed;left:0;top:0;z-index:99;display:none;pointer-events:none;transform-origin:0 0';document.body.append(c);const s=document.createElement('style');s.textContent='html{scroll-behavior:auto!important}*{transition:none!important;animation:none!important}:focus-visible{outline:none!important}';document.head.append(s);
window.TOP=i=>{const e=document.getElementById(i);return i=='end'?document.documentElement.scrollHeight-innerHeight:Math.min(e.offsetTop-72,document.documentElement.scrollHeight-innerHeight)}})()"""
# (arrives at, from section, to section, seconds of travel)
MV=[(18.6,'day','menu',1.6),(23.6,'menu','impasto',1.7),(27.0,'impasto','storia',1.7),(30.4,'storia','lezioni',1.6),(33.0,'lezioni','prenota',1.6),(43.6,'prenota','dove',1.6),(45.6,'dove','end',1.0)]
ACT=[(20.4,'#mt button',0),(33.9,'#bmore',0),(34.4,'#bmore',0),(35.4,'#bdays button',2),(36.6,'T1245',0),(41.2,'#bsend',0),(46.9,'footer a',0),(49.3,'.acts .btn',0),(51.2,'[data-v=sala]',0),(53.6,'[data-v=vendite]',0)]
JS="""([sel,i])=>{let e=sel[0]=='T'?document.querySelector(`#bslots [data-t="${sel.slice(1)}"]`):document.querySelectorAll(sel)[i];return e}"""
def run(a,b,out,st=None):
  with sync_playwright() as p:
    br=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=br.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e));g.goto(U);g.wait_for_selector('#boc',state='detached');g.evaluate(CUR);g.evaluate('setT(0)');H=g.evaluate('dy.offsetHeight-pin.offsetHeight')
    if a==0:g.evaluate("(()=>{const b=document.createElement('button');b.id='boc';b.innerHTML='<span>Al Grottino</span>';document.body.append(b)})()")
    o=None if st else enc(out+'.tmp.mp4');k=0;pos=[1500,820];src=pos[:];tgt=None;t0=0;bo=False;vt=None;N=round(END*30)
    for n in range(round(a*30),N if b is None else round(b*30)):
      t=n/30
      if a==0 and t<2.2:
        q=bz((t-1.1)/.95)
        if q>=1:g.evaluate("document.getElementById('boc')?.remove()")
        else:g.evaluate(f"(()=>{{const b=document.getElementById('boc');if(b){{b.style.setProperty('--a','{130*q}%');b.firstElementChild.style.opacity={max(0,1-max(0,t-1.1)/.25)}}}}})()")
      if not bo:
        if t<17:
          y=H*max(0,min(1,(t-3.4)/13.2));u=max(0,min(1,(t-3.4)/13.2));y=H*(u+ .0*u);g.evaluate(f'scrollTo(0,{y});setT({t})')
        else:
          y=None
          for at,fr,to,d in MV:
            if t>=at-d:y=(fr,to,E((t-at+d)/d))
          fr,to,q=y if y else ('day','menu',0);f=f"{H}" if fr=='day' else f"TOP('{fr}')"
          extra=f"+{190*E((t-35.6)/.8)*(1-E((t-41.0)/.2))}" if to=='prenota' else ''
          g.evaluate(f"(()=>{{const a={f},b=TOP('{to}');scrollTo(0,a+(b-a)*{q}{extra})}})()"+(f";setT({t})" if t<19 else ''))
      while k<len(ACT) and ACT[k][0]<t-.04:k+=1
      if t>=19.3 and k<len(ACT):
        tc,sel,i=ACT[k]
        if t>=tc-.8:
          r=g.evaluate("a=>{const e=("+JS+")(a);if(!e)return null;const r=e.getBoundingClientRect();return[r.x+Math.min(r.width*.6,r.width-12),r.y+r.height*.6]}",[sel,i])
          if tgt is None:src=pos[:];t0=t;tgt=1
          if r:q=E((t-t0)/.68);pos=[src[0]+(r[0]-src[0])*q,src[1]+(r[1]-src[1])*q]
        if t>=tc-.001:
          g.evaluate("a=>("+JS+")(a).click()",[sel,i]);k+=1;tgt=None
          if sel=='footer a':g.wait_for_timeout(300);bo=True
          if 'vendite' in sel:vt=t
      if 37.4<=t<41.1:
        g.evaluate("([a,b])=>{const f=document.querySelector('#bk');f.nome.value=a;f.tel.value=b}",['Anna Moretti'[:int((t-37.4)/.11)],'333 000 4512'[:max(0,int((t-39.0)/.11))]])
      if vt is not None:
        q=1-(1-min(1,(t-vt)/.8))**3;g.evaluate(f"document.querySelectorAll('.brs i').forEach(b=>{{b.style.transformOrigin='bottom';b.style.transform='scaleY({q})'}});document.querySelectorAll('.hb i').forEach(b=>{{b.style.transformOrigin='left';b.style.transform='scaleX({q})'}})")
      pr=.84 if any(0<=t-x[0]<.12 for x in ACT) else 1
      g.evaluate(f"cur.style.display={'`block`' if 19.4<t<21.6 or t>33 else '`none`'};cur.style.transform='translate({pos[0]}px,{pos[1]}px) scale({pr})'")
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
