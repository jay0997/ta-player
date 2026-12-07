import sys, os, asyncio, base64
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
async def main():
    page_name=sys.argv[1]; ts=[float(x) for x in sys.argv[3:]] if sys.argv[2]=='list' else None
    if sys.argv[2]=='range': a,b,fps=float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); n=int(round((b-a)*fps)); ts=[a+i/fps for i in range(n)]
    out=sys.argv[-1] if sys.argv[2]=='range' else 'pv'
    os.makedirs(HERE+'/'+out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('file://'+HERE+'/'+page_name); await pg.evaluate('window.ready')
        # render sequentially from 0 so stateful sparks evolve; step at 30fps internally
        step=1/30; t=0.0; k=0
        for target in ts:
            while t < target - 1e-6:
                await pg.evaluate(f"draw('seq2',{t})"); t+=step
            url=await pg.evaluate(f"(draw('seq2',{target}), document.querySelector('canvas').toDataURL('image/png'))")
            open(f'{HERE}/{out}/f_{k:04d}.png','wb').write(base64.b64decode(url.split(',')[1])); k+=1; t=target+step
        await b.close()
asyncio.run(main())
