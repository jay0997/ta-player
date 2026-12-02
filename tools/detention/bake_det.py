import asyncio, os, sys, json, base64
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1920,'height':1080})
        await pg.goto('file://'+HERE+'/bake_det.html'); await pg.evaluate('window.ready')
        out=await pg.evaluate('bake()')
        os.makedirs(HERE+'/bake',exist_ok=True)
        open(HERE+'/bake/off.png','wb').write(base64.b64decode(out.pop('off').split(',')[1]))
        for i,t in enumerate(out['tiles']):
            open(HERE+f'/bake/tile_{i}.png','wb').write(base64.b64decode(t.pop('png').split(',')[1])); t['file']=f'tile_{i}.png'
        json.dump(out,open(HERE+'/bake/meta.json','w'),indent=1)
        await b.close()
asyncio.run(main())
