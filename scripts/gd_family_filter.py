#!/usr/bin/env python3
"""广东亲子候选初筛：区域命中 + 时长 + 热度 + 标题形态，输出短名单。"""
import json
import re
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "gd-family-candidates.json"
OUT = ROOT / "data" / "gd-family-shortlist.json"

REGION = [
    "深圳", "广州", "珠海", "佛山", "顺德", "东莞", "惠州", "清远", "肇庆", "中山",
    "江门", "汕头", "潮州", "韶关", "河源", "阳江", "茂名", "湛江", "云浮", "梅州",
    "汕尾", "揭阳", "广东", "大湾区", "长隆", "大鹏", "南澳", "双月湾", "巽寮",
    "从化", "增城", "花都", "番禺", "南沙", "横琴", "开平", "英德", "海陵岛",
]

MAX_AGE_DAYS = 365
MIN_VIEWS = 10000


def upload_day(value):
    raw = value or ""
    for fmt in ("%Y%m%d", "%Y-%m-%d"):
        try:
            return datetime.strptime(raw, fmt).date()
        except (TypeError, ValueError):
            pass
    return None
GOOD = ["攻略", "懒人包", "路线", "行程", "费用", "花费", "门票", "交通", "住宿",
        "避坑", "怎么去", "几点", "清单", "预算", "一日游", "两天一夜", "3日", "2日",
        "大全", "合集", "整理", "实测", "推荐", "盘点", "地铁", "免费"]
BAD = ["vlog", "日常", "记录", "开箱", "unboxing", "reaction", "挑战", "第一次",
       "沉浸式", "跟我", "我的一天", "实况", "直播", "花絮", "翻唱", "鬼畜"]

rows = json.load(open(SRC))["rows"]
seen, uniq = set(), []
for x in rows:
    if x["id"] in seen:
        continue
    seen.add(x["id"])
    uniq.append(x)

out = []
for x in uniq:
    t = x["title"]
    dur = x.get("duration") or 0
    views = x.get("views") or 0
    published = upload_day(x.get("publishedAt"))
    if published is None:
        continue
    age_days = (date.today() - published).days
    if age_days < 0 or age_days > MAX_AGE_DAYS or views < MIN_VIEWS:
        continue
    if not (360 <= dur <= 2400):
        continue
    if not any(r in t for r in REGION):
        continue
    score = 0
    for w in GOOD:
        if w in t:
            score += 2
    for w in BAD:
        if w.lower() in t.lower():
            score -= 3
    if views >= 100000:
        score += 3
    elif views >= 20000:
        score += 2
    elif views >= 10000:
        score += 1
    elif views < 3000:
        score -= 2
    out.append({**x, "publishedAt": published.strftime("%Y%m%d"), "ageDays": age_days, "score": score})

out.sort(key=lambda x: (x["publishedAt"], x["score"], x["views"] or 0), reverse=True)
json.dump({"generatedAt": date.today().isoformat(), "n": len(out), "rows": out},
          open(OUT, "w"), ensure_ascii=False, indent=1)
print(f"{len(out)} 条入围 → {OUT.name}")
for x in out[:50]:
    m = (x["duration"] or 0) // 60
    print(f'{x["score"]:>3} | {x["publishedAt"]}（{x["ageDays"]}天）| {m:>2}分 | {x["views"]:>7} | {x["q"]:<6} | {x["title"][:62]} | {x["channel"][:14]} | {x["id"]}')
