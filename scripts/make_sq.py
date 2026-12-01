#!/usr/bin/env python3
"""给指定图片生成正方形裁图 <name>-sq.jpg，供横滑图集使用。

用法：
    python3 scripts/make_sq.py data/yt-digest/<slug> img/a.jpg img/b.jpg ...

原图多为 1100x450 的电影宽幅，两列并排或横滑时不成比例；这里按中心裁成
正方形，边长取短边（不足 480 时按短边原尺寸，避免插值放大糊掉）。
"""
import sys
from pathlib import Path

from PIL import Image

SIDE = 480


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    base = Path(sys.argv[1])
    for rel in sys.argv[2:]:
        src = base / rel
        if not src.exists():
            print(f"[skip] 缺图 {src}")
            continue
        im = Image.open(src).convert("RGB")
        side = min(min(im.size), SIDE)
        left = (im.width - side) // 2
        top = int((im.height - side) * 0.42)  # 略偏上，避开底部杂物
        out = src.with_name(src.stem + "-sq.jpg")
        im.crop((left, top, left + side, top + side)).save(
            out, quality=78, optimize=True)
        print(f"{out.name:28} {side}x{side}  {out.stat().st_size // 1024}KB")


if __name__ == "__main__":
    main()
