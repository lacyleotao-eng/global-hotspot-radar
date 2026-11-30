#!/usr/bin/env python3
"""批量取广东亲子候选的字幕（走网页转写面板）。

用法：python3 scripts/gd_family_fetch.py            # 跑内置清单
      python3 scripts/gd_family_fetch.py --only 3aTRr-StOUg
"""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARAMS = ROOT / "data" / "yt-ui-params.json"
SCRIPT = (ROOT / "scripts" / "yt_transcript_ui.js").read_text("utf-8")

# id, slug, region
ITEMS = [
    ("hNlyTPvT6tM", "gd-sz-safari", "深圳"),
    ("R05G4HQO98o", "gd-sz-guangming", "深圳"),
    ("DR4A1DL7sZY", "gd-zhuhai-chimelong", "珠海"),
    ("yonQuLaJPzU", "gd-zhuhai-hengqin", "珠海"),
    ("45vdc7rvfrg", "gd-sz-neobio", "深圳"),
    ("4sTqFBw1Mek", "gd-sz-centralpark", "深圳"),
    ("uC_uTbXwRkA", "gd-sz-hotspring", "深圳"),
    ("Crt-ZJZvUxs", "gd-sz-kidshotel", "深圳"),
    ("KCoJ6e8q_KQ", "gd-foshan-zuMiao", "佛山"),
    ("CLmZjZeP0Yc", "gd-qingyuan", "清远"),
]


def run(vid, slug, region):
    d = ROOT / "data" / "yt-digest" / f"2026-11-30-{slug}"
    d.mkdir(parents=True, exist_ok=True)
    PARAMS.write_text(json.dumps({
        "url": f"https://www.youtube.com/watch?v={vid}",
        "out": str(d / "transcript-ui.json"),
    }, ensure_ascii=False), "utf-8")
    p = subprocess.run(["ego-browser", "nodejs"], input=SCRIPT, text=True,
                       capture_output=True, timeout=420, cwd=str(ROOT))
    tail = (p.stdout or "").strip().splitlines()[-1:] or ["(no output)"]
    print(f"  {vid} → {tail[0][:150]}")
    if not (d / "transcript-ui.json").exists():
        return False
    subprocess.run(["python3", "scripts/yt_transcript_ui_finalize.py", str(d), "--region", region],
                   cwd=str(ROOT), check=False)
    return True


ap = argparse.ArgumentParser()
ap.add_argument("--only", default="")
a = ap.parse_args()
only = set(x for x in a.only.split(",") if x)
ok = 0
for vid, slug, region in ITEMS:
    if only and vid not in only:
        continue
    print(f"[fetch] {slug} ({region})")
    ok += 1 if run(vid, slug, region) else 0
print(f"[done] {ok} 条")
