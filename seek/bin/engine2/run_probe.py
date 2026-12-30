import asyncio, json, sys
from playwright.async_api import async_playwright
async def main(page_path, expr):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width':1080,'height':1920})
        pg.on('console', lambda m: print('CONSOLE', m.text) if m.type in ('error','warning') else None)
        pg.on('pageerror', lambda e: print('PAGEERR', e))
        await pg.goto('file://' + page_path); await pg.evaluate('window.ready')
        print(json.dumps(await pg.evaluate(expr), indent=0))
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2]))
