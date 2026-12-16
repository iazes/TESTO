from playwright.sync_api import sync_playwright
U='file:///home/claude/spizzala/redesign-spizzala.html?ora=2026-12-17T17:10'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for n,w,h in(('d',1920,1080),('l',1280,720),('m',390,844)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda x:print('ERR',x));g.goto(U);g.wait_for_selector('#boc',state='detached');g.add_style_tag(content='html{scroll-behavior:auto!important}');g.evaluate('setT(2)');H=g.evaluate('dy.offsetHeight-pin.offsetHeight')
        for i in range(4):g.evaluate(f'scrollTo(0,{H*i/3});setT(2)');g.screenshot(path=f'{n}{i}.png')
        print(n,g.evaluate('[document.documentElement.scrollWidth,innerWidth]'))
        if n=='l':continue
        for i,s in enumerate(('giornata','pizza','aperispizzala','servizi','prenota','dove')):g.evaluate(f"document.getElementById('{s}').scrollIntoView()");g.wait_for_timeout(100);g.screenshot(path=f'{n}s{i}.png')
        g.click('#gu button >> nth=4');g.click('#pzadd');print(g.input_value('[name=note]'));g.click('#bsend');print('err:',g.inner_text('#berr'))
        g.click('#bdays button >> nth=3');print('domenica:',g.inner_text('#bslots button >> nth=0'));g.click('#bslots button >> nth=1');g.fill('[name=nome]','Prova Test');g.fill('[name=tel]','333 000 9999');g.click('#bsend');print(g.inner_text('#bdone')[:100]);g.click('#bdone a');g.wait_for_timeout(500);g.screenshot(path=f'{n}b0.png')
        g.click('[data-q$="|ok"] >> nth=0');print(g.inner_text('.acts')[:40])
        if w<900:g.click('[data-close]')
        g.click('[data-go="0"]');g.wait_for_timeout(100);g.screenshot(path=f'{n}b5.png')
        for i,v in enumerate(('sala','vendite','clienti','disp')):g.click(f'[data-v={v}]');g.wait_for_timeout(150);g.screenshot(path=f'{n}b{i+1}.png');print(v,g.evaluate('document.documentElement.scrollWidth'))
