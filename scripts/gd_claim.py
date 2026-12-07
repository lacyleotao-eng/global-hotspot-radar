#!/usr/bin/env python3
"""广东亲子：从选题池取一条来写（带认领，防两轮抢同一条）。

用法：
  python3 scripts/gd_claim.py                 # 取队首待拆，打印任务 JSON
  python3 scripts/gd_claim.py --peek          # 只看不认领
  python3 scripts/gd_claim.py --done <id> --slug <目录名>   # 标已完成
  python3 scripts/gd_claim.py --release <id>  # 写不出来，退回队列
  python3 scripts/gd_claim.py --observe <id> --reason <原因>  # 过期或来源不明，不再进入生产队列
  python3 scripts/gd_claim.py --slot 2        # 标明第几轮（写进 claim 便于排查）

认领超时：claim 超过 6 小时且目录里没有 article.html，视为废弃，可被重新取。
"""
import argparse
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "data/gd-family-plan.json"
DIGEST = ROOT / "data/yt-digest"
TZ = timezone(timedelta(hours=8))
STALE = timedelta(hours=6)


def now():
    return datetime.now(TZ)


KEEP = "[^0-9A-Za-z" + chr(0x4E00) + "-" + chr(0x9FFF) + "]+"


def slugify(it):
    base = f"{it['region']}-{re.sub(KEEP, '-', it['place']).strip('-')}"
    base = re.sub(r"-+", "-", base)[:40]
    return f"{now():%Y-%m-%d}-{base}"


def load():
    return json.loads(PLAN.read_text(encoding="utf-8"))


def save(plan):
    counts = {"total": len(plan["items"])}
    for it in plan["items"]:
        counts[it["status"]] = counts.get(it["status"], 0) + 1
    plan["counts"] = counts
    PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def claim_expired(it):
    c = it.get("claim")
    if not c:
        return True
    try:
        at = datetime.fromisoformat(c["at"])
    except Exception:
        return True
    if (DIGEST / c.get("slug", "_none")).joinpath("article.html").exists():
        return False
    return now() - at > STALE


def pick(plan, slot=None, peek=False):
    cands = [i for i in plan["items"] if i["status"] in ("待拆", "在写")]
    cands.sort(key=lambda x: x.get("queue") or 999)
    for it in cands:
        if it["status"] == "在写" and not claim_expired(it):
            continue
        if peek:
            return it
        it["status"] = "在写"
        it["claim"] = {"at": now().isoformat(timespec="seconds"), "slot": slot, "slug": slugify(it)}
        save(plan)
        return it
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--peek", action="store_true")
    ap.add_argument("--slot")
    ap.add_argument("--done")
    ap.add_argument("--release")
    ap.add_argument("--observe")
    ap.add_argument("--reason", default="")
    ap.add_argument("--slug")
    a = ap.parse_args()
    plan = load()

    if a.done:
        hit = next((i for i in plan["items"] if i["id"] == a.done), None)
        if not hit:
            raise SystemExit(f"没这条: {a.done}")
        hit["status"] = "已拆"
        hit["slug"] = a.slug or (hit.get("claim") or {}).get("slug")
        hit.pop("claim", None)
        hit.pop("queue", None)
        save(plan)
        print(json.dumps({"ok": True, "id": a.done, "slug": hit["slug"]}, ensure_ascii=False))
        return

    if a.release:
        hit = next((i for i in plan["items"] if i["id"] == a.release), None)
        if not hit:
            raise SystemExit(f"没这条: {a.release}")
        hit["status"] = "待拆"
        hit.pop("claim", None)
        save(plan)
        print(json.dumps({"ok": True, "released": a.release}, ensure_ascii=False))
        return

    if a.observe:
        hit = next((i for i in plan["items"] if i["id"] == a.observe), None)
        if not hit:
            raise SystemExit(f"没这条: {a.observe}")
        hit["status"] = "观察"
        hit.pop("claim", None)
        if a.reason:
            hit["dateReview"] = a.reason
        save(plan)
        print(json.dumps({"ok": True, "observed": a.observe, "reason": a.reason}, ensure_ascii=False))
        return

    it = pick(plan, a.slot, a.peek)
    if not it:
        print(json.dumps({"ok": False, "reason": "队列空了，先跑素材补给"}, ensure_ascii=False))
        raise SystemExit(0)
    out = {k: it.get(k) for k in ("id", "url", "title", "channel", "duration", "views", "publishedAt", "ageDays", "region", "place", "form", "angle", "note", "subs", "photoRisk", "queue")}
    out["slug"] = (it.get("claim") or {}).get("slug") or slugify(it)
    out["ok"] = True
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
