#!/usr/bin/env python3
"""检查候选的字幕可得性（决定能不能拆）。用法：python3 scripts/gd_subs_probe.py id1 id2 ..."""
import json
import subprocess
import sys

COOKIES = "/tmp/yt_cookies.txt"


def probe(vid):
    cmd = ["yt-dlp", "--cookies", COOKIES, "-J", "--no-warnings",
           "-f", "sb0", "--skip-download", f"https://www.youtube.com/watch?v={vid}"]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        return {"id": vid, "err": ((p.stderr or "").strip().splitlines() or ["fail"])[-1][:90]}
    d = json.loads(p.stdout)
    subs = list((d.get("subtitles") or {}).keys())
    autos = list((d.get("automatic_captions") or {}).keys())
    zh = [x for x in subs if x.startswith("zh")]
    zh_auto = [x for x in autos if x.startswith("zh")]
    return {
        "id": vid,
        "title": d.get("title"),
        "channel": d.get("channel"),
        "dur": d.get("duration"),
        "views": d.get("view_count"),
        "date": d.get("upload_date"),
        "subs": subs[:8],
        "auto_zh": zh_auto[:6],
        "auto_n": len(autos),
        "chapters": len(d.get("chapters") or []),
        "desc": (d.get("description") or "")[:220],
    }


ids = [x for x in sys.argv[1:] if x]
out = []
for v in ids:
    r = probe(v)
    out.append(r)
    flag = "人工" if r.get("subs") else ("自动" if r.get("auto_zh") else "无字幕")
    print(f'{v} | {flag:<3} | {r.get("dur")}s | {r.get("views")} | {r.get("date")} | {(r.get("title") or r.get("err"))[:56]}')
json.dump(out, open("/tmp/gd_subs.json", "w"), ensure_ascii=False, indent=1)
