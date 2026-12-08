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
from gd_video_meta import youtube_published_date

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


def published_day(it):
    raw = it.get("publishedAt") or ""
    for fmt in ("%Y%m%d", "%Y-%m-%d"):
        try:
            return datetime.strptime(raw, fmt).date()
        except (TypeError, ValueError):
            pass
    return None


def pick(plan, slot=None, peek=False):
    cands = [i for i in plan["items"] if i["status"] in ("待拆", "在写")]
    cands.sort(key=lambda x: x.get("queue") or 999)
    changed = False
    eligible = []
    for it in cands:
        published = published_day(it)
        if published is None:
            published = youtube_published_date(it.get("id"), it.get("url"))
            if published:
                it["publishedAt"] = published.strftime("%Y%m%d")
                it["dateReview"] = f"原视频页核实：{published.isoformat()}"
                changed = True
        age_days = (now().date() - published).days if published else None
        if age_days is None or age_days < 0 or age_days > 365:
            if not peek and age_days is not None:
                it["status"] = "观察"
                it.pop("claim", None)
                it["dateReview"] = f"超过365天：{age_days}天" if age_days > 365 else "原视频发布日期晚于当前日期"
                changed = True
            elif not peek:
                # Keep transient lookup failures retryable; unknown is never
                # eligible, but it should not be permanently removed from the queue.
                it["dateReview"] = "原视频页本次无法核实发布日期；下轮重试"
                changed = True
            continue
        it["ageDays"] = age_days
        changed = True
        if it["status"] == "在写" and not claim_expired(it):
            continue
        eligible.append(it)

    # Queue numbers already encode the date/heat ranking from the scan. Keep
    # released candidates at the tail instead of letting a fresh upload jump
    # ahead of the queue on every retry.
    eligible.sort(key=lambda x: (x.get("queue") or 999, x.get("ageDays", 9999), -(x.get("views") or 0), -(x.get("score") or 0)))
    if changed:
        save(plan)
    if not eligible:
        return None
    it = eligible[0]
    if peek:
        return it
    it["status"] = "在写"
    it["claim"] = {"at": now().isoformat(timespec="seconds"), "slot": slot, "slug": slugify(it)}
    save(plan)
    return it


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
        tail = max((i.get("queue") or 0 for i in plan["items"]), default=0) + 1
        hit["queue"] = tail
        save(plan)
        print(json.dumps({"ok": True, "released": a.release, "queue": tail}, ensure_ascii=False))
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
        pending = sum(1 for row in plan["items"] if row.get("status") in ("待拆", "在写"))
        reason = "队列空了，先跑素材补给" if pending == 0 else f"无已核实日期且365天内的候选；仍有{pending}条待核，请运行素材补给"
        print(json.dumps({"ok": False, "reason": reason}, ensure_ascii=False))
        raise SystemExit(0)
    out = {k: it.get(k) for k in ("id", "url", "title", "channel", "duration", "views", "publishedAt", "ageDays", "region", "place", "form", "angle", "note", "subs", "photoRisk", "queue")}
    out["slug"] = (it.get("claim") or {}).get("slug") or slugify(it)
    out["ok"] = True
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
