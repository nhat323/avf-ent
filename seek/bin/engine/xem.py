# Soát khung: python3 -I xem.py <trang.html> <thư mục ảnh> t1,t2,...  -> ảnh từng khung + luoi.jpg
import sys, asyncio, glob, os
from playwright.async_api import async_playwright
page, outd, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')]
async def main():
    os.makedirs(outd, exist_ok=True)
    for f in glob.glob(os.path.join(outd, 'f_*.jpg')): os.remove(f)
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--allow-file-access-from-files','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width':1080,'height':1920}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file://' + os.path.abspath(page)); await pg.evaluate('window.ready')
        for t in ts:
            await pg.evaluate(f'window.seek({t})'); await pg.screenshot(path=os.path.join(outd, f'f_{t:06.2f}.jpg'), type='jpeg', quality=75)
        print('\n'.join(errs)); await b.close()
    import cv2, numpy as np
    ims = [cv2.resize(cv2.imread(f), (270, 480)) for f in sorted(glob.glob(os.path.join(outd, 'f_*.jpg')))]
    rows = [np.hstack(ims[i:i+4] + [np.zeros_like(ims[0])]*(4-len(ims[i:i+4]))) for i in range(0, len(ims), 4)]
    cv2.imwrite(os.path.join(outd, 'luoi.jpg'), np.vstack(rows))
asyncio.run(main())
