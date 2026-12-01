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


# ============================================================================
# 游记版（style = "trip"）
# ----------------------------------------------------------------------------
# 「新闻感」不是配色问题，是四件事叠出来的：编号章节 + 全大写英文小标 +
# 「先看结论」这种倒金字塔开头 + 满篇表格。读者一眼判定「这是资料」，就不
# 会觉得好玩。游记版把骨架换成「时间 + 地点」，强制每节先用一句话写现场，
# 数字收进米色「顺手记」便签，正文放大到 15px、行距 1.95、关键词换暖色。
# 旧版（moyu-green）一行没动，spec 里删掉 "style": "trip" 就能回退。
# ============================================================================

TRIP_PAPER = "#FFFDF8"
TRIP_INK = "#23201C"
TRIP_BODY = "#45403A"
TRIP_MUTED = "#8C8578"
TRIP_LINE = "#E8E2D6"
TRIP_NOTE = "#FBF6EC"
TRIP_ACCENT = "#047857"
TRIP_WARM = "#B4643A"
SERIF = "font-family:'Songti SC','Noto Serif SC',STSong,'Source Han Serif SC',serif;"

TRIP_WRAP = ('<section style="max-width:677px;margin:0 auto;background:' + TRIP_PAPER + ';'
             + BODY + 'color:' + TRIP_BODY + ';line-height:1.9;letter-spacing:0;overflow-x:hidden;">')


def t_inline(s):
    """游记版的行内标记：同样的语法，换成暖色系。"""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\d{1,2}:\d{2}:\d{2}", "", s)
    s = re.sub(r"\*\*(.+?)\*\*", r'<strong style="color:' + TRIP_ACCENT + r';"><span leaf="">\1</span></strong>', s)
    s = re.sub(r"__(.+?)__", r'<span style="border-bottom:2px solid #CBE9D6;"><span leaf="">\1</span></span>', s)
    s = re.sub(r"==(.+?)==", r'<span style="background:linear-gradient(120deg,#F7E3C4 0%,rgba(255,253,248,0) 100%);padding:0 3px;border-radius:2px;color:#23201C;"><span leaf="">\1</span></span>', s)
    s = re.sub(r"!!(.+?)!!", r'<span style="border-bottom:2px solid #EBCDBB;color:' + TRIP_WARM + r';"><span leaf="">\1</span></span>', s)
    return s


def t_para(x, mb=20):
    return (f'<p style="margin:0 0 {mb}px;font-size:15px;line-height:1.95;color:{TRIP_BODY};">'
            f'<span leaf="">{t_inline(x)}</span></p>')


def t_big(x):
    """呼吸句：整段只有一句话，用宋体放大，给眼睛一块空地。"""
    return (f'<section style="margin:34px 0 30px;">'
            f'<span style="display:block;width:26px;height:2px;background:{TRIP_ACCENT};'
            f'margin-bottom:13px;"><span leaf=""><br></span></span>'
            f'<p style="margin:0;font-size:20px;line-height:1.68;font-weight:700;'
            f'color:{TRIP_INK};{SERIF}"><span leaf="">{t_inline(x)}</span></p></section>')


def _lead_html(lead):
    if isinstance(lead, list):
        return "<br>".join(f'<span leaf="">{t_inline(x)}</span>' for x in lead)
    return f'<span leaf="">{t_inline(lead)}</span>'


