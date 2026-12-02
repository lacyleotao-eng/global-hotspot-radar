#!/usr/bin/env python3
"""B 站视频拆解 · 取流前的低成本帧探针（videoshot 联络表）

用法：
    python3 scripts/bili_probe.py BV1xxxxxxxxx --out /tmp/probe-bv

做什么：
1. 调 api.bilibili.com/x/player/videoshot 拿官方生成的 10x10 联络表（一般 2 页，覆盖全片）；
2. 下载到 --out 目录，打印每页覆盖的秒数区间（有 index 时）与格子尺寸；
3. 只判构图（有没有人脸/手/字幕），不判内容。

注意：
- 多数片子 videoshot 的 index 为空，拿不到「第几格=第几秒」，只能看构图分布；
- 联络表是 4800x2700 左右的大图，单页 < 1MB，比取流（100MB+）快两个数量级；
- 这里只看缩略，最终选帧仍要在 mp4 上精确抽。
"""
import argparse
import json
import os
import sys
import urllib.request

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
HEAD = {"User-Agent": UA, "Referer": "https://www.bilibili.com/",
        "Accept": "application/json, text/plain, */*"}


def http_json(url):
    req = urllib.request.Request(url, headers=HEAD)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))


def buvid3():
    try:
        d = http_json("https://api.bilibili.com/x/frontend/finger/spi")
        return (d.get("data") or {}).get("b_3")
    except Exception:
        return None


def view(bvid, b3):
    url = f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"
    h = dict(HEAD)
    if b3:
        h["Cookie"] = f"buvid3={b3}"
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))["data"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bvid")
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    b3 = buvid3()
    v = view(args.bvid, b3)
    aid, cid, dur = v["aid"], v["cid"], v["duration"]
    out = args.out or f"/tmp/probe-{args.bvid}"
    os.makedirs(out, exist_ok=True)
    print(f"{v['title']}\n  aid={aid} cid={cid} 时长={dur}s 稿件={v.get('tname')} UP={v['owner']['name']}")

    h = dict(HEAD)
    if b3:
        h["Cookie"] = f"buvid3={b3}"
    url = f"https://api.bilibili.com/x/player/videoshot?bvid={args.bvid}&cid={cid}&index=1"
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        j = json.loads(r.read().decode("utf-8", "ignore"))
    if j.get("code") != 0:
        print(f"  [fail] code={j.get('code')} {j.get('message')}", file=sys.stderr)
        return 1
    d = j["data"]
    imgs = d.get("image") or []
    idx = d.get("index") or []
    xl, yl = d.get("img_x_len"), d.get("img_y_len")
    print(f"  页数={len(imgs)} 格子={xl}x{yl} index={len(idx)} 条")
    for i, u in enumerate(imgs, 1):
        if u.startswith("//"):
            u = "https:" + u
        p = os.path.join(out, f"p{i}.jpg")
        req = urllib.request.Request(u, headers=HEAD)
        with urllib.request.urlopen(req, timeout=60) as r, open(p, "wb") as f:
            f.write(r.read())
        span = ""
        if idx:
            lo, hi = idx[0], idx[-1]
            span = f" 覆盖 {lo}–{hi}s"
            if len(imgs) > 1:
                per = len(idx) // len(imgs)
                lo, hi = idx[(i - 1) * per], idx[min(i * per - 1, len(idx) - 1)]
                span = f" 覆盖约 {lo}–{hi}s"
        print(f"  p{i}.jpg -> {p}{span}")
    print(f"  目录：{out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
