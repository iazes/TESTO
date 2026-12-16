import re,base64
s=open('src.html').read();b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
def ic(n):
    t=re.sub(r'<!--.*?-->','',open(f'node_modules/lucide-static/icons/{n}.svg').read(),flags=re.S)
    return re.sub(r'<svg[^>]*>','<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">',t,flags=re.S).replace('\n','').strip()
s=re.sub(r'__([a-z]+(?:-[a-z]+)*)__',lambda m:ic(m[1]),s)
s=s.replace('__FONT__',b('font/package/files/bricolage-grotesque-latin-standard-normal.woff2')).replace('__PAPER__',b('paper.webp')).replace('__POSTER__',b('poster.webp')).replace('__APP__',open('app.js').read()).replace('__M__',open('m.js').read().replace('</script','<\\/script'))
open('redesign-necci-1924.html','w').write(s);print(len(s))
