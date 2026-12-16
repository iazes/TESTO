import re,base64
s=open('src.html').read()
ic=lambda n:re.sub(r'<svg[^>]*>','<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">',re.sub(r'<!--.*?-->','',open(f'node_modules/lucide-static/icons/{n}.svg').read(),flags=re.S)).replace('\n','').strip()
css='''
:root{--out:cubic-bezier(.23,1,.32,1)}::selection{background:var(--v);color:#fff}p,small,li span{text-wrap:pretty}
.ic{width:22px;height:22px;flex:none}.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;transition:transform .16s var(--out),background-color .16s ease}.btn:active,.tabs button:active{transform:scale(.97)}.tabs button{min-height:48px;transition:transform .16s var(--out),background-color .16s ease,color .16s ease}
h1{font-size:clamp(46px,6.2vw,96px);color:#fff}nav a{padding:12px 0}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;padding:12px;z-index:9}
.show{height:340vh;background:var(--v);color:#fff}.pin{position:sticky;top:84px;height:calc(100vh - 84px);min-height:560px;overflow:hidden}
.pin canvas,.pin .poster{position:absolute;inset:0;width:100%;height:100%;touch-action:pan-y;cursor:grab}.pin canvas:active{cursor:grabbing}.pin .poster{object-fit:contain;object-position:88% 50%;display:none}.nogl canvas{display:none}.nogl .poster{display:block}
.ch{position:absolute;inset:0;display:flex;align-items:center;pointer-events:none}.ch .w{width:100%}.ch .w>div{max-width:min(46vw,680px)}.ch p{font-size:22px;margin:26px 0 30px;max-width:27em;color:#f3ebf9}.ch h2{font-size:clamp(38px,4.8vw,78px)}.ch a{pointer-events:auto}
.btn.inv{background:#fff;color:var(--vd)}.btn.inv:hover{background:var(--cool)}
.pause{position:absolute;right:28px;bottom:24px;width:48px;height:48px;border-radius:50%;border:2px solid #fff;background:transparent;color:#fff;display:grid;place-items:center;cursor:pointer}.pause:hover{background:var(--vd)}
.menu{display:none}.sec li{display:grid;grid-template-columns:260px 1fr;gap:24px;padding:24px 0}.bar{transition:none}.m{animation:in .32s var(--out) both}@keyframes in{from{opacity:0;transform:translateY(6px)}}
.con .tel{display:flex;align-items:center;gap:14px;font-variant-numeric:tabular-nums}.con .tel .ic{width:32px;height:32px}.err{color:#a3124f;font-weight:600;font-size:16px;margin-top:6px;display:block}.err:empty{display:none}input:focus,textarea:focus{border-color:var(--v)}input,textarea{caret-color:var(--v)}#msg{font-weight:600}#msg:empty{display:none}
@media(max-width:900px){h1{font-size:44px}.menu{display:block}.menu summary{list-style:none;width:48px;height:48px;display:grid;place-items:center;cursor:pointer}.menu summary::-webkit-details-marker{display:none}.menu div{position:absolute;left:0;right:0;top:68px;background:#fff;border-bottom:1px solid var(--line);padding:8px 22px 18px;display:grid}.menu div a{padding:14px 0;font-size:20px;font-weight:600;text-decoration:none}header .btn{display:none}.pin{top:68px;height:calc(100svh - 68px)}.ch{align-items:flex-start;padding-top:28px}.ch .w{margin:0 auto}html{scroll-padding-top:68px}.ch .w>div{max-width:none}.ch p{font-size:18px;margin:14px 0 18px}.ch h2{font-size:38px}.tabs{width:100%;gap:6px}.tabs button{flex:1;padding:12px 4px;font-size:16px}.sec li{grid-template-columns:1fr;gap:4px}.pause{right:18px;bottom:18px}}
@media(prefers-reduced-motion:reduce){.m{animation:none}.btn,.tabs button{transition:none}}
'''
s=s.replace('</style>',css+'</style>')
hero=f'''<a class="skip" href="#productos">Ir al contenido</a><main id="top"><div class="show" id="show"><div class="pin" id="pin"><canvas id="cv" role="img" aria-label="Modelo 3D conceptual de una ComColor FT5430 imprimiendo. Se puede girar arrastrando."></canvas><img class="poster" alt="ComColor FT5430, modelo 3D conceptual" src="data:image/webp;base64,__POSTER__">
<div class="ch"><div class="w"><div><h1>Imprimir a color, en frío.</h1><p>La ComColor FT5430 imprime 140 páginas por minuto sin tóner ni calor.</p><a class="btn inv" href="#productos">Comparar equipos {ic('arrow-right')}</a></div></div></div>
<div class="ch"><div class="w"><div><h2>Una sola pasada</h2><p>El papel avanza plano bajo cuatro cabezales fijos. La tinta se seca sola, así que no hay horno que calentar.</p></div></div></div>
<div class="ch"><div class="w"><div><h2>2.000 hojas listas</h2><p>Dos bandejas internas de 500 hojas y una externa de 1.000. Con el alimentador opcional FG20 llega a 4.000.</p><a class="btn inv" href="#contacto">Pedir una demo {ic('arrow-right')}</a></div></div></div>
<button class="pause" id="pause" aria-label="Pausar animación">{ic('pause')}</button></div></div>'''
a=s.index('<main id="top">');b=s.index('<section class="prod"');s=s[:a]+hero+s[b:]
s=re.sub(r'<li><a href="#contacto">(.*?)</a></li>',r'<li>\1</li>',s)
links='<a href="#productos">Productos</a><a href="#tecnologia">Tecnología</a><a href="#sectores">Sectores</a><a href="#contacto">Contacto</a>'
s=s.replace('<a href="#contacto">Soporte</a></nav>','<a href="#contacto">Contacto</a></nav>').replace('Pedir una demo</a></div></header>',f'Pedir una demo</a><details class="menu" id="menu"><summary aria-label="Menú">{ic("menu")}</summary><div>{links}</div></details></div></header>')
s=s.replace('<a class="tel" href="tel:+34934793750">',f'<a class="tel" href="tel:+34934793750">{ic("phone")}')
f=s.index('<form');e=s.index('</form>')
s=s[:f]+f'''<form id="f" novalidate><label>Empresa o centro<input name="o" required autocomplete="organization"><span class="err"></span></label><label>E-mail<input name="e" type="email" required autocomplete="email"><span class="err"></span></label><label>¿Qué necesitas imprimir?<textarea name="q" rows="3"></textarea></label><button class="btn">Enviar consulta {ic('arrow-right')}</button><p id="msg" role="status"></p>'''+s[e:]
c=s.index("const cv=document.getElementById('cv')");d=s.index('</script>',c)
js='''
const $=i=>document.getElementById(i),cv=$('cv'),sh=$('show'),chs=[...document.querySelectorAll('.ch')],red=matchMedia('(prefers-reduced-motion:reduce)').matches;let S,T0=0,last=0,on=!red,drag=0,vel=0,px=null;
try{S=Machine.mount(cv)}catch(e){$('pin').classList.add('nogl')}
const prog=()=>Math.max(0,Math.min(2,2*scrollY/(sh.offsetHeight-$('pin').offsetHeight)));
// each chapter holds for a while, then the machine moves to the next pose
const hold=p=>{const a=Math.min(1,Math.floor(p)),f=p-a;return a+Math.max(0,Math.min(1,(f-.2)/.6))};
function frame(t){const p=hold(prog());chs.forEach((c,i)=>{const o=Math.max(0,1-Math.abs(p-i)*2.6);c.style.opacity=o;c.style.visibility=o?'visible':'hidden';c.style.transform=`translateY(${(i-p)*46}px)`});S&&S.render(t,p,drag)}
window.setT=t=>{window.F=1;frame(t)};
(function r(n){if(window.F)return;const d=Math.min(.05,(n-last)/1000);last=n;if(on)T0+=d;if(px===null){drag+=vel;vel*=.93;if(Math.abs(vel)<.0005)drag*=.985}if(scrollY<sh.offsetHeight)frame(red?2:T0);requestAnimationFrame(r)})(0);
cv.onpointerdown=e=>{px=e.clientX;cv.setPointerCapture(e.pointerId)};cv.onpointermove=e=>{if(px===null)return;vel=-(e.clientX-px)*.006;drag+=vel;px=e.clientX};cv.onpointerup=cv.onpointercancel=()=>px=null;
const I={p:'__PAUSE__',y:'__PLAY__'};function pb(){$('pause').innerHTML=on?I.p:I.y;$('pause').setAttribute('aria-label',on?'Pausar animación':'Reanudar animación')}$('pause').onclick=()=>{on=!on;pb()};pb();
document.querySelectorAll('#menu a').forEach(a=>a.onclick=()=>$('menu').open=false);
$('f').onsubmit=e=>{e.preventDefault();let ok=1;for(const i of e.target.querySelectorAll('[required]')){const b=!i.checkValidity();i.setAttribute('aria-invalid',b);i.nextElementSibling.textContent=b?(i.name=='e'?'Escribe un e-mail como nombre@empresa.es.':'Escribe el nombre de tu empresa o centro.'):'';if(b&&ok){i.focus();ok=0}}$('msg').textContent=ok?'Formulario de muestra: no se ha enviado nada. Llama al 934 793 750.':''};
'''.replace('__PAUSE__',ic('pause')).replace('__PLAY__',ic('play'))
s=s[:c]+js+s[d:]
s=s.replace('<script>\nconst D=','<script>__M__</script>\n<script>\nconst D=')
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
s=s.replace('__FONT__',b64('font/package/files/archivo-latin-standard-normal.woff2')).replace('__POSTER__',b64('poster.webp')).replace('__M__',open('m.js').read().replace('</script','<\\/script'))
open('rediseno-riso-iberica.html','w').write(s);print(len(s))
