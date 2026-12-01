#!/usr/bin/env python3
"""把结构化内容装配成「摸鱼绿」公众号 HTML（供 gzh-design 的组件库落地用）。

只做装配，不做创作：内容在 spec JSON 里，组件 HTML 全部照
~/.workbuddy/skills/gzh-design/references/theme-moyu-green.md 抄。

用法：
  python3 scripts/gzh_build.py data/gzh-spec/zhuhai-2d.json data/yt-digest/2026-11-30-gd-zhuhai-2d/article-gzh.html

行内标记：
  **文字**  绿色加粗（核心结论、专名）
  __文字__  绿色下划线（正文关键词，每段 1–3 处）
  ==文字==  黄色渐变高亮（每段 ≤1 处）
  !!文字!!  红色下划线（对比、否定）
  00:02:16  自动转成时间戳标签
"""
import json
import re
import sys
from pathlib import Path

# 图片必须是公网绝对地址：粘进公众号编辑器时，微信要按 src 去抓图再转存到自己的
# 图床，相对路径抓不到，粘过去就是一排碎图。所以这里按输出目录反推线上路径。
SITE = "https://lacyleotao-eng.github.io/global-hotspot-radar/"
IMG_BASE = ""


def img_src(u):
    if not u:
        return ""
    if u.startswith(("http://", "https://", "//")):
        return u
    return IMG_BASE + u.lstrip("./")

BODY = "font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;"

# 公众号版是给读者看的，不能留「内容来自视频」的痕迹：时间码、视频截帧图注、
# 原片/字幕/频道/博主这类词一律不许出现。时间码与「· 视频截帧」后缀能机械清掉，
# 语义层面的词（原片、视频、博主…）交给 check() 拦下来，逼作者重写成读者视角。
VIDEO_WORDS = ["视频", "原片", "截帧", "字幕", "博主", "频道", "YouTube", "youtube",
               "UP主", "up主", "视频号", "B站", "bilibili", "作者"]
TIME_RE = re.compile(r"[·、]?\s*\d{1,2}:\d{2}:\d{2}(?:\s*[/·、]\s*\d{1,2}:\d{2}:\d{2})*")


def scrub(s):
    """机械清除时间码与残留的图注后缀。"""
    s = TIME_RE.sub("", s)
    s = re.sub(r"\s*·\s*视频(?:截帧|截图)\s*", "", s)
    s = re.sub(r"\s*·\s*(?=[。，；：！？]|$)", "", s)
    s = re.sub(r"[ \t]{2,}", " ", s)
    s = re.sub(r"\s+([，。；：！？])", r"\1", s)
    return s.strip()


def walk_str(o, fn):
    if isinstance(o, str):
        return fn(o)
    if isinstance(o, list):
        return [walk_str(x, fn) for x in o]
    if isinstance(o, dict):
        return {k: walk_str(v, fn) for k, v in o.items()}
    return o


def check_video_free(spec):
    """返回还带视频痕迹的片段列表；非空就拒绝出稿。"""
    bad = []

    def visit(o, path=""):
        if isinstance(o, str):
            for w in VIDEO_WORDS:
                if w in o:
                    bad.append((path, w, o[:90]))
                    break
        elif isinstance(o, list):
            for i, x in enumerate(o):
                visit(x, f"{path}[{i}]")
        elif isinstance(o, dict):
            for k, v in o.items():
                visit(v, f"{path}.{k}" if path else k)

    visit(spec)
    return bad


WRAP = ('<section style="max-width:677px;margin:0 auto;background:#ffffff;'
        + BODY + 'color:#374151;line-height:1.75;letter-spacing:0.5px;overflow-x:hidden;">')


