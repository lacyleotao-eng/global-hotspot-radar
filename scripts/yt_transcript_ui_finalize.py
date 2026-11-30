#!/usr/bin/env python3
"""把 scripts/yt_transcript_ui.js 抓到的 transcript-ui.json 规整成标准产物。

输出（与 yt_transcript.py 一致，后续 yt_build_index / 抽帧脚本可直接读）：
  meta.json        元信息 + 系列标记（series/region）
  transcript.txt   [00:12:13] 文本
  transcript.json  [{t, text}]

用法：python3 scripts/yt_transcript_ui_finalize.py <dir> [--region 深圳] [--slug ...]
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def pad(t: str) -> str:
    """0:19 / 1:03 / 1:02:03 → 00:00:19 / 00:01:03 / 01:02:03"""
    parts = [int(x) for x in str(t).split(":") if x.strip().isdigit()]
    if not parts:
        return "00:00:00"
    while len(parts) < 3:
        parts.insert(0, 0)
    return f"{parts[0]:02d}:{parts[1]:02d}:{parts[2]:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--region", default="")
    ap.add_argument("--series", default="")
    args = ap.parse_args()

    d = Path(args.dir)
    if not d.is_absolute():
        d = ROOT / d
    src = d / "transcript-ui.json"
    doc = json.loads(src.read_text("utf-8"))

    segs = []
    for s in doc.get("segments") or []:
        text = re.sub(r"\s+", " ", s.get("text") or "").strip()
        if not text:
            continue
        segs.append({"t": pad(s.get("t")), "text": text})

    meta = doc.get("meta") or {}
    out = {
        "id": meta.get("id"),
        "title": meta.get("title") or "",
        "channel": meta.get("channel") or "",
        "duration": meta.get("duration"),
        "viewCount": meta.get("viewCount"),
        "uploadDate": meta.get("uploadDate") or "",
        "description": meta.get("description") or "",
        "chapters": [],
        "language": "zh",
        "subLangs": [],
        "autoLangs": [],
        "webpage": f"https://www.youtube.com/watch?v={meta.get('id')}",
        "segments": len(segs),
        "usedSubtitle": "web-transcript-panel",
        "series": args.series,
        "region": args.region,
        "fetchedAt": __import__("datetime").datetime.now().isoformat(timespec="seconds"),
    }
    (d / "meta.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")
    (d / "transcript.json").write_text(json.dumps(segs, ensure_ascii=False, indent=1), "utf-8")
    (d / "transcript.txt").write_text(
        "\n".join(f"[{s['t']}] {s['text']}" for s in segs) + "\n", "utf-8"
    )
    cjk = sum(len(re.findall(r"[\u4e00-\u9fff]", s["text"])) for s in segs)
    print(f"[ok] {d.name}｜{len(segs)} 段｜{cjk} 汉字｜{meta.get('duration')}s｜{out['title'][:40]}")


if __name__ == "__main__":
    main()
