import asyncio,base64,sys,os
from playwright.async_api import async_playwright
W=int(sys.argv[1]); out=sys.argv[2]; frames=int(sys.argv[3]); fps=24; start=int(sys.argv[4]) if len(sys.argv)>4 else 0
async def main():
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':W,'height':W*9//16})
        pg.on('console',lambda m:m.type=='error' and print('console',m.text));pg.on('pageerror',lambda e:print('ERR',e))
        await pg.goto('http://localhost:8765/hall4.html?w=%d'%W)
        await pg.wait_for_function('window.ready===true',timeout=60000)
        for i in range(start,frames):
            d=await pg.evaluate('renderAt(%f)'%(i/fps))
            open(f'{out}/f{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        await b.close()
asyncio.run(main())
