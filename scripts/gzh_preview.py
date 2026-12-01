#!/usr/bin/env python3
"""把 article-gzh*.html 包成可直接打开的预览页（工具栏 + 复制 + 宽度切换）。

用法：
  python3 scripts/gzh_preview.py data/yt-digest/<slug>/article-gzh-trip.html
产出：同目录 <文件名>_预览.html，并打印路径。

宽度切换是给「手机阅读感」用的：公众号 95% 的读者在手机上，桌面宽度看版式
会失真（行长过长、图片过大）。
"""
import sys
from pathlib import Path

TPL = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · 公众号排版预览</title>
<style>
  *{{box-sizing:border-box;}}
  body{{margin:0;background:#e9e6df;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;-webkit-text-size-adjust:100%;}}
  .bar{{position:fixed;top:0;left:0;right:0;height:56px;background:#fff;box-shadow:0 1px 10px rgba(0,0,0,.08);display:flex;align-items:center;justify-content:space-between;gap:12px;padding:0 16px;z-index:99;}}
  .hint{{font-size:12.5px;color:#6b7280;line-height:1.4;}}
  .hint b{{color:#111827;}}
  .right{{display:flex;align-items:center;gap:8px;flex-shrink:0;}}
  .wbtn{{border:1px solid #e5e7eb;background:#fff;color:#6b7280;border-radius:8px;padding:7px 11px;font-size:12.5px;cursor:pointer;}}
  .wbtn.on{{background:#111827;border-color:#111827;color:#fff;}}
  .copy{{background:#059669;color:#fff;border:0;border-radius:9px;padding:9px 18px;font-size:13.5px;font-weight:700;cursor:pointer;box-shadow:0 3px 10px rgba(5,150,105,.28);white-space:nowrap;}}
  .copy:hover{{background:#047857;}}
  .toast{{position:fixed;top:68px;left:50%;transform:translateX(-50%);background:#111827;color:#fff;padding:11px 20px;border-radius:10px;font-size:14px;font-weight:600;opacity:0;pointer-events:none;transition:opacity .25s;z-index:100;box-shadow:0 6px 20px rgba(0,0,0,.25);max-width:88vw;text-align:center;}}
  .toast.show{{opacity:1;}}
  .stage{{margin:78px auto 64px;width:100%;max-width:720px;padding:0 10px;transition:max-width .18s;}}
  .stage.phone{{max-width:400px;}}
  #gzh-content{{background:#fff;box-shadow:0 6px 30px rgba(0,0,0,.10);border-radius:2px;overflow:hidden;}}
  @media(max-width:520px){{.hint{{display:none;}}.stage{{padding:0 6px;}}}}
</style>
</head>
<body>
<div class="bar">
  <span class="hint">左边切 <b>手机 / 宽屏</b> 看版式 · 右侧 <b>复制</b> 直接粘进公众号</span>
  <div class="right">
    <button class="wbtn on" id="wPhone" onclick="gzhWidth('phone')">手机</button>
    <button class="wbtn" id="wWide" onclick="gzhWidth('wide')">宽屏</button>
    <button class="copy" id="gzhCopyBtn" onclick="gzhCopy()">📋 复制到公众号</button>
  </div>
</div>
<div class="toast" id="gzhToast"></div>
<div class="stage phone" id="gzhStage">
  <div id="gzh-content">
{body}
  </div>
</div>
<script>
  function gzhWidth(m){{
    var s=document.getElementById('gzhStage');
    s.classList.toggle('phone', m==='phone');
    document.getElementById('wPhone').classList.toggle('on', m==='phone');
    document.getElementById('wWide').classList.toggle('on', m==='wide');
  }}
  function gzhShowToast(msg){{
    var t=document.getElementById('gzhToast');
    t.textContent=msg;t.classList.add('show');
    clearTimeout(t._timer);
    t._timer=setTimeout(function(){{t.classList.remove('show');}},2800);
  }}
  function gzhCopy(){{
    var el=document.getElementById('gzh-content');
    var range=document.createRange();
    range.selectNodeContents(el);
    var sel=window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
    var ok=false;
    try{{ok=document.execCommand('copy');}}catch(e){{ok=false;}}
    sel.removeAllRanges();
    var btn=document.getElementById('gzhCopyBtn');
    if(ok){{
      gzhShowToast('已复制，去公众号编辑器粘贴即可');
      var old=btn.textContent;btn.textContent='已复制';
      setTimeout(function(){{btn.textContent=old;}},2200);
    }}else{{
      gzhShowToast('自动复制失败，请手动全选（⌘/Ctrl+A）再复制');
    }}
  }}
</script>
</body>
</html>
"""


def main():
    src = Path(sys.argv[1])
    body = src.read_text(encoding="utf-8")
    out = src.with_name(src.stem + "_预览.html")
    out.write_text(TPL.format(title=src.stem, body=body), encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
