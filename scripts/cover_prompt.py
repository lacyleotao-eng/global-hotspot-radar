#!/usr/bin/env python3
"""把「这张封面该拍什么」装配成可直接粘贴的封面提示词。

为什么不在前端拼：前端只有标题，不知道画面里该有缆车、沙滩还是汤池。
所以画面描述写在 spec 的 coverPrompt 里（写稿时定），这里只负责套模板。

模板里有两件事是硬要求，任何文章都不能省：
  1. 2.35:1 超宽横图 —— 公众号封面与列表展示用的就是这个比例；
  2. 正中 1:1 安全区 —— 转发卡片会从 2.35:1 里裁一块正方形，
     所以主体必须完整落在中间这块方形里，左右各约 28% 是可以整块丢掉的延伸环境。

用法：
  python3 scripts/cover_prompt.py data/gzh-spec/zhuhai-2d.json   # 打印一篇
  python3 scripts/cover_prompt.py --all                          # 打印全部（校对用）
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_DIR = ROOT / "data" / "gzh-spec"

HEAD = "一张 2.35:1 的超宽横版实拍摄影图，作为微信公众号文章封面。"
COMPOSE = """构图（这条最重要，请照着来）：
画面正中是一个 1:1 的正方形安全区，上下顶满整图高度，左右各约 28% 的部分在转发卡片里会被整块裁掉。
所以主体要完整落在正中这块方形里，在方形内占高度的 60%–80%，上方留一点天空或留白，不要顶到画面上下边缘。
左右两侧只放「整块裁掉也不影响理解」的延伸环境：海面、天空、树影、路面、灯光。边缘不放关键物体、不放文字、不放人物正脸。
横向要有前景—中景—远景的纵深，不要平铺，不要左右对称摆拍。"""
BAN = """不要：任何文字、标题、字母、数字、水印、logo、边框、拼贴、多图拼接、信息图表、示意图、插画、3D 渲染、卡通感；
不要清晰可辨的人物正脸、游客特写、自拍、手持物品入镜；
不要过饱和、滤镜感、HDR 假亮、夜间霓虹堆叠。"""
TAIL = "输出：横向 2.35:1（建议 2350×1000 像素）。如果工具只能选固定比例，选最接近的超宽比例（21:9），构图按上面同一套来。"


def build_prompt(cp):
    """coverPrompt -> 一段可直接粘贴的中文提示词。缺字段就跳过那一行，不留空壳。"""
    if not cp:
        return ""
    subject = (cp.get("subject") or "").strip().rstrip("。")
    details = [d.strip().rstrip("。") for d in (cp.get("detail") or []) if d.strip()]
    mood = (cp.get("mood") or "").strip().rstrip("。")
    palette = (cp.get("palette") or "").strip().rstrip("。")

    lines = [HEAD, ""]
    if subject:
        lines.append(f"主体：{subject}。")
    if details:
        lines.append("画面细节：" + "；".join(details) + "。")
    if mood:
        lines.append(f"光线与气氛：{mood}。")
    if palette:
        lines.append(f"主色调：{palette}。")
    lines += ["", COMPOSE, "", BAN, "", TAIL]
    return "\n".join(lines)


def load(spec_path):
    spec = json.loads(Path(spec_path).read_text("utf-8"))
    return build_prompt(spec.get("coverPrompt"))


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    if args[0] == "--all":
        for p in sorted(SPEC_DIR.glob("*.json")):
            prompt = load(p)
            print(f"===== {p.stem} {'（缺 coverPrompt）' if not prompt else ''}")
            if prompt:
                print(prompt + "\n")
        return 0
    print(load(args[0]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
