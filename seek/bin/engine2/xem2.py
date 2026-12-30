# python3 -I xem2.py page.html outdir t1,t2,...  -> ảnh từng khung + luoi.jpg
import asyncio, sys, os
from playwright.async_api import async_playwright
from PIL import Image
async def main(page, outd, ts):
    os.makedirs(outd, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.on('pageerror', lambda e: print('PAGEERR', e)); pg.on('console', lambda m: print('CONSOLE', m.text) if m.type == 'error' else None)
        await pg.goto('file://' + os.path.abspath(page)); await pg.evaluate('window.ready')
        fs = []
        for t in ts:
            await pg.evaluate(f'window.seek({t})'); f = f'{outd}/f_{t:06.2f}.png'; await pg.screenshot(path=f); fs.append(f)
        await b.close()
    ims = [Image.open(f).resize((270, 480)) for f in fs]; n = len(ims); cols = min(6, n); rows = (n + cols - 1) // cols
    g = Image.new('RGB', (270 * cols, 480 * rows)); [g.paste(im, ((i % cols) * 270, (i // cols) * 480)) for i, im in enumerate(ims)]; g.save(f'{outd}/luoi.jpg', quality=85)
asyncio.run(main(sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')]))
