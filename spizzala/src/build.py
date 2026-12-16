import re,base64
s=open('src.html').read();b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
def ic(n):
    t=re.sub(r'<!--.*?-->','',open(f'node_modules/lucide-static/icons/{n}.svg').read(),flags=re.S)
    return re.sub(r'<svg[^>]*>','<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">',t,flags=re.S).replace('\n','').strip()
s=re.sub(r'__([a-z]+(?:-[a-z]+)*)__',lambda m:ic(m[1]),s)
for k,v in (('BO',open('bo.css').read()),('BOM',open('bo-m.css').read()),('FA',b('f_fontsource-variable-big-shoulders-5.3.1/package/files/big-shoulders-latin-wght-normal.woff2')),('FB',b('f_fontsource-barlow-5.3.1/package/files/barlow-latin-500-normal.woff2')),('FC',b('f_fontsource-barlow-5.3.1/package/files/barlow-latin-700-normal.woff2')),('PAPER',b('paper.webp')),('POSTER',b('poster.webp')),('APP',open('app.js').read()),('M',open('m.js').read().replace('</script','<\\/script'))):s=s.replace(f'__{k}__',v)
open('redesign-spizzala.html','w').write(s);print(len(s))
