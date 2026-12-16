import sys,subprocess,base64,os
from playwright.sync_api import sync_playwright
A=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'];R='file:///home/claude/necci/';U=R+'redesign-v2.html?ora=2026-12-16T19:40'
def E(k):k=max(0,min(1,k));return 4*k**3 if k<.5 else 1-(-2*k+2)**3/2
F=base64.b64encode(open('font/package/files/bricolage-grotesque-latin-standard-normal.woff2','rb').read()).decode()
import re
P=base64.b64encode(open('paper.webp','rb').read()).decode();SV=re.search(r'<svg width="0".*?</svg>',open('src.html').read(),re.S)[0]
G="@font-face{font-family:Georgia;font-style:italic;src:url(data:font/woff2;base64,"+base64.b64encode(open("gel/package/files/gelasio-latin-400-italic.woff2","rb").read()).decode()+")}"
CSS="<meta charset=utf-8>"+SV+"<style>"+G+"body::after{content:'';position:fixed;inset:0;background:url(data:image/webp;base64,"+P+") 0 0/480px;pointer-events:none;z-index:9}.t i{filter:url(#cut)}@font-face{font-family:A;src:url(data:font/woff2;base64,"+F+");font-weight:200 800;font-stretch:75% 100%}*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;overflow:hidden;font-family:A;background:#f7d589;color:#142f29;position:relative}h1{font:italic 190px/.95 Georgia;letter-spacing:-.065em}p{font-size:38px;margin-top:44px;font-weight:500}.c{position:absolute;left:110px;top:50%;transform:translateY(-54%);width:1500px}.t{position:absolute;bottom:0;left:0;right:0;height:120px;overflow:hidden}.t i{position:absolute;width:60px;height:60px}</style>"
TI="<div class=t>"+''.join(f"<i style='left:{c*40}px;top:{r*40}px;background:{'#fff' if (c+r)%2 else ('#0d4d43' if (c*3+r*5)%4<2 else '#46b295')}'></i>" for c in range(48) for r in range(2))+"</div>"
CARD={'a':('Il Necci, dal mattino a notte fonda','Proposta di redesign per necci1924.com. Concept non pubblicato.'),'f':('Ci vediamo al Pigneto?','Sito, prenotazioni e gestionale. Da adattare insieme al vostro locale.')}
D={'a':2.2,'b':16.6,'c':10,'d':13.4,'e':5.4,'f':3.4}
def bz(x):
  x=max(0,min(1,x));lo,hi=0,1
  for _ in range(30):
    u=(lo+hi)/2
    if 3*(1-u)**2*u*.68+3*(1-u)*u*u*.19+u**3<x:lo=u
    else:hi=u
  return 3*(1-u)*u*u+u**3
