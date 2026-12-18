import asyncio,http.server,threading,functools,sys
from playwright.async_api import async_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site');H.func.log_message=lambda *a:0
s=http.server.ThreadingHTTPServer(('127.0.0.1',8141),H);threading.Thread(target=s.serve_forever,daemon=True).start()
J='''()=>{const o=[];for(let k=0;k<__n;k++){__go(k);const s=document.querySelector('.s');const a=s.scrollHeight-s.clientHeight,b=s.scrollWidth-s.clientWidth;let x=0;s.querySelectorAll('button,.tx,.c>span,.l>span,.r>span,.w,.og,.wd,.ex span,.fm,.qa').forEach(e=>{const B=e.getBoundingClientRect(),P=(e.closest('.w,.og,.c,.l,.r,.s')||e).getBoundingClientRect();if(B.width&&(B.right>P.right+1||B.left<P.left-9||e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).display!='inline'))x++});if((innerWidth>760&&a>2)||b>1||x)o.push([k,__S[k].u,__S[k].t,a,b,x])}return o}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/google/chrome/chrome')
        for nm,w,h in [('d',1440,810),('p',1150,1030),('t',1024,768),('l',1280,640),('x',1920,1000),('m',390,800),('s',360,700)]:
            g=await b.new_page(viewport=dict(width=w,height=h));er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
            await g.goto('http://127.0.0.1:8141/index.html');await g.wait_for_timeout(700);await g.evaluate('document.fonts.ready')
            if len(sys.argv)>1 and nm in sys.argv[2]:
                for k in sys.argv[1].split(','):
                    await g.evaluate('__home()' if k=='h' else f'__go({k})');await g.wait_for_timeout(600);await g.screenshot(path=f'sh_{nm}{k}.png')
            else:
                r=await g.evaluate(J);print(nm,await g.evaluate('__n'),er,len(r),r[:12])
asyncio.run(main())
