"""Render the Amazon interview teaser with the complete Pandata reaction clip.

Run python scripts/amazon_story/build.py with Playwright, Chromium and ffmpeg.
The interview report and the external artwork are credited in the source folder
of the amazon-revenue-gap carousel. Only the MP4 goes on the upload queue.
"""
import asyncio
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = next(ROOT / area / 'carousels/amazon-revenue-gap/source'
              for area in ['schedule', 'history']
              if (ROOT / area / 'carousels/amazon-revenue-gap/source').is_dir())
OUT = ROOT / 'schedule/stories/interviews'
FPS = 24
LENGTH = 8
FF = ['ffmpeg', '-loglevel', 'error', '-y']


def prepare(tmp):
    for src in [SOURCE / 'amazon.png', SOURCE / 'kraft.jpg', HERE / 'story.html',
                ROOT / 'scripts/rubik.ttf']:
        shutil.copyfile(src, tmp / src.name)
    subprocess.run(FF + ['-i', ROOT / 'materials/higgsfield/videos/reaction_surprised.mp4',
                         '-frames:v', '144', '-threads', '3', tmp / 'p%04d.png'], check=True)


async def draw(tmp, check):
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),
                                           args=['--disable-gpu'])
        page = await browser.new_page(viewport={'width':1080,'height':1920}, device_scale_factor=1)
        await page.goto((tmp/'story.html').as_uri())
        await page.evaluate('async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))}')
        for frame in (35, 120):
            await page.evaluate('render', frame)
            result = await page.evaluate("""() => {
              const errors = []
              for(const n of document.querySelectorAll('header,main,figure,aside,footer,.time,.money,.totals strong,p')){
                const r=n.getBoundingClientRect()
                if(r.left<15 || r.right>1065 || r.top<230 || r.bottom>1670 || n.scrollWidth>n.clientWidth+3)
                   errors.push([n.tagName,n.className,r.left,r.top,r.bottom,r.right,n.scrollWidth,n.clientWidth])
              }
              if(!document.fonts.check('850 56px Rubik'))errors.push('missing font')
              return errors
            }""")
            print('Frame',frame,result or 'OK',flush=True)
            if check:
                await page.screenshot(path=check/f'check{frame}.jpg', type='jpeg', quality=96)
            elif result:
                raise RuntimeError(result)
        if not check:
            await page.screenshot(path=tmp/'amazon-interview.jpg', type='jpeg', quality=97)
            for frame in range(FPS*LENGTH):
                await page.evaluate('render',frame)
                await page.screenshot(path=tmp/f'frame{frame:04}.png', type='png')
        await browser.close()


def encode(tmp):
    # Original two-note chime, timed to the alarm icon. No voice or music.
    sound = ('aevalsrc=0.115*sin(2*PI*784*t)*exp(-6*t)*(1-exp(-250*t))'
             '+0.105*sin(2*PI*1046.5*(t-0.16))*exp(-5*max(t-0.16\\,0))'
             '*(1-exp(-250*max(t-0.16\\,0))):s=48000:d=1.8,adelay=5480:all=1,apad')
    subprocess.run(FF + ['-framerate',str(FPS),'-i',tmp/'frame%04d.png',
        '-f','lavfi','-i',sound,'-t',str(LENGTH),'-vf','scale=out_color_matrix=bt709,format=yuv420p',
        '-c:v','libx264','-crf','16','-threads','6','-preset','medium',
        '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
        '-c:a','aac','-b:a','128k','-movflags','+faststart',tmp/'amazon-interview.mp4'],check=True)
    OUT.mkdir(parents=True,exist_ok=True)
    for suffix in ['jpg','mp4']:
        name = 'amazon-interview.'+suffix
        shutil.copyfile(tmp/name,OUT/name)


if __name__ == '__main__':
    check = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else None
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        prepare(temp)
        if check:
            check.mkdir(exist_ok=True,parents=True)
        asyncio.run(draw(temp,check))
        if not check:
            encode(temp)
