#!/usr/bin/env python3
"""广东亲子候选初筛：区域命中 + 时长 + 标题形态，按新近程度与播放量排序。"""
import json
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from gd_video_meta import youtube_published_date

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
MAX_ENRICH = 160
TZ = timezone(timedelta(hours=8))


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

candidate_doc = json.loads(SRC.read_text(encoding="utf-8"))
rows = candidate_doc["rows"]
seen, uniq = set(), []
for x in rows:
    if x["id"] in seen:
        continue
    seen.add(x["id"])
    uniq.append(x)

prequalified = []
for x in uniq:
    t = x["title"]
    dur = x.get("duration") or 0
    raw_views = x.get("views")
    views = raw_views or 0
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
    prequalified.append({**x, "score": score})

# yt-dlp's flat YouTube search results do not include upload_date. Enrich a
# broad, topic-ranked batch from public watch-page metadata before enforcing
# the 365-day rule. This is metadata-only; it never requests video streams.
unknown = [x for x in prequalified if not upload_day(x.get("publishedAt"))]
unknown.sort(key=lambda x: (-x["score"], -(x.get("views") or 0)))
to_enrich = unknown[:MAX_ENRICH]
with ThreadPoolExecutor(max_workers=8) as pool:
    dates = list(pool.map(lambda x: youtube_published_date(x.get("id"), x.get("url")), to_enrich))
resolved = 0
today = datetime.now(TZ).date()
for x, published in zip(to_enrich, dates):
    if published:
        x["publishedAt"] = published.strftime("%Y%m%d")
        x["ageDays"] = (today - published).days
        resolved += 1

# Persist dates back into the scan result so downstream queue creation does
# not lose the verification performed here.
date_by_id = {x["id"]: x["publishedAt"] for x in prequalified if x.get("publishedAt")}
for row in rows:
    if row.get("id") in date_by_id:
        row["publishedAt"] = date_by_id[row["id"]]
        published = upload_day(row["publishedAt"])
        row["ageDays"] = (today - published).days if published else None
SRC.write_text(json.dumps(candidate_doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

out = []
for x in prequalified:
    published = upload_day(x.get("publishedAt"))
    age_days = (today - published).days if published else None
    # Unknown, future-dated, and over-365-day uploads never enter the pool.
    # Views have no minimum and only affect ranking after recency.
    if age_days is None or age_days < 0 or age_days > MAX_AGE_DAYS:
        continue
    out.append({**x,
                "publishedAt": published.strftime("%Y%m%d"),
                "ageDays": age_days,
                "freshnessTier": "qualified",
                "fallbackReason": ""})

out.sort(key=lambda x: (x["ageDays"], -(x["views"] or 0), -x["score"]))
json.dump({"generatedAt": datetime.now(TZ).date().isoformat(), "n": len(out), "rows": out},
          open(OUT, "w"), ensure_ascii=False, indent=1)
print(f"原视频页发布日期已补核 {resolved}/{len(to_enrich)} 条；{len(out)} 条合格候选 → {OUT.name}，按新近程度优先、播放量排序")
for x in out[:50]:
    m = (x["duration"] or 0) // 60
    age = f'{x["ageDays"]}天' if x.get("ageDays") is not None else "日期未知"
    print(f'{age:>5} | {x["score"]:>3} | {x["publishedAt"] or "未知"} | {m:>2}分 | {x["views"]:>7} | {x["q"]:<6} | {x["title"][:62]} | {x["channel"][:14]} | {x["id"]}')
