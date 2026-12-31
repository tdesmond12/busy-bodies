# Renders promo scenes. Usage: render.py frames "s:t,s:t,..."  |  render.py video [scene ...]
import asyncio, subprocess, sys, os
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.abspath(__file__)); FPS = 30

async def page_for(b, s):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto(f'file://{ROOT}/promo.html?s={s}')
    await pg.wait_for_timeout(400)
    await pg.evaluate('document.fonts.ready')
    return pg

async def main():
    mode = sys.argv[1]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        if mode == 'frames':
            for spec in sys.argv[2].split(','):
                s, t = spec.split(':'); pg = await page_for(b, s)
                await pg.evaluate(f'seek({t})'); await pg.wait_for_timeout(50)
                await pg.screenshot(path=f'{ROOT}/f_{s}_{t}.jpg', type='jpeg', quality=90); await pg.close()
        else:
            scenes = sys.argv[2:] or [str(i) for i in range(1, 10)]
            for s in scenes:
                pg = await page_for(b, s); dur = await pg.evaluate('DUR'); n = round(dur * FPS)
                tmp, out = f'{ROOT}/scene{s}.tmp.mp4', f'{ROOT}/scene{s}.mp4'
                ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                       '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
                for f in range(n):
                    await pg.evaluate(f'seek({f / FPS})')
                    ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
                ff.stdin.close(); ff.wait()
                if ff.returncode == 0: os.replace(tmp, out); print('scene', s, n, 'frames')
                await pg.close()
        await b.close()
asyncio.run(main())