def t_cover(c):
    hero = ""
    if c.get("hero"):
        hero = (f'<img src="{img_src(c["hero"])}" style="width:100%;display:block;" '
                f'alt="{c.get("alt","")}">')
    route = c.get("route") or []
    route_html = ""
    if route:
        route_html = ('<p style="margin:14px 0 0;font-size:12px;color:' + TRIP_MUTED + ';'
                      'line-height:1.9;letter-spacing:0.5px;"><span leaf="">'
                      + ' <span style="color:#D6CFC0;">·</span> '.join(route)
                      + '</span></p>')
    return f'''<section style="margin:0 0 8px;">
  {hero}
  <section style="margin:-30px 16px 0;position:relative;background:#FFFFFF;border-radius:16px;padding:26px 22px 24px;box-shadow:0 8px 28px rgba(35,32,28,0.10);">
    <p style="margin:0 0 12px;font-size:11px;font-weight:700;color:{TRIP_ACCENT};letter-spacing:2.5px;">
      <span leaf="">{c.get("kicker","")}</span>
    </p>
    <p style="margin:0;font-size:27px;font-weight:700;color:{TRIP_INK};line-height:1.32;{SERIF}">
      <span leaf="">{c.get("title1","")}</span>
    </p>
    <p style="margin:2px 0 0;font-size:27px;font-weight:700;color:{TRIP_ACCENT};line-height:1.32;{SERIF}">
      <span leaf="">{c.get("title2","")}</span>
    </p>
    <p style="margin:16px 0 0;font-size:13.5px;color:{TRIP_BODY};line-height:1.9;">
      {_lead_html(c.get("lead",""))}
    </p>
    {route_html}
  </section>
</section>'''


def t_route(items):
    """取代 PART 目录：一条用箭头串起来的路线，不是六个议程方块。"""
    if not items:
        return ""
    chain = ' <span style="color:#D6CFC0;">→</span> '.join(
        f'<span style="white-space:nowrap;">{x}</span>' for x in items)
    return f'''<section style="margin:26px 22px 6px;">
  <p style="margin:0;font-size:11px;font-weight:700;color:#B3AA98;letter-spacing:3px;">
    <span leaf="">这一路</span>
  </p>
  <p style="margin:8px 0 0;font-size:13px;color:{TRIP_MUTED};line-height:2;letter-spacing:0.4px;">
    <span leaf="">{chain}</span>
  </p>
</section>'''


def t_daydiv(label, note):
    return f'''<section style="margin:56px 22px 0;">
  <p style="margin:0 0 4px;font-size:11px;font-weight:700;color:{TRIP_WARM};letter-spacing:3px;">
    <span leaf="">{label}</span>
  </p>
  <p style="margin:0;font-size:13px;color:{TRIP_MUTED};line-height:1.8;"><span leaf="">{note}</span></p>
  <section style="margin-top:12px;height:1px;background:linear-gradient(to right,{TRIP_LINE},rgba(232,226,214,0));">
    <span leaf=""><br></span></section>
</section>'''


