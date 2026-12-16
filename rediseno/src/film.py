import sys,subprocess,base64,os
from playwright.sync_api import sync_playwright
A=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'];R='file:///home/claude/redesign/'
def E(k):k=max(0,min(1,k));return 4*k**3 if k<.5 else 1-(-2*k+2)**3/2
font=base64.b64encode(open('font/package/files/archivo-latin-standard-normal.woff2','rb').read()).decode()
CSS=f"<style>@font-face{{font-family:A;src:url(data:font/woff2;base64,{font});font-weight:100 900;font-stretch:62% 125%}}*{{margin:0;box-sizing:border-box}}body{{width:1920px;height:1080px;overflow:hidden;font-family:A;background:#703e9b;color:#fff;position:relative}}h1{{font-weight:800;font-stretch:116%;font-size:120px;line-height:1;letter-spacing:-.025em}}p{{font-size:34px;line-height:1.45;margin-top:34px;color:#f3ebf9}}.c{{position:absolute;left:150px;top:50%;transform:translateY(-50%);width:1300px}}i{{position:absolute;bottom:0;height:26px}}</style>"
bars=''.join(f'<i style="left:{n*480}px;width:480px;background:{c}"></i>' for n,c in enumerate(['#211a29','#00a0dc','#e2127f','#ffd800']))
CARD={'a':('Propuesta de rediseño para risoiberica.es','Concepto de trabajo, no publicado.'),'f':('Siguiente paso: revisarlo juntos','Contenidos, catálogo, versión en portugués y calendario.')}
def enc(out):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',out],stdin=subprocess.PIPE)
CUR="""(()=>{const c=document.createElement('div');c.id='cur';c.innerHTML='<svg width="38" height="38" viewBox="0 0 24 24"><path d="M4 2l6 18 3-7 7-3z" fill="#211a29" stroke="#fff" stroke-width="1.6"/></svg>';c.style.cssText='position:fixed;left:0;top:0;z-index:99;display:none';document.body.append(c);const s=document.createElement('style');s.textContent='.m{animation:none!important}*{transition:none!important}.pause{visibility:hidden}';document.head.append(s)})()"""
def run(seg,stills=None):
  with sync_playwright() as p:
    b=p.chromium.launch(args=A);dur={'a':2.6,'b':8,'c':8.4,'d':16.5,'e':6,'f':3.4}[seg];N=round(dur*30)
    if seg=='e':
      g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5);g.goto(R+'rediseno-riso-iberica.html');g.evaluate(CUR);g.evaluate('setT(0)')
      os.makedirs('ph',exist_ok=True);H=g.evaluate("document.getElementById('show').offsetHeight-document.getElementById('pin').offsetHeight")
      for n in (range(N) if not stills else [int(x*30) for x in stills]):
        t=n/30;q=E((t-1.2)/1.3)+E((t-3.7)/1.3);g.evaluate(f'scrollTo(0,{H*q/2});setT({t+20})');g.screenshot(path=f'ph/{n}.jpg',type='jpeg',quality=90)
      g.evaluate("document.querySelector('header').style.position='static';document.getElementById('show').style.display='none';scrollTo(0,0)");g.screenshot(path='ph/long.jpg',type='jpeg',quality=90,full_page=True);L=g.evaluate('document.documentElement.scrollHeight');g.close()
    g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e))
    if seg in 'af':g.set_content(CSS+bars+f'<div class="c"><h1>{CARD[seg][0]}</h1><p>{CARD[seg][1]}</p></div>')
    elif seg=='e':
      open('phones.html','w').write('<meta charset=utf-8>'+CSS+"<style>.p{position:absolute;top:70px;width:434px;height:940px;border-radius:52px;background:#17101e;padding:14px}.p div{width:406px;height:912px;border-radius:38px;overflow:hidden;background:#703e9b}.p img{width:406px;display:block}</style><div class=c style='width:560px'><h1 style='font-size:84px'>Pensado también para el móvil</h1></div>"+''.join(f'<div class=p style="left:{x}px"><div><img src="{s}"></div></div>' for x,s in((850,''),(1340,'ph/long.jpg'))));g.goto(R+'phones.html')
    else:
      g.goto(R+'rediseno-riso-iberica.html');g.evaluate(CUR);g.evaluate('setT(0)');m=g.evaluate("({h:document.getElementById('show').offsetHeight-document.getElementById('pin').offsetHeight,p:productos.offsetTop-84,t:tecnologia.offsetTop-84-100,s:sectores.offsetTop-84,c:contacto.offsetTop-84,tabs:[...tabs.children].map(b=>{const r=b.getBoundingClientRect();return[r.x+r.width/2,r.y+scrollY+r.height/2]})})")
    g.wait_for_timeout(300);o=None if stills else enc(f'{seg}.tmp.mp4');tab=0
    for j,n in enumerate(range(N) if not stills else [int(x*30) for x in stills]):
      t=n/30;fade=1
      if seg in 'af':
        k=1-(1-min(1,t/.7))**4;g.evaluate(f"document.querySelector('.c').style.opacity={k};document.querySelectorAll('i').forEach((b,i)=>b.style.width=480*Math.max(0,Math.min(1,({t}-.1-i*.16)/.3))+'px')")
      elif seg=='b':g.evaluate(f"scrollTo(0,{m['h']*E((t-3.6)/2.4)/2});setT({t})")
      elif seg=='c':
        y=m['h']*(.5+E((t-1.4)/2.4)/2);y+=(m['p']-m['h'])*E((t-7)/1.4);g.evaluate(f'scrollTo(0,{y});setT({t+8})')
      elif seg=='d':
        y=m['p']+(m['t']-m['p'])*E((t-6)/1.3)+(m['s']-m['t'])*E((t-9.8)/1.3)+(m['c']-m['s'])*E((t-12.9)/1.3);w=0 if t<1.6 else 1 if t<3.8 else 2
        if w!=tab:g.evaluate(f'tabs.children[{w}].click()');tab=w
        since=t-[-9,1.6,3.8][w];k=1-(1-min(1,since/.45))**4;a,c,d=m['tabs'];u=E((t-.5)/.9);v=E((t-2.8)/.8);cx=1250+(c[0]-1250)*u+(d[0]-c[0])*v;cy=900+(c[1]-m['p']-900)*u
        g.evaluate(f"scrollTo(0,{y});document.querySelectorAll('.bar').forEach(b=>{{b.style.transform='scaleX({k})'}});cur.style.display={t}<5.9?'block':'none';cur.style.transform='translate({cx}px,{cy}px)'")
      else:
        z=406/390;g.evaluate(f"Promise.all([...document.images].map((im,i)=>{{if(i==0)im.src='ph/{n}.jpg';else im.style.transform='translateY(-{max(0,(L*z-912))*(E((t-.6)/4.6))*.62}px)';return im.decode().catch(()=>0)}}))")
      if stills:g.screenshot(path=f'st_{seg}{j}.png')
      else:o.stdin.write(g.screenshot(type='jpeg',quality=92))
    if o:
      o.stdin.close()
      if o.wait()==0:os.rename(f'{seg}.tmp.mp4',f'{seg}.mp4')
    b.close()
if __name__=='__main__':run(sys.argv[1],[float(x) for x in sys.argv[2:]] or None)
