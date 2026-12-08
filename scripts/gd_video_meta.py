#!/usr/bin/env python3
"""Read upload dates from public YouTube watch-page metadata (never fetch media)."""
import datetime
import re
import urllib.error
import urllib.request


def youtube_published_date(video_id, url=None, timeout=18):
    if not video_id and not url:
        return None
    target = url or f"https://www.youtube.com/watch?v={video_id}"
    if "hl=" not in target:
        target += ("&" if "?" in target else "?") + "hl=zh-CN"
    req = urllib.request.Request(
        target,
        headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131 Safari/537.36",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.7",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            html = response.read(2_500_000).decode("utf-8", "replace")
    except (urllib.error.URLError, TimeoutError, OSError):
        return None

    values = []
    for pattern in (
        r'"publishDate"\s*:\s*\{\s*"simpleText"\s*:\s*"([^"]+)"',
        r'"uploadDate"\s*:\s*"([^"]+)"',
        r'"datePublished"\s*:\s*"([^"]+)"',
        r'<meta[^>]+itemprop=["\'](?:uploadDate|datePublished)["\'][^>]+content=["\']([^"\']+)',
    ):
        values.extend(re.findall(pattern, html, flags=re.IGNORECASE))

    for value in values:
        match = re.search(r"(20\d{2})年\s*(\d{1,2})月\s*(\d{1,2})日", value)
        if not match:
            match = re.search(r"(20\d{2})[-/.](\d{1,2})[-/.](\d{1,2})", value)
        if match:
            try:
                return datetime.date(*map(int, match.groups()))
            except ValueError:
                continue
    return None
