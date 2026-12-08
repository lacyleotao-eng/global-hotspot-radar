#!/usr/bin/env python3
"""广东周边亲子 · 选题扫描（一次性工具，产出 data/gd-family-candidates.json）

用法：
  python3 scripts/gd_family_scan.py            # 默认词表
  python3 scripts/gd_family_scan.py --n 14
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "gd-family-candidates.json"
COOKIES = "/tmp/yt_cookies.txt"

QUERIES = [
    # 深圳
    ("深圳亲子", "深圳 亲子 攻略"),
    ("深圳遛娃", "深圳 遛娃 攻略"),
    ("深圳两天一夜", "深圳 亲子 两天一夜"),
    ("深圳室内", "深圳 室内 遛娃 下雨"),
    ("深圳公园", "深圳 公园 亲子 免费"),
    ("深圳免费", "深圳 免费 遛娃 好去处"),
    ("深圳周末", "深圳 周末 带娃 去哪"),
    ("深圳滑雪", "深圳 滑雪 冰雪 室内"),
    ("深圳商场", "深圳 商场 亲子 玩乐"),
    ("深圳场馆", "深圳 少年宫 科技馆 博物馆 免费"),
    ("深圳书城", "深圳 书城 中心城 亲子 一日游"),
    ("深圳湾", "深圳湾 人才公园 亲子 骑行"),
    ("深圳大鹏", "深圳 大鹏 较场尾 亲子 海边"),
    # 广州
    ("广州周边", "广州 周边 亲子 周末"),
    ("广州遛娃", "广州 遛娃 一日游"),
    ("广州长隆", "广州 长隆 攻略 门票"),
    ("广州美食", "广州 美食 亲子 攻略"),
    ("广州广场", "广州 广场 商场 遛娃"),
    # 珠海中山江门
    ("珠海亲子", "珠海 亲子 攻略"),
    ("珠海长隆", "珠海 长隆 海洋王国 攻略"),
    ("珠海一日", "珠海 一日游 美食 景点"),
    ("中山江门", "中山 江门 亲子 一日游"),
    # 佛山
    ("佛山顺德", "佛山 顺德 亲子 一日游"),
    ("佛山乐园", "佛山 亲子 乐园 攻略"),
    ("佛山广场", "佛山 广场 商场 亲子"),
    # 东莞惠州
    ("东莞惠州", "东莞 惠州 亲子 周边"),
    ("惠州海边", "惠州 双月湾 亲子 攻略"),
    ("惠州一日", "惠州 亲子 一日游 景点"),
    # 广东全省
    ("广东自驾", "广东 亲子 自驾 路线"),
    ("广东露营", "广东 亲子 露营 营地"),
    ("广东温泉", "广东 温泉 亲子 酒店"),
    ("广东两天一夜", "广东 亲子游 两天一夜"),
    ("广东周边游", "广东 周边游 攻略 亲子"),
    ("广东美食景点", "广东 美食 景点 亲子 攻略"),
    ("广东滑雪", "广东 室内 滑雪 冰雪 乐园"),
    ("广东免费公园", "广东 免费 公园 遛娃"),
    ("广东门票", "广东 景点 门票 亲子 划算"),
    ("广东亲子", "广东 亲子 攻略"),
    ("广东亲子游", "广东 亲子游 攻略"),
    ("广东亲子旅游", "广东 亲子 旅游 带娃"),
    ("广东周末亲子", "广东 周末 亲子 好去处"),
    ("广东亲子一日游", "广东 亲子 一日游 路线"),
    ("广东亲子美食", "广东 亲子 美食 游玩"),
    ("广东亲子景点", "广东 亲子 景点 推荐"),
    ("广东亲子广场", "广东 亲子 广场 商场"),
    ("广东亲子公园", "广东 亲子 公园 遛娃"),
    ("广东亲子酒店", "广东 亲子 酒店 住宿"),
    ("广东室内亲子", "广东 室内 亲子 场馆 玩乐"),
    ("广东亲子免费", "广东 免费 亲子 景点 公园"),
    ("广东亲子海边", "广东 亲子 海边 沙滩"),
    ("广东亲子乐园", "广东 亲子 游乐园 乐园"),
    ("广东亲子动物园", "广东 亲子 动物园 农场"),
    ("广东亲子博物馆", "广东 亲子 博物馆 科技馆"),
    ("广东亲子农场", "广东 亲子 农场 采摘"),
    ("广东亲子水上", "广东 亲子 水上乐园 戏水"),
    ("广东亲子户外", "广东 亲子 户外 徒步 露营"),
    ("广东亲子文化", "广东 亲子 历史文化 景点"),
    # 粤北粤东粤西
    ("清远肇庆", "清远 肇庆 亲子 游玩"),
    ("韶关河源", "韶关 河源 亲子 自驾"),
    ("阳江湛江", "阳江 湛江 亲子 海边"),
]

# 按原有词表和日序轮换搜索，不固定单一关键词。
def pick_window(items, k):
    if k <= 0 or k >= len(items):
        return items
    start = (datetime.date.today().toordinal() * k) % len(items)
    return [items[(start + i) % len(items)] for i in range(k)]


def search(q, n, tries=3):
    cmd = [
        "yt-dlp", "--cookies", COOKIES, "--flat-playlist", "-J",
        "--no-warnings", f"ytsearch{n}:{q}",
    ]
    last = ""
    for i in range(tries):
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=240)
        except subprocess.TimeoutExpired:
            print(f"  [warn] {q}: 搜索详情超时，跳过此关键词", flush=True)
            return []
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


def upload_day(entry):
    raw = entry.get("upload_date") or ""
    for fmt in ("%Y%m%d", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(raw, fmt).date()
        except (TypeError, ValueError):
            pass
    timestamp = entry.get("timestamp")
    if timestamp is not None:
        try:
            return datetime.datetime.fromtimestamp(float(timestamp), datetime.timezone.utc).date()
        except (TypeError, ValueError, OverflowError, OSError):
            pass
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=14)
    ap.add_argument("--only", default="")
    ap.add_argument("--per-run", type=int, default=24, help="每天跑几个词，默认 24，按日序轮换全部关键词")
    a = ap.parse_args()
    only = set(x for x in a.only.split(",") if x)
    queries = QUERIES if only else pick_window(QUERIES, a.per_run)

    rows = []
    for tag, q in queries:
        if only and tag not in only:
            continue
        print(f"[search] {tag} :: {q}", flush=True)
        for e in search(q, a.n):
            vid = e.get("id")
            if not vid:
                continue
            published = upload_day(e)
            rows.append({
                "q": tag,
                "kw": q,
                "id": vid,
                "title": e.get("title") or "",
                "channel": e.get("channel") or e.get("uploader") or "",
                "duration": e.get("duration"),
                "views": e.get("view_count"),
                "publishedAt": published.strftime("%Y%m%d") if published else "",
                "ageDays": (datetime.date.today() - published).days if published else None,
                "url": f"https://www.youtube.com/watch?v={vid}",
            })
    OUT.write_text(json.dumps({"fetchedAt": datetime.date.today().isoformat(), "rows": rows}, ensure_ascii=False, indent=1), "utf-8")
    print(f"[ok] {len(rows)} 条候选 → {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
