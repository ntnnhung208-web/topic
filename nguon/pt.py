import asyncio,http.server,threading,functools
from playwright.async_api import async_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site');H.func.log_message=lambda *a:0
s=http.server.ThreadingHTTPServer(('127.0.0.1',8143),H);threading.Thread(target=s.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/google/chrome/chrome',args=['--autoplay-policy=no-user-gesture-required'])
        for nm,w,h in [('D',1440,810),('M',390,800)]:
            g=await b.new_page(viewport=dict(width=w,height=h));er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]))
            await g.goto('http://127.0.0.1:8143/index.html');await g.wait_for_timeout(1200)
            if nm=='D':print(await g.evaluate('''async()=>{let j={};try{j=await(await fetch('audio1.json')).json()}catch(e){}const ms=new Set();let n=0;for(let k=0;k<__n;k++){__go(k);document.querySelectorAll('#mn [data-a]').forEach(e=>{n++;if(!j[e.dataset.a])ms.add(e.dataset.a)})}return [n,ms.size,[...ms].slice(0,10),__U.map(u=>[u.n,u.db.w.length,u.db.g.length,u.db.s.length].join('/')).join(' ')]}'''))
            for u in ([3,14] if nm=='D' else [9]):
                await g.evaluate(f"__go(__S.findIndex(s=>s.u=={u}&&s.pr))");await g.wait_for_timeout(300);await g.screenshot(path=f'pr{nm}{u}_h.png')
                for m in (0,1,2):
                    await g.click(f'[data-md="{m}"]')
                    for q in range(await g.evaluate('__q().a.length')):
                        x=await g.evaluate('__q().a[__q().n]')
                        if q==1:await g.click('[data-hint]')
                        if m<2:await g.fill('#pi','zzz' if q==2 else (x['a'] if m else x['w']).upper())
                        else:
                            for t in x['s'].rstrip('.?!').split(' '):
                                await g.locator('.tl button:not([disabled])').filter(has_text=__import__('re').compile('^'+__import__('re').escape(t)+'$')).first.click()
                        if q==2:await g.screenshot(path=f'pr{nm}{u}_{m}a.png')
                        await g.click('[data-ck]');await g.wait_for_timeout(60)
                        if q==2:await g.screenshot(path=f'pr{nm}{u}_{m}b.png')
                        await g.click('[data-ck]')
                    print(nm,u,m,await g.inner_text('.ask'),await g.evaluate("(()=>{const s=document.querySelector('.s');return [s.scrollHeight-s.clientHeight,s.scrollWidth-s.clientWidth]})()"));await g.screenshot(path=f'pr{nm}{u}_{m}e.png');await g.click('.pe [data-ph]')
            print(er)
asyncio.run(main())
