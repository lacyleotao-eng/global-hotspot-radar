#!/usr/bin/env python3
"""广东亲子：把新采到的候选追加进选题池（补给轮次用）。

输入 JSON 数组（文件路径参数），每条至少要有 id / url / title / region / place / form / angle。
已存在的 id 会被跳过（保留原状态）。新条目状态=待拆，queue 排到队尾。

用法：
  python3 scripts/gd_add.py /tmp/gd-new.json
  python3 scripts/gd_add.py /tmp/gd-new.json --dry
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "data/gd-family-plan.json"
FIELDS = ("id", "url", "title", "channel", "duration", "views", "region", "place",
          "publishedAt", "ageDays", "form", "angle", "subs", "photoRisk", "score", "note", "queueWhy")
FIELDS += ("freshnessTier", "fallbackReason")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--front", action="store_true", help="新鲜候选排在现有待拆队列前，保留正在写的条目在前")
    a = ap.parse_args()

    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    new = json.loads(Path(a.src).read_text(encoding="utf-8"))
    if isinstance(new, dict):
        new = new.get("items") or new.get("candidates") or []
    have = {i["id"] for i in plan["items"]}
    qmax = max([i.get("queue") or 0 for i in plan["items"]], default=0)

    candidates = [c for c in new if c.get("id") and c["id"] not in have]
    if a.front:
        candidates.sort(key=lambda c: (c.get("publishedAt") or "", c.get("views") or 0), reverse=True)
        writing = [i for i in plan["items"] if i.get("status") == "在写"]
        pending = sorted((i for i in plan["items"] if i.get("status") == "待拆"),
                         key=lambda i: i.get("queue") or 999)
        qstart = max((i.get("queue") or 0 for i in writing), default=0) + 1
        for offset, it in enumerate(pending, start=qstart + len(candidates)):
            it["queue"] = offset
        qmax = qstart - 1

    added = []
    for c in candidates:
        vid = c.get("id")
        rec = {k: c.get(k) for k in FIELDS if c.get(k) is not None}
        rec["id"] = vid
        rec["status"] = "待拆"
        qmax += 1
        rec["queue"] = qmax
        rec.setdefault("subs", "unknown")
        rec.setdefault("photoRisk", 3)
        plan["items"].append(rec)
        have.add(vid)
        added.append({"id": vid, "place": rec.get("place"), "queue": qmax})

    if not a.dry:
        counts = {"total": len(plan["items"])}
        for it in plan["items"]:
            counts[it["status"]] = counts.get(it["status"], 0) + 1
        plan["counts"] = counts
        PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"added": added, "count": len(added), "dry": a.dry}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
