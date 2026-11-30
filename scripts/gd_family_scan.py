#!/usr/bin/env python3
"""广东周边亲子 · 选题扫描（一次性工具，产出 data/gd-family-candidates.json）

用法：
  python3 scripts/gd_family_scan.py            # 默认词表
  python3 scripts/gd_family_scan.py --n 14
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "gd-family-candidates2.json"
COOKIES = "/tmp/yt_cookies.txt"

QUERIES = [
    ("深圳亲子", "深圳 亲子 攻略"),
    ("深圳遛娃", "深圳 遛娃 攻略"),
    ("深圳两天一夜", "深圳 亲子 两天一夜"),
    ("广州周边", "广州 周边 亲子 周末"),
    ("广州遛娃", "广州 遛娃 一日游"),
    ("珠海亲子", "珠海 亲子 攻略"),
    ("佛山顺德", "佛山 顺德 亲子 一日游"),
    ("东莞惠州", "东莞 惠州 亲子 周边"),
    ("广东自驾", "广东 亲子 自驾 路线"),
    ("深圳室内", "深圳 室内 遛娃 下雨"),
    ("深圳公园", "深圳 公园 亲子 免费"),
    ("珠海长隆", "珠海 长隆 海洋王国 攻略"),
    ("惠州海边", "惠州 双月湾 亲子 攻略"),
    ("清远肇庆", "清远 肇庆 亲子 游玩"),
    ("广东露营", "广东 亲子 露营 营地"),
    ("深圳免费", "深圳 免费 遛娃 好去处"),
    ("广州长隆", "广州 长隆 攻略 门票"),
    ("深圳周末", "深圳 周末 带娃 去哪"),
    ("广东温泉", "广东 温泉 亲子 酒店"),
    ("佛山乐园", "佛山 亲子 乐园 攻略"),
]


def search(q, n, tries=3):
    cmd = [
        "yt-dlp", "--cookies", COOKIES, "--flat-playlist", "-J",
        "--no-warnings", f"ytsearch{n}:{q}",
    ]
    last = ""
    for i in range(tries):
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=240)
        if p.returncode == 0:
            try:
                return json.loads(p.stdout).get("entries") or []
            except Exception:
                pass
        last = ((p.stderr or "").strip().splitlines() or ["fail"])[-1][:110]
        # 本地代理偶发 connect error，换直连再试
        if i == 0 and ("proxy" in last.lower() or "connect" in last.lower()):
            cmd = [c for c in cmd]
            cmd.insert(1, "--proxy")
            cmd.insert(2, "")
            continue
    print(f"  [warn] {q}: {last}")
    return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=14)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = set(x for x in a.only.split(",") if x)

    rows = []
    for tag, q in QUERIES:
        if only and tag not in only:
            continue
        print(f"[search] {tag} :: {q}", flush=True)
        for e in search(q, a.n):
            vid = e.get("id")
            if not vid:
                continue
            rows.append({
                "q": tag,
                "kw": q,
                "id": vid,
                "title": e.get("title") or "",
                "channel": e.get("channel") or e.get("uploader") or "",
                "duration": e.get("duration"),
                "views": e.get("view_count"),
                "url": f"https://www.youtube.com/watch?v={vid}",
            })
    OUT.write_text(json.dumps({"fetchedAt": "2026-11-30", "rows": rows}, ensure_ascii=False, indent=1), "utf-8")
    print(f"[ok] {len(rows)} 条候选 → {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
