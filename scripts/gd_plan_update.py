#!/usr/bin/env python3
"""广东亲子选题池：按「官方信息 + 少量截帧」路线重排状态（2026-11-30 定案）。

- 已拆：已有 article.html 的，补 slug。
- 待拆：官方能不能查到票价/身高/时间 + 画面能不能凑 6 张，两个都能就进队列（不看字幕了）。
- 观察：观点型、航拍型、区域合集，先留着当配图或备选。
- 放弃：观点/时效/美食为主，做不出「照着做」的步骤。

幂等：重复跑结果一致（队列顺序由 QUEUE 常量决定）。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "data/gd-family-plan.json"
MD = ROOT / "data/gd-family-plan.md"

# 已交付（目录名 = slug）
DONE = {
    "vb6mNHksk3k": "2026-11-30-gd-zhuhai-2d",
    "sLWh8NBWidg": "2026-11-30-gd-gz-chimelong-2d",
    "uC_uTbXwRkA": "2026-11-30-gd-sz-hotspring",
    "SYc6QeeAvXk": "2026-11-30-gd-foshan-octplus",
    "DR4A1DL7sZY": "2026-12-01-珠海-横琴-长隆海洋王国-飞船乐园",
    "4sTqFBw1Mek": "2026-12-01-深圳-福田-中心公园",
    "5DZH1RXd7gY": "2026-12-01-gd-foshan-yingxiang",
    "hNlyTPvT6tM": "2026-12-02-深圳-南山-深圳野生动物园-西丽",
    "KCoJ6e8q_KQ": "2026-12-02-佛山-禅城-祖庙-岭南天地",
    "BdO6hCRdjBM": "2026-12-02-广州-花都-融创热雪奇迹-室内滑雪场",
    "45vdc7rvfrg": "2026-12-03-深圳-福田-奈尔宝家庭中心-卓悦中心",
    "Stdx9WQaE9A": "2026-12-04-广州-番禺-沙湾-宝墨园",
    "CLmZjZeP0Yc": "2026-12-05-清远-英德-芸居度假酒店",
    "CGrMNy_2WQU": "2026-12-05-深圳-龙岗-龙岗儿童公园",
    "Vo3MH7LbSnc": "2026-12-05-广州-番禺-大学城-广东科学中心",
    "Z3R8VwcBjWU": "2026-12-03-深圳-福田-深圳少年宫-免费预约",
    "K_tM0Sm4lS4": "2026-12-03-深圳-宝安-前海冰雪世界-华发",
    "RkuvVC16hEQ": "2026-12-03-深圳-龙岗-红立方-科技馆-IDEA乐园",
    "APixmv5IBdM": "2026-12-03-深圳-龙华-观澜湖-卡鲁冰雪世界",
    "4JoNN_U6wHU": "2026-12-03-深圳-罗湖-深圳儿童公园-2026-08-重开",
    "bF1RByTK-fU": "2026-12-03-江门-开平-赤坎华侨古镇-立园",
    "fCMRGJbRqZI": "2026-12-04-中山-石岐-欢乐海岸-奇遇时光乐园",
    "R05G4HQO98o": "2026-12-04-深圳-光明-五星酒店-科技馆-马术",
    "GyK1PH78Kvg": "2026-12-04-珠海-情侣路-亚朵酒店",
    "Y3cyo2LMExs": "2026-12-04-广州-番禺-长隆四大乐园",
    "hmwC-Ow7uzY": "2026-12-04-广东-熹乐谷",
}

# 待拆队列：按「读者最想要 × 官方信息最全」排序。
# 一天 3 篇里至少 1 篇是 0 元/低价，亲子读者对免费最敏感。
QUEUE = [
    ("DR4A1DL7sZY", "官方票价齐（395/280，1.0 米免票），双乐园取舍是高频搜索"),
    ("4sTqFBw1Mek", "0 元遛娃，6 个玩乐区，官方公告能核"),
    ("SYc6QeeAvXk", "0 元入场机动乐园，顺德周末高频"),
    ("KCoJ6e8q_KQ", "佛山高铁一日，祖庙票价公开（20 元 / 半票 10 元 / 1.2 米免票，官网一次核清）；12-02 提到第 4 位：当天已发深圳野生动物园，按「一天三篇不同城市」换佛山"),
    ("GyK1PH78Kvg", "300 元住海边，价格型选题"),
    ("Y3cyo2LMExs", "四大乐园怎么选，广州亲子第一问"),
    ("hmwC-Ow7uzY", "温泉 + 水乐园，冬季旺季"),
    ("R05G4HQO98o", "光明两日：马术 + 科技馆，官方预约规则能核"),
    ("CLmZjZeP0Yc", "自驾清远，酒店官方价可核"),
    ("yonQuLaJPzU", "雨天备选，横琴室内乐园；12-05 16:40 提到双月湾之前：双月湾条是 36 分钟酒店开箱、无人像可控画面、酒店名与房价都没有官方口径，做不出「固定票价 + 身高线」"),
    ("KN6NWLAdLVw", "双月湾酒店集群，住哪个湾；12-05 后移：开箱型原片，酒店名/房价无口径，留给住宿类时段"),
    ("3aTRr-StOUg", "飞船酒店 + 新室内乐园，套票可核"),
    ("45vdc7rvfrg", "深圳奈尔宝：11-30 只落了字幕、没成稿，退回队列补写"),
    ("Crt-ZJZvUxs", "不出城两天一夜，酒店官方价能核（12-02、12-03 两次让位：客房是 OTA 动态价，没有固定票价表，不适合「固定票价 + 身高线」的早班篇；留给低价/住宿类时段）"),
]

WATCH = {
    "QtH3afXpG3Y": "观点型（珠海比深圳 chill），做不出步骤",
    "srfvNCW0Ymg": "航拍 + 酒店分布，只当配图素材，不单独出稿",
    "xuQtFWYSG3M": "五一乱相 hindsight，时效型观点",
    "Ail8v05BYCI": "一日三餐吃顺德，美食为主，亲子弱",
    "1kdYz6Wd9PA": "千古情/盈香「值不值」，观点成分高",
    "rmFbUzDyZ-U": "广州 5 天保姆级，亲子弱、篇幅过大",
    "nRXGYtZo_PU": "深圳 10 个景点，区域合集，容易写成清单",
    "7Iux8mUssY8": "巨型度假村宣传向，事实密度低",
    "lfJuVwmVlYk": "清晖园 + 牛乳街，吃为主",
    "9nOXDl3y9mA": "佛山高铁一日，与祖庙条重复",
}

DROP = {
    "Ail8v05BYCI": "与观察重复，合并到顺德条",
}


def main():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    q_order = {vid: i + 1 for i, (vid, _) in enumerate(QUEUE)}
    q_why = dict(QUEUE)

    for it in plan["items"]:
        vid = it["id"]
        if vid in DONE:
            it["status"] = "已拆"
            it["slug"] = DONE[vid]
            it.pop("queue", None)
            it.pop("claim", None)
        elif vid in q_order:
            it["status"] = "待拆"
            it["queue"] = q_order[vid]
            it["queueWhy"] = q_why[vid]
            it.pop("claim", None)
        elif vid in WATCH:
            it["status"] = "观察"
            it["watchWhy"] = WATCH[vid]
            it.pop("queue", None)
            it.pop("claim", None)
        else:
            # 补给任务新加的条目：保留它自己的状态，只有缺状态才降级观察
            if it.get("status") not in ("已拆", "待拆", "观察", "放弃"):
                it["status"] = "观察"
                it["watchWhy"] = "未定级，下次补给时重判"
            it.pop("claim", None)
            if it["status"] != "待拆":
                it.pop("queue", None)

    # 队列按 queue 排序，其余保持原序
    plan["items"].sort(key=lambda x: (x.get("queue") or 999, -1 * (x.get("score") or 0)))
    # 重排号：QUEUE 常量只管前 15 条的老顺序，补给轮新加的条目是 gd_add 按「当前最大号 +1」发的号，
    # 两者会撞（2026-12-04 出现两个 #6，gd_claim 取号结果不稳定）。这里统一压成 1..N，
    # 顺序仍由上面的排序决定，只是把空号与重号抹平。
    for n, it in enumerate([i for i in plan["items"] if i.get("status") == "待拆"], 1):
        it["queue"] = n

    counts = {"total": len(plan["items"])}
    for it in plan["items"]:
        counts[it["status"]] = counts.get(it["status"], 0) + 1
    plan["counts"] = counts
    plan["route"] = {
        "decidedAt": "2026-11-30",
        "primary": "官方信息（官网/官方公众号票价、身高线、开放时间、预约规则）+ 少量原片截帧补现场",
        "why": "字幕取不到不再是卡点：事实走官方、画面走截帧，两条路互不依赖",
        "backup": "B 站补位（可下音轨，本地 ASR 是可靠事实源），用于需要『现场才知道』的细节",
        "youtubeRule": "只当画面来源；要用它的口播事实，必须先跑 yt_transcript_ui.js 探到 ≥50 段",
        "daily": 8,
    }
    plan["fields"]["status"] = "已拆 / 待拆 / 观察 / 放弃"
    PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 人读版
    done = [i for i in plan["items"] if i["status"] == "已拆"]
    queue = sorted([i for i in plan["items"] if i["status"] == "待拆"], key=lambda x: x["queue"])
    watch = [i for i in plan["items"] if i["status"] == "观察"]

    L = []
    L.append("# 广东周边亲子 · 选题池（2026-11-30，路线定案）\n")
    L.append("> 数据真源 `data/gd-family-plan.json`，本文由 `scripts/gd_plan_update.py` 生成，别手改。")
    L.append("> 路线：**官方信息为主 + 少量原片截帧补现场**。字幕取不到不再是卡点，事实走官网，画面走截帧。")
    L.append(f"> 队列：已拆 {len(done)} / 待拆 {len(queue)} / 观察 {len(watch)}\n")

    L.append("## 一、已交付\n")
    L.append("| 地区 | 素材 | 形态 | 目录 |")
    L.append("|---|---|---|---|")
    for it in done:
        L.append(f"| {it['region']} | [{it['place']}]({it['url']}) | {it['form']} | `{it.get('slug','')}` |")

    L.append("\n## 二、待拆队列（按顺序取，一天 8 篇：09:00 / 12:40 / 16:20 / 19:30 四轮 × 2）\n")
    L.append("| # | 地区 | 素材 | 形态 | 可拆角度 | 为什么排这 |")
    L.append("|---|---|---|---|---|---|")
    for it in queue:
        L.append(f"| {it['queue']} | {it['region']} | [{it['place']}]({it['url']}) | {it['form']} | {it['angle']} | {it.get('queueWhy','')} |")

    L.append("\n## 三、观察（不出稿，备用）\n")
    L.append("| 地区 | 素材 | 不做的原因 |")
    L.append("|---|---|---|")
    for it in watch:
        L.append(f"| {it['region']} | [{it['place']}]({it['url']}) | {it.get('watchWhy','')} |")

    L.append("\n## 四、口径为什么改了\n")
    L.append("上一版把 22 条打成「待换片」，原因是网页转写面板取不到文字。问题是**把字幕当成了唯一事实源**。")
    L.append("票价、身高线、开放时间、预约规则本来就在官网和官方公众号上，比视频口播更权威；视频只需要提供「现场长什么样」的画面。")
    L.append("改成两条腿走路之后，字幕从「生死线」降成「加分项」：有字幕就用它补『视频里没说但现场才知道』的细节，没有就写「视频没说，需现场确认」。\n")
    MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps(counts, ensure_ascii=False))


if __name__ == "__main__":
    main()
