import re,base64
s=open('src.html').read();b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
def ic(n):
    t=re.sub(r'<!--.*?-->','',open(f'node_modules/lucide-static/icons/{n}.svg').read(),flags=re.S)
    return re.sub(r'<svg[^>]*>','<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">',t,flags=re.S).replace('\n','').strip()
s=re.sub(r'__([a-z]+(?:-[a-z]+)*)__',lambda m:ic(m[1]),s)
F='f_fontsource-variable-%s-5.3.1.tgz/package/files/%s-latin-wght-normal.woff2'
for k,v in (('FA',b(F%(('darker-grotesque',)*2))),('FB',b(F%(('instrument-sans',)*2))),('PAPER',b('paper.webp')),('POSTER',b('poster.webp')),('MENU',open('menu.js').read()),('APP',open('app.js').read()),('M',open('m.js').read().replace('</script','<\\/script'))):s=s.replace(f'__{k}__',v)
open('redesign-zizzi-pizza.html','w').write(s);print(len(s))