def inline(s):
    """行内标记 → 组件 HTML。顺序：先长后短，避免嵌套串味。"""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # 公众号版不显示时间码（scrub 已清过一轮，这里再兜一次，防止漏网）
    s = re.sub(r"\d{1,2}:\d{2}:\d{2}", "", s)
    s = re.sub(r"\*\*(.+?)\*\*", r'<strong style="color:#059669;"><span leaf="">\1</span></strong>', s)
    s = re.sub(r"__(.+?)__", r'<span style="border-bottom:2px solid #A7F3D0;font-weight:600;"><span leaf="">\1</span></span>', s)
    s = re.sub(r"==(.+?)==", r'<span style="background:linear-gradient(120deg,#FDE68A 0%,rgba(255,255,255,0) 100%);padding:0 4px;border-radius:2px;font-weight:600;color:#111827;"><span leaf="">\1</span></span>', s)
    s = re.sub(r"!!(.+?)!!", r'<span style="border-bottom:2px solid #FECACA;"><span leaf="">\1</span></span>', s)
    return s


def para(x, mb=16):
    return (f'<p style="margin-bottom:{mb}px;font-size:14px;line-height:1.9;text-align:justify;">'
            f'<span leaf="">{inline(x)}</span></p>')


def cover(c):
    return f'''<section style="margin:0 0 32px;background:#fff;border:1.5px solid rgba(5,150,105,0.15);border-radius:20px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,0.06);width:100%;">
  <section style="padding:32px 28px 28px;">
    <section style="display:flex;align-items:center;gap:8px;margin-bottom:28px;">
      <span style="width:6px;height:6px;background:#059669;border-radius:50%;"><span leaf=""><br></span></span>
      <span style="font-size:11px;font-weight:700;letter-spacing:3px;color:#059669;"><span leaf="">{c["tag"]}</span></span>
      <section style="flex:1;height:1px;overflow:hidden;background:linear-gradient(to right,rgba(5,150,105,0.12),transparent);"><span leaf=""><br></span></section>
      <span style="font-size:10px;color:#D1D5DB;font-weight:600;"><span leaf="">{c["date"]}</span></span>
    </section>
    <section>
      <p style="font-size:15px;color:#D1D5DB;margin:0 0 6px;text-decoration:line-through;letter-spacing:0.5px;">
        <span leaf="">{c["strike"]}</span>
      </p>
      <p style="font-size:24px;font-weight:900;color:#111827;margin:0;line-height:1.05;letter-spacing:-2px;">
        <span leaf="">{c["line1"]}</span><span style="color:#059669;"><span leaf="">{c["hl"]}</span></span>
      </p>
      <p style="font-size:24px;font-weight:900;color:#059669;margin:0 0 16px;line-height:1.05;letter-spacing:-2px;">
        <span leaf="">{c["line2"]}</span>
      </p>
      <section style="width:48px;height:3px;background:linear-gradient(to right,#059669,#34D399);border-radius:2px;margin-bottom:12px;">
        <span leaf=""><br></span></section>
      <p style="font-size:13px;color:#9CA3AF;margin:0;line-height:1.7;letter-spacing:0.5px;">
        <span leaf="">{c["sub"]}</span>
      </p>
    </section>
  </section>
  <section style="background:linear-gradient(135deg,#059669,#10B981);padding:12px 28px;display:flex;align-items:center;justify-content:space-between;">
    <p style="font-size:12px;color:rgba(255,255,255,0.9);margin:0;font-weight:600;letter-spacing:0.5px;">
      <span leaf="">{c["bottom"]}</span>
    </p>
    <section style="display:flex;gap:4px;">
      <span style="background:rgba(255,255,255,0.2);padding:1px 6px;border-radius:3px;font-size:8px;color:#fff;font-weight:600;"><span leaf="">{c["tags"][0]}</span></span>
      <span style="background:rgba(255,255,255,0.2);padding:1px 6px;border-radius:3px;font-size:8px;color:#fff;font-weight:600;"><span leaf="">{c["tags"][1]}</span></span>
    </section>
  </section>
</section>'''