def enc(o):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',o],stdin=subprocess.PIPE)
CUR="""(()=>{const c=document.createElement('div');c.id='cur';c.innerHTML='<svg width="40" height="40" viewBox="0 0 24 24"><path d="M4 2l6 18 3-7 7-3z" fill="#17150f" stroke="#fff" stroke-width="1.6"/></svg>';c.style.cssText='position:fixed;left:0;top:0;z-index:99;display:none;pointer-events:none';document.body.append(c);const s=document.createElement('style');s.textContent='html{scroll-behavior:auto!important}*{transition:none!important;animation:none!important}.pause{visibility:hidden}';document.head.append(s)})()"""
def run(seg,st=None):
  with sync_playwright() as p:
    b=p.chromium.launch(args=A);N=round(D[seg]*30)
    if seg=='e':
      os.makedirs('ph',exist_ok=True);g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5);g.goto(U);g.add_style_tag(content=G);g.evaluate('document.fonts.load("italic 40px Georgia")');g.evaluate(CUR);g.evaluate("document.getElementById('curtain').remove()") if seg!='b' else None;H=g.evaluate('dy.offsetHeight-pin.offsetHeight')
      for n in (range(N) if not st else [int(x*30) for x in st]):
        t=n/30;q=E((t-.9)/1.2)+E((t-2.6)/1.2)+E((t-4.2)/1.2);g.evaluate(f'scrollTo(0,{H*q/3});setT({t+20})');g.screenshot(path=f'ph/{n}.jpg',type='jpeg',quality=90)
      g.evaluate("document.querySelector('.top').style.position='static';dy.style.display='none';scrollTo(0,document.querySelector('#prenota').offsetTop-60)");g.screenshot(path='ph/book.jpg',type='jpeg',quality=90)
      g.evaluate("location.hash='#gestionale'");g.wait_for_timeout(300);g.evaluate("S.sel=null;S.mode='lista';render()");g.screenshot(path='ph/bo.jpg',type='jpeg',quality=90);g.close()
    g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e))
    if seg in 'af':g.set_content(CSS+'<style>.r{font:600 21px/1 A;letter-spacing:.17em;text-transform:uppercase;margin:0 0 34px}.t{height:80px}.t i{width:40px;height:40px}'+('body{background:#142f29;color:#f9f2da}' if seg=='f' else '')+'</style>'+f'<div class=c><p class=r>Pigneto, Roma &nbsp; / &nbsp; {"Prologo" if seg=="a" else "Sipario"}</p><h1>{CARD[seg][0]}</h1><p>{CARD[seg][1]}</p></div>'+TI)
    elif seg=='e':
      open('phones.html','w').write(CSS+"<style>body{background:#b6d0af}.p{position:absolute;top:76px;width:420px;height:906px;border-radius:52px;background:#17150f;padding:13px}.p div{border-radius:40px;overflow:hidden;height:880px;background:#fff}.p img{width:394px;display:block}</style><div class=c style='width:520px;left:80px'><p style='font:600 21px/1 A;letter-spacing:.17em;text-transform:uppercase;margin:0 0 30px'>In tasca</p><h1 style='font-size:118px'>Tutto anche dal telefono</h1></div>"+''.join(f'<div class=p style="left:{x}px"><div><img src="{s}"></div></div>' for x,s in((610,''),(1045,'ph/book.jpg'),(1480,'ph/bo.jpg'))));g.goto(R+'phones.html')
    else:
      g.goto(U);g.add_style_tag(content=G);g.evaluate('document.fonts.load("italic 40px Georgia")');g.evaluate(CUR);g.evaluate("document.getElementById('curtain').remove()") if seg!='b' else None;g.evaluate('setT(0)');H=g.evaluate('dy.offsetHeight-pin.offsetHeight')
      if seg=='b':g.evaluate('''(()=>{const c=document.getElementById('curtain'),a=c.firstElementChild.getBoundingClientRect(),b=document.querySelector('header .logo').getBoundingClientRect(),s=document.createElement('style');c.blur();s.textContent='#curtain{opacity:.998}#curtain:before{transform:translateY(calc(var(--a)*-101%))!important}#curtain:after{transform:translateY(calc(var(--b)*-101%))!important}html{overflow:auto!important}';document.head.append(s);window.CT=(q,a1,b1)=>{const c=document.getElementById('curtain');if(!c)return;if(q>=1){c.remove();return}c.style.setProperty('--a',a1);c.style.setProperty('--b',b1);const p=c.firstElementChild;p.style.transform=`translate(${X*q}px,${Y*q}px) scale(${1+(Z-1)*q})`;p.style.color=q>.64?'var(--end)':''};const X=b.x+b.width/2-a.x-a.width/2,Y=b.y+b.height/2-a.y-a.height/2,Z=b.width/a.width})()''')
      if seg=='c':g.evaluate("scrollTo(0,document.getElementById('prenota').offsetTop-72)")
      if seg=='d':
        g.evaluate("""(()=>{const tb=freeTable(addD(romeNow().d,2),1230,4,'Giardino');const b={id:DB.n++,d:addD(romeNow().d,2),t:1230,n:4,zone:'Giardino',table:tb.id,name:'Anna Moretti',tel:'333 000 4512',note:'Tavolo in giardino',s:'new',src:'Sito',amt:0};DB.b.push(b);save();S.last=b.id;location.hash='#gestionale'})()""")
    g.wait_for_timeout(400);o=None if st else enc(seg+'.tmp.mp4');did=set();pos=[1500,900];mv=None
    def at(sel,i=0):
      r=g.evaluate("([s,i])=>{const r=document.querySelectorAll(s)[i].getBoundingClientRect();return[r.x+r.width*.55,r.y+r.height*.55]}",[sel,i]);return r
    # cursor script: time of click, selector, index
    ACT={'c':[(1.1,'#bmore',0),(1.6,'#bmore',0),(2.7,'#bdays button',2),(4.0,'#bslots button',-2),(8.3,'#bsend',0)],'d':[(2.2,'.acts .btn',0),(4.5,'#bonav [data-v=sala]',0),(8.2,'#bonav [data-v=vendite]',0)]}.get(seg,[])
    k=0;src=list(pos);tgt=None;t0=0;vt=None
    for j,n in enumerate(range(N)):
      t=n/30
      if seg in 'af':
        q=1-(1-min(1,t/.7))**4;g.evaluate(f"document.querySelector('.c').style.opacity={q};document.querySelectorAll('.t i').forEach((e,i)=>e.style.transform='scale('+Math.max(0,Math.min(1,({t}-i*.007)/.22))+')')")
      elif seg=='b':
        k1=t-.9;u=t-2
        if t<2.1:g.evaluate(f"CT({bz(k1/.82) if k1<.82 else 1},{bz((k1-.15)/.68)},{bz(k1/.68)})")
        if st and not any(int(x*30)==n for x in st):continue
        g.evaluate(f"scrollTo(0,{H*(E((u-2.2)/2)+E((u-5.8)/2)+E((u-9.4)/2))/3});setT({t})")
      elif seg in 'cd':
        if k<len(ACT):
          tc,sel,i=ACT[k]
          if tgt is None and t>=tc-.75:
            if sel=='#bslots button':i=g.evaluate("[...document.querySelectorAll('#bslots button')].findIndex(b=>b.dataset.t==1230)")
            tgt=at(sel,i);src=list(pos);t0=t
          if tgt:q=E((t-t0)/.65);pos=[src[0]+(tgt[0]-src[0])*q,src[1]+(tgt[1]-src[1])*q]
          if t>=tc and tgt:
            if sel=='#bslots button':i=g.evaluate("[...document.querySelectorAll('#bslots button')].findIndex(b=>b.dataset.t==1230)")
            g.evaluate("([s,i])=>document.querySelectorAll(s)[i].click()",[sel,i]);k+=1;tgt=None
            if 'vendite' in sel:vt=t
        if seg=='c':
          if t<8.3:g.evaluate(f"scrollTo(0,document.getElementById('prenota').offsetTop-72+{210*E((t-4.2)/.7)})")
          else:g.evaluate("scrollTo(0,document.getElementById('prenota').offsetTop-72)")
          if t>=4.9:
            nm='Anna Moretti'[:int((t-4.9)/.1)];tl='333 000 4512'[:max(0,int((t-6.4)/.09))]
            if t<8.2:g.evaluate("([a,b])=>{const f=document.querySelector('#bk');f.nome.value=a;f.tel.value=b}",[nm,tl])
        else:
          if 5.2<t<7.4:
            v=1110+30*round(5*E((t-5.2)/2));g.evaluate(f"if(S.time!={v}){{S.time={v};S.sel=null;render()}}")
          if vt is not None:
            q=1-(1-min(1,(t-vt)/.8))**3;g.evaluate(f"document.querySelectorAll('.brs i').forEach(b=>{{b.style.transformOrigin='bottom';b.style.transform='scaleY({q})'}});document.querySelectorAll('.hb i').forEach(b=>{{b.style.transformOrigin='left';b.style.transform='scaleX({q})'}})")
        press=.86 if any(0<=t-x[0]<.12 for x in ACT) else 1
        g.evaluate(f"cur.style.display='block';cur.style.transform='translate({pos[0]}px,{pos[1]}px) scale({press})'")
      else:
        if st and not any(int(x*30)==n for x in st):continue
        g.evaluate(f"(()=>{{const i=document.images[0];i.src='ph/{n}.jpg';return i.decode()}})()")
      if st:
        if any(int(x*30)==n for x in st):g.screenshot(path=f'st_{seg}_{[int(x*30) for x in st].index(n)}.png')
      else:o.stdin.write(g.screenshot(type='jpeg',quality=92))
    if o:
      o.stdin.close()
      if o.wait()==0:os.rename(seg+'.tmp.mp4',seg+'.mp4')
    b.close()
if __name__=='__main__':run(sys.argv[1],[float(x) for x in sys.argv[2:]] or None)
