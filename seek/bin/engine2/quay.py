# Quay trang thành mp4 tại chỗ: python3 -I quay.py page.html out.mp4 dur fps [audio]
import asyncio, sys, os, subprocess
from playwright.async_api import async_playwright
async def main(page, out, dur, fps, audio):
    n = int(round(dur * fps))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-'] + (['-i', audio] if audio else []) +
        ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p'] + (['-c:a', 'aac', '-b:a', '160k', '-shortest'] if audio else []) + [out], stdin=subprocess.PIPE)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920}); pg.on('pageerror', lambda e: print('PAGEERR', e))
        await pg.goto('file://' + os.path.abspath(page)); await pg.evaluate('window.ready')
        for i in range(n):
            await pg.evaluate(f'window.seek({i / fps})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            if i % 60 == 0: print(i, '/', n, flush=True)
        await b.close()
    ff.stdin.close(); ff.wait()
asyncio.run(main(sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), sys.argv[5] if len(sys.argv) > 5 else None))
