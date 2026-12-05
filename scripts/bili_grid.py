#!/usr/bin/env python3
"""B 站候选帧校验网格：按精确时间抽帧 + 烧时间标签 + 拼网格。

用法： python3 scripts/bili_grid.py 71,75,81 /tmp/out.jpg [--video /tmp/bili_full.mp4] [--crop 1280:480:0:60]
为什么：联络表靠行列推算时间会串行（12-04 因此返工两次），把时间烧进画面最省事。
"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
times = [int(x) for x in sys.argv[1].split(',')]
out = sys.argv[2]
VIDEO = '/tmp/bili_full.mp4'
CROP = '1280:480:0:60'
for i,a in enumerate(sys.argv):
    if a == '--video': VIDEO = sys.argv[i+1]
    if a == '--crop': CROP = sys.argv[i+1]
COLS = 3
W = 640
font = ImageFont.load_default(size=34)
cells = []
for t in times:
    p = f'/tmp/_c_{t}.jpg'
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',VIDEO,
        '-frames:v','1','-vf',f'crop={CROP},scale={W}:-2:flags=lanczos','-q:v','2',p], check=True)
    im = Image.open(p).convert('RGB')
    bar = Image.new('RGB',(im.width, 44),(0,0,0))
    d = ImageDraw.Draw(bar)
    d.text((8,4), f'{t}s', font=font, fill=(255,220,60))
    cell = Image.new('RGB',(im.width, im.height+44),(0,0,0))
    cell.paste(bar,(0,0)); cell.paste(im,(0,44))
    cells.append(cell)
w,h = cells[0].size
rows = (len(cells)+COLS-1)//COLS
sheet = Image.new('RGB',(COLS*w, rows*h),(30,30,30))
for i,c in enumerate(cells):
    sheet.paste(c, ((i%COLS)*w,(i//COLS)*h))
sheet.save(out, quality=92)
print(out, sheet.size, times)