def chapter_body(ch):
    """章节内容，trip / guide 两种版式共用。"""
    body = []
    for it in ch["items"]:
        t = it["t"]
        if t == "p":
            body.append(t_para(it["x"], it.get("mb", 20)))
        elif t == "verse":
            lines = "<br>".join(f'<span leaf="">{t_inline(x)}</span>' for x in it["lines"])
            body.append(f'<p style="margin:0 0 {it.get("mb", 22)}px;font-size:15px;'
                        f'line-height:2.05;color:{TRIP_BODY};">{lines}</p>')
        elif t == "pin":
            body.append(
                f'<p style="margin:0 0 7px;">'
                f'<span style="font-size:14px;margin-right:5px;">{it.get("icon","")}</span>'
                f'<span style="font-size:12.5px;font-weight:700;color:{TRIP_WARM};letter-spacing:1.5px;">'
                f'<span leaf="">{it.get("label","")}</span></span></p>'
                f'<p style="margin:0 0 22px;font-size:14.5px;font-weight:700;color:{TRIP_INK};'
                f'line-height:1.9;"><span leaf="">{t_inline(it["x"])}</span></p>')
        elif t == "big":
            body.append(t_big(it["x"]))
        elif t == "note":
            rows = []
            for r in it["rows"]:
                label, val = r[0], r[1]
                extra = (f'<span style="color:#B3AA98;font-size:11px;"> {r[2]}</span>') if len(r) > 2 else ""
                rows.append(
                    f'    <section style="display:flex;align-items:baseline;justify-content:space-between;'
                    f'gap:14px;padding:7px 0;border-bottom:1px solid rgba(232,226,214,0.75);">'
                    f'<span style="font-size:13px;color:{TRIP_MUTED};flex-shrink:0;"><span leaf="">{t_inline(label)}</span></span>'
                    f'<span style="font-size:13.5px;color:{TRIP_INK};text-align:right;line-height:1.6;">'
                    f'<span leaf="">{t_inline(val)}</span>{extra}</span></section>')
            body.append(f'''<section style="background:{TRIP_NOTE};border-radius:12px;padding:16px 18px 8px;margin:0 0 24px;">
  <p style="margin:0 0 6px;font-size:10.5px;font-weight:700;color:#AB946F;letter-spacing:2px;">
    <span leaf="">{it.get("title","顺手记")}</span>
  </p>
{chr(10).join(rows)}
</section>''')
        elif t == "table":
            head = "".join(
                f'<th style="padding:0 0 8px;text-align:left;font-size:11px;font-weight:700;'
                f'color:#B3AA98;letter-spacing:1px;border-bottom:1px solid {TRIP_LINE};">'
                f'<span leaf="">{inline(h)}</span></th>' for h in it["head"])
            rows = []
            for row in it["rows"]:
                cells = "".join(
                    f'<td style="padding:9px 10px 9px 0;border-bottom:1px solid rgba(232,226,214,0.75);'
                    f'font-size:13.5px;color:{TRIP_BODY};line-height:1.65;vertical-align:top;">'
                    f'<span leaf="">{t_inline(c)}</span></td>' for c in row)
                rows.append(f'      <tr>{cells}</tr>')
            body.append(f'''<section style="margin:12px 0 24px;overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;table-layout:fixed;">
    <colgroup><col style="width:38%;"><col></colgroup>
    <thead><tr>{head}</tr></thead>
    <tbody>
{chr(10).join(rows)}
    </tbody>
  </table>
</section>''')
        elif t == "ol":
            lis = []
            for x in it["items"]:
                lis.append(f'  <p style="margin:0 0 10px;font-size:15px;line-height:1.9;color:{TRIP_BODY};'
                           f'padding-left:16px;position:relative;">'
                           f'<span style="position:absolute;left:0;top:10px;width:5px;height:5px;'
                           f'background:#CFC6B4;border-radius:50%;"><span leaf=""><br></span></span>'
                           f'<span leaf="">{t_inline(x)}</span></p>')
            body.append('<section style="margin:0 0 24px;">\n' + "\n".join(lis) + "\n</section>")
        elif t == "tip":
            if it.get("kind") == "info":
                body.append(f'<section style="padding:14px 18px;background:{TRIP_NOTE};border-radius:10px;margin:0 0 24px;">'
                            f'<p style="margin:0;font-size:13px;color:{TRIP_BODY};line-height:1.85;">'
                            f'<span leaf="">{t_inline(it["x"])}</span></p></section>')
            else:
                body.append(f'''<section style="border-left:2px solid #E3C8A6;padding:2px 0 2px 14px;margin:0 0 24px;">
  <p style="margin:0 0 4px;font-size:12px;font-weight:700;color:{TRIP_WARM};letter-spacing:1px;">
    <span leaf="">{it.get("title","记一下")}</span></p>
  <p style="margin:0;font-size:13.5px;color:{TRIP_BODY};line-height:1.85;">
    <span leaf="">{t_inline(it["x"])}</span></p>
</section>''')
        elif t == "small":
            body.append(f'<p style="margin:0 0 10px;font-size:11.5px;color:#A29A8B;line-height:1.8;">'
                        f'<span leaf="">{t_inline(it["x"])}</span></p>')
        elif t == "steps":
            rows = []
            for s in it["items"]:
                rows.append(
                    f'  <section style="display:flex;gap:12px;align-items:flex-start;'
                    f'padding:10px 0;border-bottom:1px dashed #EDE7DA;">'
                    f'<span style="width:66px;flex-shrink:0;font-size:12px;font-weight:700;white-space:nowrap;'
                    f'color:{TRIP_ACCENT};padding-top:2px;letter-spacing:0.5px;"><span leaf="">{s.get("time","")}</span></span>'
                    f'<span style="flex:1;font-size:14px;line-height:1.7;color:{TRIP_BODY};">'
                    f'<span leaf="">{t_inline(s["what"])}</span></span>'
                    f'<span style="flex-shrink:0;font-size:11.5px;color:#B3AA98;padding-top:3px;">'
                    f'<span leaf="">{s.get("cost","")}</span></span></section>')
            body.append('<section style="margin:0 0 24px;">\n' + "\n".join(rows) + "\n</section>")
        elif t == "img":
            cap = it.get("cap", "")
            caphtml = (f'<p style="margin:9px 0 0;font-size:11.5px;color:{TRIP_MUTED};line-height:1.7;'
                       f'letter-spacing:0.3px;"><span leaf="">— {t_inline(cap)}</span></p>') if cap else ""
            body.append(f'''<section style="margin:0 0 26px;">
  <img src="{img_src(it["src"])}" style="width:100%;border-radius:6px;display:block;" alt="{it.get('alt','')}">
  {caphtml}
</section>''')
        elif t == "card":
            body.append(f'<section style="text-align:center;margin:0 0 26px;">'
                        f'<p style="margin:0 0 6px;font-size:12px;color:{TRIP_MUTED};"><span leaf="">{it.get("prefix","")}</span></p>'
                        f'<p style="margin:0;font-size:17px;font-weight:700;color:{TRIP_INK};{SERIF}">'
                        f'<span style="border-bottom:3px solid #F3DDBB;padding-bottom:3px;"><span leaf="">{it["x"]}</span></span></p>'
                        f'</section>')
    return chr(10).join(body)


