#!/usr/bin/env python3
"""生成海报版首屏的四宫格方图。

原稿图片都是 1100x450 的电影宽幅，直接放进两列会变成很窄的条子。
这里把指定四张图中心裁成正方形，输出 img/wall-1..4.jpg。

用法：
    python3 scripts/make_wall.py <文章目录> img/01.jpg img/05.jpg img/06.jpg img/04.jpg
    python3 scripts/make_wall.py <文章目录>            # 不给图就按文件名顺序取前四张
"""
import subprocess
import sys
from pathlib import Path

SIZE = 720          # 输出边长，672px 宽的两列在 2x 屏上够用


def square(src: Path, dst: Path) -> None:
    tmp = dst.with_suffix(".tmp.jpg")
    tmp.write_bytes(src.read_bytes())
    subprocess.run(["sips", "-c", "450", "450", str(tmp)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["sips", "-Z", str(SIZE), "-s", "formatOptions", "62",
                    str(tmp), "--out", str(dst)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp.unlink(missing_ok=True)


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    art = Path(sys.argv[1]).resolve()
    imgdir = art / "img"
    picks = sys.argv[2:]
    if not picks:
        picks = sorted(p.name for p in imgdir.glob("*.jpg")
                       if not p.name.startswith("wall-"))[:4]
    if len(picks) < 4:
        sys.exit(f"需要 4 张图，只给了 {len(picks)} 张")
    for i, name in enumerate(picks[:4], 1):
        src = imgdir / Path(name).name
        if not src.exists():
            sys.exit(f"找不到 {src}")
        dst = imgdir / f"wall-{i}.jpg"
        square(src, dst)
        print(f"wall-{i}.jpg  <- {src.name}  {dst.stat().st_size // 1024}KB")


if __name__ == "__main__":
    main()