def toc(items):
    cards = []
    for i, it in enumerate(items):
        if i == 0:
            cards.append(f'''    <section style="display:inline-block;white-space:normal;vertical-align:top;width:110px;background:linear-gradient(135deg,#059669,#10B981);border-radius:12px;padding:12px;margin-right:8px;">
      <p style="font-size:9px;font-weight:700;color:rgba(255,255,255,0.7);letter-spacing:1px;margin:0 0 5px;"><span leaf="">PART {it["no"]}</span></p>
      <p style="font-size:13px;font-weight:800;color:#fff;margin:0 0 3px;"><span leaf="">{it["name"]}</span></p>
      <p style="font-size:10px;color:rgba(255,255,255,0.7);margin:0;"><span leaf="">{it["sub"]}</span></p>
    </section>''')
        else:
            cards.append(f'''    <section style="display:inline-block;white-space:normal;vertical-align:top;width:110px;background:#fff;border:1px solid #E5E7EB;border-radius:12px;padding:12px;margin-right:8px;box-shadow:0 2px 6px rgba(0,0,0,0.04);">
      <p style="font-size:9px;font-weight:700;color:#9CA3AF;letter-spacing:1px;margin:0 0 5px;"><span leaf="">PART {it["no"]}</span></p>
      <p style="font-size:13px;font-weight:800;color:#111827;margin:0 0 3px;"><span leaf="">{it["name"]}</span></p>
      <p style="font-size:10px;color:#9CA3AF;margin:0;"><span leaf="">{it["sub"]}</span></p>
    </section>''')
    return f'''<section style="margin:0 20px 32px;">
  <section style="display:flex;align-items:center;justify-content:space-between;margin-bottom:10px;">
    <p style="font-size:10px;color:#9CA3AF;margin:0;text-transform:uppercase;letter-spacing:2px;font-weight:600;"><span leaf="">{len(items)} PARTS</span></p>
    <p style="font-size:10px;color:#9CA3AF;margin:0;"><span leaf="">滑动查看 →</span></p>
  </section>
  <section style="overflow-x:scroll;-webkit-overflow-scrolling:touch;white-space:nowrap;padding-bottom:8px;">
{chr(10).join(cards)}
  </section>
</section>'''