def _ch_sub(ch):
    if not ch.get("sub"):
        return ""
    return (f'<p style="margin:7px 0 0;font-size:13px;color:{TRIP_MUTED};line-height:1.8;">'
            f'<span leaf="">{ch["sub"]}</span></p>')


def t_chapter(ch, first=False):
    """游记版章节头：时间 ─ 地点 + 一句现场。没有 01/02，没有英文小标。"""
    mt = 20 if first else 44
    segs = []
    if ch.get("time"):
        segs.append(f'<span style="color:{TRIP_ACCENT};font-weight:700;letter-spacing:1.5px;">'
                    f'<span leaf="">{ch["time"]}</span></span>')
    if ch.get("mark"):
        segs.append(f'<span style="font-size:11px;font-weight:700;color:#B3AA98;letter-spacing:2px;">'
                    f'<span leaf="">{ch["mark"]}</span></span>')
    time_html = ('<span style="display:inline-block;width:18px;height:1px;background:#D6CFC0;'
                 'vertical-align:middle;margin:0 9px;"><span leaf=""><br></span></span>').join(segs)
    time_line = (f'<p style="margin:0 0 4px;font-size:12px;">{time_html}</p>'
                 if time_html else "")
    return f'''<section style="margin:{mt}px 22px 0;">
  {time_line}
  <p style="margin:0;font-size:20px;font-weight:700;color:{TRIP_INK};line-height:1.45;{SERIF}">
    <span leaf="">{ch.get("place","")}</span>
  </p>
  {_ch_sub(ch)}
{chapter_body(ch)}
</section>'''


def g_chapter(ch, first=False):
    """轻快版章节头：📍 12:30 · 景山公园售票处。"""
    mt = 24 if first else 52
    icon = ch.get("icon", "📍")
    timebit = ""
    if ch.get("time"):
        timebit = (f'<span style="color:{TRIP_ACCENT};font-weight:700;letter-spacing:1px;">'
                   f'<span leaf="">{ch["time"]}</span></span>'
                   f'<span style="color:#D6CFC0;margin:0 7px;">·</span>')
    return f'''<section style="margin:{mt}px 22px 0;">
  <p style="margin:0;font-size:19px;font-weight:700;color:{TRIP_INK};line-height:1.55;{SERIF}"><span style="font-size:16px;margin-right:8px;vertical-align:-1px;">{icon}</span>{timebit}<span leaf="">{ch.get("place","")}</span></p>
  {_ch_sub(ch)}
  <section style="height:12px;"><span leaf=""><br></span></section>
{chapter_body(ch)}
</section>'''


