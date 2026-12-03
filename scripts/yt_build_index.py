#!/usr/bin/env python3
"""汇总 data/yt-digest/* 里的视频拆解稿，生成站点用的索引。

产出：
  data/yt-digest/index.json   —— 供前端/脚本读取的清单
  data/yt-embed.js            —— window.__YT__，站点离线也能看

每篇拆解稿目录约定：
  meta.json     视频元信息 + category / categoryKey / guideTitle / dek / steps / images / cover
  article.html  正文（相对路径引 img/）
  img/          配图

用法：python3 scripts/yt_build_index.py
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIGEST = ROOT / "data" / "yt-digest"
SPEC_DIR = ROOT / "data" / "gzh-spec"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover_prompt import build_prompt  # noqa: E402  封面提示词模板只在这里维护一份

# 每天要发的篇数（写进 index.json，前端读，不在 JS 里再写死一遍）
DAILY_TARGET = 4       # YouTube 普通攻略，2 个出稿轮次各 2 篇（10:20 / 11:30）
GD_FAMILY_DAILY = 8    # 广东亲子系列，4 轮 × 2 篇（09:00 / 12:40 / 16:20 / 19:30），不占上面 4 篇
BILI_DAILY = 1         # B 站来源（19:10），不占上面 4 篇


def count_steps(html: str) -> int:
    """正文里 <h2><span class="num">N</span> 的个数就是步骤数（含第 0 步结论）。"""
    return len(re.findall(r'<h2>\s*<span class="num"', html))


def count_images(html: str) -> int:
    return len(re.findall(r"<img\s", html))


def load_cover_prompts():
    """spec 里的 coverPrompt → 可直接粘贴的封面提示词，按 slug 索引。

    spec 自带 slug 就用它；老 spec 没写 slug 时按「目录名以 -<文件名> 结尾」兜底，
    免得改名一次就悄悄丢按钮。
    """
    out = {}
    if not SPEC_DIR.exists():
        return out
    for p in sorted(SPEC_DIR.glob("*.json")):
        try:
            spec = json.loads(p.read_text("utf-8"))
        except Exception as e:
            print(f"[warn] {p.name} 解析失败：{e}")
            continue
        prompt = build_prompt(spec.get("coverPrompt"))
        if not prompt:
            continue
        slug = spec.get("slug") or ""
        if slug:
            out[slug] = prompt
        else:
            out[f"~{p.stem}"] = prompt
    return out


def pick_prompt(prompts, dirname):
    if dirname in prompts:
        return prompts[dirname]
    for k, v in prompts.items():
        if not k.startswith("~"):
            continue
        stem = k[1:]
        # 新稿的 spec 文件名直接用目录名，老稿是短名，两种都认
        if dirname == stem or dirname.endswith("-" + stem):
            return v
    return ""


def parse_title(html: str) -> str:
    m = re.search(r"<title>(.*?)</title>", html, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def build():
    docs = []
    prompts = load_cover_prompts()
    for d in sorted(DIGEST.iterdir()):
        if not d.is_dir():
            continue
        art = d / "article.html"
        meta_path = d / "meta.json"
        if not art.exists():
            continue
        meta = {}
        if meta_path.exists():
            try:
                meta = json.loads(meta_path.read_text("utf-8"))
            except Exception as e:
                print(f"[warn] {meta_path} 解析失败：{e}")
        html = art.read_text("utf-8")
        cover = meta.get("cover") or ""
        if not cover:
            m = re.search(r'<img[^>]+src="([^"]+)"', html)
            cover = m.group(1) if m else ""
        steps = meta.get("steps") or count_steps(html)
        images = meta.get("images") or count_images(html)
        docs.append({
            "slug": d.name,
            "url": f"data/yt-digest/{d.name}/article.html",
            # 有公众号排版版才给按钮：前端据此显示「公众号版 / 复制到公众号」
            "gzhUrl": (f"data/yt-digest/{d.name}/article-gzh.html"
                       if (d / "article-gzh.html").exists() else ""),
            # 封面提示词：站内「封面提示词」按钮直接复制这段，粘到豆包/ChatGPT 出 2.35:1 封面
            "coverPrompt": pick_prompt(prompts, d.name),
            "title": meta.get("guideTitle") or parse_title(html) or d.name,
            "dek": meta.get("dek", ""),
            "category": meta.get("category", "未分类"),
            "categoryKey": meta.get("categoryKey", "other"),
            "place": meta.get("city", ""),
            "source": meta.get("source", "youtube"),
            "channel": meta.get("channel", ""),
            "videoId": meta.get("id", ""),
            "videoUrl": meta.get("webpage", ""),
            "duration": meta.get("duration", 0),
            "views": meta.get("viewCount", 0),
            "publishedAt": meta.get("uploadDate", ""),
            "steps": steps,
            "images": images,
            "cover": f"data/yt-digest/{d.name}/{cover}" if cover else "",
            "digestAt": meta.get("digestAt", d.name[:10]),
            "series": meta.get("series", ""),
            "region": meta.get("region", ""),
            "kidsAge": meta.get("kidsAge", ""),
        })

    docs.sort(key=lambda x: (x["digestAt"], x["slug"]), reverse=True)
    payload = {
        "updatedAt": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "total": len(docs),
        "targetDaily": DAILY_TARGET,
        "gdFamilyDaily": GD_FAMILY_DAILY,
        "biliDaily": BILI_DAILY,
        "docs": docs,
    }
    (DIGEST / "index.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=1), "utf-8"
    )
    js = "/* 自动生成：scripts/yt_build_index.py */\nwindow.__YT__ = " + json.dumps(
        payload, ensure_ascii=False
    ) + ";\n"
    (ROOT / "data" / "yt-embed.js").write_text(js, "utf-8")
    print(f"[ok] {len(docs)} 篇 → data/yt-digest/index.json + data/yt-embed.js")
    for x in docs:
        print(f"  - {x['slug']}｜{x['source']}｜{x['category']}｜{x['steps']} 步｜{x['images']} 图")


if __name__ == "__main__":
    build()