def chapter(ch, first=False):
    mt = 16 if first else 48
    num = ch["no"]
    part = "LAST" if num == "///" else "PART"
    body = []
    for it in ch["items"]:
        t = it["t"]
        if t == "p":
            body.append(para(it["x"], it.get("mb", 16)))
        elif t == "card":
            body.append(f'''<section style="background:#FFF;border:1px dashed #BBF7D0;border-radius:8px;padding:14px 16px;margin-bottom:24px;text-align:center;">
  <p style="font-size:12px;color:#9CA3AF;margin:0 0 6px;line-height:1.5;"><span leaf="">{it.get("prefix","")}</span></p>
  <p style="margin:0;line-height:1.6;"><span style="font-size:15px;color:#059669;font-weight:bold;border-bottom:3px solid #FDE68A;padding-bottom:2px;"><span leaf="">{it["x"]}</span></span></p>
</section>''')
        elif t == "table":
            head = "".join(f'<th style="background:#059669;color:#fff;font-weight:700;padding:8px 12px;text-align:left;"><span leaf="">{inline(h)}</span></th>' for h in it["head"])
            rows = []
            for ri, row in enumerate(it["rows"]):
                bg = "background:#F9FAFB;" if ri % 2 else ""
                cells = "".join(f'<td style="padding:8px 12px;border-bottom:1px solid #E5E7EB;color:#374151;{bg}"><span leaf="">{inline(c)}</span></td>' for c in row)
                rows.append(f'      <tr>{cells}</tr>')
            body.append(f'''<section style="margin-bottom:24px;overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;font-size:13px;">
    <thead><tr>{head}</tr></thead>
    <tbody>
{chr(10).join(rows)}
    </tbody>
  </table>
</section>''')
        elif t == "ol":
            lis = []
            for i, x in enumerate(it["items"], 1):
                lis.append(f'''  <section style="display:flex;align-items:flex-start;gap:10px;margin-bottom:12px;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;background:#059669;color:#fff;font-size:11px;font-weight:700;border-radius:50%;flex-shrink:0;margin-top:2px;"><span leaf="">{i}</span></span>
    <p style="font-size:14px;color:#374151;margin:0;line-height:1.9;flex:1;"><span leaf="">{inline(x)}</span></p>
  </section>''')
            body.append('<section style="margin-bottom:24px;">\n' + "\n".join(lis) + "\n</section>")
        elif t == "pill":
            body.append(f'''<section style="margin-bottom:14px;">
  <p style="margin:0 0 6px;">
    <span style="display:inline-block;font-size:13px;font-weight:700;color:#059669;background:rgba(5,150,105,0.08);padding:3px 10px;border-radius:999px;"><span style="display:inline-block;width:6px;height:6px;background:#059669;border-radius:50%;margin-right:5px;vertical-align:middle;"><span leaf=""><br></span></span><span leaf="">{it["x"]}</span></span>
  </p>
  <p style="font-size:13px;color:#4B5563;margin:0;line-height:1.7;text-align:justify;"><span leaf="">{inline(it.get("d",""))}</span></p>
</section>''')
        elif t == "tip":
            kind = it.get("kind", "green")
            if kind == "warn":
                body.append(f'''<section style="padding:6px 0 4px;margin-bottom:16px;">
  <p style="margin-bottom:6px;font-size:12px;font-weight:700;color:#9CA3AF;letter-spacing:1px;"><span style="color:rgb(255,76,0);"><span leaf="">！{it.get("title","注意")}</span></span></p>
  <p style="font-size:13px;color:#374151;margin:0;line-height:1.7;"><span style="color:rgb(136,136,136);font-weight:bold;"><span leaf="">{inline(it["x"])}</span></span></p>
</section>''')
            elif kind == "yellow":
                body.append(f'''<section style="background:#FFFBEB;border:1px solid #FDE68A;border-radius:12px;padding:12px 16px;margin-bottom:20px;">
  <p style="font-size:13px;color:#92400E;margin:0;font-weight:700;"><span leaf="">{inline(it["x"])}</span></p>
</section>''')
            elif kind == "info":
                body.append(f'''<section style="background:#F0FDF4;padding:12px 16px;border-radius:8px;border:1px solid #BBF7D0;margin-bottom:20px;">
  <p style="font-size:13px;color:#374151;margin:0;line-height:1.7;text-align:justify;"><span leaf="">{inline(it["x"])}</span></p>
</section>''')
            else:
                body.append(f'''<section style="padding:6px 0 4px;margin-bottom:16px;">
  <p style="margin-bottom:6px;font-size:12px;font-weight:700;color:#9CA3AF;letter-spacing:1px;"><span style="color:#059669;"><span leaf="">✦ {it.get("title","")}</span></span></p>
  <p style="font-size:13px;color:#374151;margin:0;line-height:1.7;"><span leaf="">{inline(it["x"])}</span></p>
</section>''')
        elif t == "img":
            cap = it.get("cap", "")
            caphtml = (f'<p style="font-size:11px;color:#9CA3AF;margin:6px 0 0;line-height:1.6;letter-spacing:0.5px;">'
                       f'<span leaf="">{inline(cap)}</span></p>') if cap else ""
            body.append(f'''<section style="text-align:center;margin-bottom:24px;border-radius:12px;overflow:hidden;">
  <img src="{img_src(it["src"])}" style="width:100%;border-radius:12px;display:block;" alt="{it.get('alt','')}">
  {caphtml}
</section>''')
    return f'''<section style="margin-top:{mt}px;margin-bottom:32px;padding:0 20px;">
  <section style="display:flex;align-items:center;gap:16px;margin-bottom:24px;">
    <section style="text-align:center;flex-shrink:0;">
      <p style="margin:0;font-size:28px;font-weight:900;color:#059669;line-height:1;letter-spacing:-2px;"><span leaf="">{num}</span></p>
      <p style="margin:0;font-size:8px;font-weight:700;color:#D1D5DB;letter-spacing:2px;"><span leaf="">{part}</span></p>
    </section>
    <span style="width:1px;height:36px;background:#E5E7EB;flex-shrink:0;"><span leaf=""><br></span></span>
    <section>
      <p style="margin:0 0 1px;font-size:17px;font-weight:900;color:#111827;letter-spacing:0.3px;"><span leaf="">{ch["cn"]}</span></p>
      <p style="margin:0;font-size:11px;font-weight:600;color:#9CA3AF;letter-spacing:1.5px;"><span leaf="">{ch["en"]}</span></p>
    </section>
  </section>
{chr(10).join(body)}
</section>'''