def t_footer(sign):
    sign_html = ""
    if sign:
        sign_html = '<section style="margin:34px 22px 0;">' + "".join(t_para(s) for s in sign) + '</section>'
    return sign_html + f'''<section style="margin:48px 22px 30px;padding-top:26px;border-top:1px solid {TRIP_LINE};text-align:center;">
  <p style="margin:0 0 18px;font-size:13.5px;color:{TRIP_BODY};line-height:1.9;{SERIF}">
    <span leaf="">这条线存下来，出发那天照着走一遍就行。</span></p>
  <section style="display:flex;justify-content:center;gap:28px;">
    <span style="font-size:12px;color:{TRIP_MUTED};letter-spacing:1px;"><span leaf="">点赞</span></span>
    <span style="font-size:12px;color:{TRIP_MUTED};letter-spacing:1px;"><span leaf="">在看</span></span>
    <span style="font-size:12px;color:{TRIP_ACCENT};letter-spacing:1px;"><span leaf="">转发给要一起去的人</span></span>
  </section>
</section>'''


def build_trip(spec):
    c = spec["cover"]
    parts = [TRIP_WRAP, t_cover(c)]
    if spec.get("lead"):
        parts.append('<section style="margin:22px 22px 0;">' + t_para(spec["lead"]["x"]) + '</section>')
    parts.append(t_route(c.get("route") or spec.get("route") or []))
    prev_day = None
    for ch in spec["chapters"]:
        day = ch.get("day", "")
        if day and day != prev_day:
            parts.append(t_daydiv(day, ch.get("dayNote", "")))
            prev_day = day
        parts.append(t_chapter(ch))
    parts.append(t_footer(spec.get("sign")))
    parts.append("</section>")
    return "\n".join(parts) + "\n"


def g_route(items):
    """一行箭头路线，加粗，像攻略里的「怎么走」。"""
    if not items:
        return ""
    chain = " → ".join(f'<span style="white-space:nowrap;">{x}</span>' for x in items)
    return f'''<section style="margin:26px 22px 4px;">
  <p style="margin:0 0 8px;">
    <span style="font-size:14px;margin-right:5px;">📍</span>
    <span style="font-size:12.5px;font-weight:700;color:{TRIP_WARM};letter-spacing:1.5px;"><span leaf="">这一路怎么走</span></span>
  </p>
  <p style="margin:0;font-size:14.5px;font-weight:700;color:{TRIP_INK};line-height:1.95;"><span leaf="">{chain}</span></p>
</section>'''


def g_daydiv(label, note):
    return f'''<section style="margin:54px 22px 0;">
  <p style="margin:0 0 8px;font-size:13px;color:#D6CFC0;letter-spacing:3px;"><span leaf="">——</span></p>
  <p style="margin:0;font-size:12.5px;font-weight:700;color:{TRIP_WARM};letter-spacing:2.5px;"><span leaf="">{label}</span></p>
  <p style="margin:6px 0 0;font-size:13px;color:{TRIP_MUTED};line-height:1.8;"><span leaf="">{note}</span></p>
</section>'''


def build_guide(spec):
    """轻快版：短句一行一句 + emoji 锚点 + 箭头路线。
    参考「石龙游玩指南」那种公众号攻略的阅读节奏，但没有宣传腔。"""
    c = spec["cover"]
    parts = [TRIP_WRAP, t_cover(c)]
    if spec.get("lead"):
        lines = spec["lead"].get("lines") or [spec["lead"]["x"]]
        parts.append('<section style="margin:24px 22px 0;">'
                     '<p style="margin:0;font-size:15px;line-height:2.05;color:' + TRIP_BODY + ';">'
                     + "<br>".join(f'<span leaf="">{t_inline(x)}</span>' for x in lines)
                     + '</p></section>')
    parts.append(g_route(c.get("route") or spec.get("route") or []))
    prev_day = None
    for ch in spec["chapters"]:
        day = ch.get("day", "")
        if day and day != prev_day:
            parts.append(g_daydiv(day, ch.get("dayNote", "")))
            prev_day = day
        parts.append(g_chapter(ch))
    parts.append(t_footer(spec.get("sign")))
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
    style = spec.get("style")
    if style == "guide":
        html = build_guide(spec)
    elif style == "trip":
        html = build_trip(spec)
    else:
        style, html = "classic", build(spec)
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size} bytes) style={style} img-base={IMG_BASE}")


if __name__ == "__main__":
    main()
