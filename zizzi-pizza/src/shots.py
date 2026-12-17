from playwright.sync_api import sync_playwright
U='file:///home/claude/zizzi/redesign-zizzi-pizza.html?ora=2026-12-17T18:40'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for n,w,h in(('d',1920,1080),('l',1280,720),('m',390,844)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda x:print('ERR',x));g.goto(U)
        if n=='d':g.wait_for_timeout(900);g.screenshot(path='boc.png')
        g.wait_for_selector('#boc',state='detached');g.add_style_tag(content='html{scroll-behavior:auto!important}');g.evaluate('setT(2)');H=g.evaluate('dy.offsetHeight-pin.offsetHeight')
        for i in range(4):g.evaluate(f'scrollTo(0,{H*i/3});setT(2)');g.screenshot(path=f'{n}{i}.png')
        print(n,g.evaluate('[document.documentElement.scrollWidth,innerWidth]'))
        if n=='l':continue
        g.click('#send');print('err:',g.inner_text('#oerr'))
        g.click('[data-add="zuccosa|24"]') if 0 else None
        g.click('#ml [data-add="margherita|24"]');g.click('#ml [data-add="bufala|33"]');g.click('[data-c="4"]');g.click('[data-add="alicip|0"]')
        for i,s in enumerate(('menu','impasti','fratelli','ordina','dove')):g.evaluate(f"document.getElementById('{s}').scrollIntoView()");g.wait_for_timeout(100);g.screenshot(path=f'{n}s{i}.png')
        g.click('[data-m=c]');g.click('#ot button >> nth=2');g.fill('[name=nome]','Prova Test');g.fill('[name=tel]','333 000 9999');g.click('#send');print('zona:',g.evaluate("zone.parentNode.querySelector('.err').textContent"));g.select_option('#zone','Celio');g.fill('[name=via]','Via Prova 3');g.wait_for_timeout(50);g.screenshot(path=f'{n}s5.png');g.click('#send');print(g.inner_text('#ok')[:170].replace('\n',' '));g.click('#ok a');g.wait_for_timeout(400);g.screenshot(path=f'{n}b0.png')
        for _ in range(3):g.click('#side [data-nx]')
        print('stato:',g.inner_text('#side .tag'));g.click('[data-close]')
        for i,v in enumerate(('ordini','tavoli','vendite','menu','clienti')):g.click(f'[data-v={v}]');g.wait_for_timeout(150);g.screenshot(path=f'{n}b{i+1}.png');print(v,g.evaluate('document.documentElement.scrollWidth'))
        g.click('[data-v=menu]');g.evaluate("document.querySelector('[data-it=margherita]').click()");g.fill('[data-pr=bufala33]','12');g.press('[data-pr=bufala33]','Tab');g.evaluate("location.hash='#menu'");g.wait_for_timeout(200);g.click('[data-c="0"]');print(g.inner_text('#ml li:nth-child(4) .pr'),'|',g.inner_text('#ml li:nth-child(7) .pr').replace('\n',' '))