def footer(sign):
    sign_html = ""
    if sign:
        sign_html = f'<section style="padding:0 20px;margin-bottom:20px;">' + "".join(para(s) for s in sign) + '</section>'
    return sign_html + '''<section style="margin:0 20px 24px;">
  <section style="background:radial-gradient(circle at center,#F9FAFB 0%,#FFFFFF 100%);border:1px solid #E5E7EB;border-radius:16px;padding:32px 20px;text-align:center;box-shadow:0 4px 12px rgba(0,0,0,0.03);">
    <p style="font-size:13px;font-weight:bold;color:#111827;margin:0 0 20px;line-height:1.6;"><span leaf="">既然看到这里了，如果觉得有用，随手点个赞、在看、转发三连吧。</span></p>
    <section style="display:flex;justify-content:center;gap:24px;margin-bottom:16px;">
      <section style="text-align:center;color:#4B5563;">
        <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:#fff;border-radius:12px;box-shadow:0 2px 4px rgba(0,0,0,0.05);border:1px solid #F3F4F6;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3zM7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3"></path></svg>
        </section>
        <span style="font-size:10px;font-weight:600;"><span leaf="">点赞</span></span>
      </section>
      <section style="text-align:center;color:#4B5563;">
        <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:#fff;border-radius:12px;box-shadow:0 2px 4px rgba(0,0,0,0.05);border:1px solid #F3F4F6;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="3"></circle><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path></svg>
        </section>
        <span style="font-size:10px;font-weight:600;"><span leaf="">在看</span></span>
      </section>
      <section style="text-align:center;color:#059669;">
        <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:#ECFDF5;border-radius:12px;box-shadow:0 2px 4px rgba(5,150,105,0.15);border:1px solid #A7F3D0;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18v-4a8 8 0 0 1 8-8h8"></path><polyline points="16 2 20 6 16 10"></polyline></svg>
        </section>
        <span style="font-size:10px;font-weight:600;"><span leaf="">转发</span></span>
      </section>
    </section>
    <p style="font-size:10px;color:#9CA3AF;letter-spacing:1px;margin:0;"><span leaf="">THANKS FOR READING</span></p>
  </section>
</section>'''


def build(spec):
    parts = [WRAP, cover(spec["cover"]), toc(spec["toc"])]
    if spec.get("lead"):
        parts.append('<section style="padding:0 20px;margin-bottom:8px;">' + para(spec["lead"]["x"]) + '</section>')
    for i, ch in enumerate(spec["chapters"]):
        parts.append(chapter(ch, first=(i == 0)))
    parts.append(footer(spec.get("sign")))
    parts.append("</section>")
    return "\n".join(parts) + "\n"


def main():
    global IMG_BASE
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    # 线上图片目录 = data/yt-digest/<slug>/img/xxx，slug 就是输出目录名
    IMG_BASE = f"{SITE}data/yt-digest/{out.parent.name}/"
    spec = json.loads(src.read_text(encoding="utf-8"))
    # 封面提示词跟文章一起定稿：缺了站内就不会出现「封面提示词」按钮，
    # 这里只提醒不阻断（有的稿子可能确实不需要封面图）。
    if not spec.get("coverPrompt"):
        print(f"[warn] {src.name} 缺 coverPrompt，站内不会显示「封面提示词」按钮")
    if not spec.get("slug"):
        print(f"[warn] {src.name} 缺 slug，封面提示词要靠文件名末段匹配目录名")
    spec = walk_str(spec, scrub)
    bad = check_video_free(spec)
    if bad:
        print(f"[拒绝出稿] {src} 里还有 {len(bad)} 处视频痕迹，公众号版不允许出现：")
        for path, word, txt in bad:
            print(f"  - {path}  含「{word}」：{txt}")
        print("改写成读者视角（不提视频、不提原片、不写时间戳）后重跑。")
        sys.exit(2)
    out.write_text(build(spec), encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size} bytes) img-base={IMG_BASE}")


if __name__ == "__main__":
    main()
