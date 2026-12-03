# 广东周边亲子 · 出稿轮次作业书（2026-12-03 改为 8 篇/天，4 轮 × 2 篇）

工作目录 `/Users/lee/WorkBuddy/hotspot-radar`。必读 `data/yt-brief.md` 第十三节。

**本轮只做 2 篇。** 全天 8 篇由 4 轮累加（09:00 / 12:40 / 16:20 / 19:30），任何一轮挂掉只丢那 2 篇，
下一轮会按队列顺序接手（取号是「队首未拆」，不是固定编号，所以缺的会自动往前顶）。

## 选题范围（2026-12-03 扩宽，别只看「亲子乐园」）

关键词域：**广东 / 深圳 / 广州 / 珠海 / 佛山 / 东莞 / 惠州 / 清远 / 肇庆 / 中山 / 江门 / 韶关 / 河源 / 阳江 / 湛江，
叠加 亲子游 · 遛娃 · 周边游 · 两天一夜 · 一日游 · 周末 · 自驾 · 旅游 · 美食 · 景点 · 广场 · 商场 · 公园 · 乐园 ·
场馆 · 温泉 · 海边 · 露营 · 滑雪 · 冰雪 · 室内（下雨天）· 免费 · 门票 · 攻略**。

不限「必须有儿童设施」：只要**一个大人带一个孩子去，能落成一张时间表**就算。
滑雪/冰雪、商圈广场、免费公园、市内场馆、近郊自驾一日、两天一夜住店，都收。

仍要满足 brief §1 两条硬条件：①有具体约束（身高线 / 年龄分段 / 能否推车 / 是否预约 / 几点前入场 / 票价分档）；
②能落成时间表。**游记、纯 vlog、观点型（值不值/避雷）、活动招募页一律不进。**

## 步骤（两篇都要完整走一遍，一篇落盘再开下一篇）

1. **取号**：`python3 scripts/gd_claim.py --slot <轮次>-a` 拿第 1 篇，写完后 `--slot <轮次>-b` 拿第 2 篇。
   返回 `{"ok": false, "reason": "队列空了"}` 就只做已拿到的，报告里写「供给告急」，不要自己上网乱挑。
   本篇优先挑「固定票价、身高线清晰」的乐园/场馆/景点，白天官方页最好核。
2. **官方核价**：按 brief §7 写 `data/gd-family-facts/<slug>.json`（门票分档、身高/年龄免票线、开放时间、
   是否需预约、交通停车）。官网打不开就 WebSearch 找官方域名摘要；仍拿不到核心数字，用
   `python3 scripts/gd_claim.py --release <id>` 退回队列换下一条，**绝不估算硬写**。
3. **抽帧 + 选图**：`scripts/yt_grab_frames.js` 抽 12–16 个候选时间点。抽帧前先覆盖
   `/tmp/yt-frames-job-round<轮次><a|b>.json`，避免和别的任务抢同一个 job 文件；确认打印画质 ≥1600px。
   **筛到 6–9 张合格图**（classic 一篇 6 到 9 张，宁少勿滥）。所有来自视频的帧必须裁两道：
   底部烧制字幕条（一般 30–50px）、右上频道水印（右边缘 200–300px）。**裁完必须逐张看成品**：
   (a) 主体还认得出是什么，别裁成一条扁带（1100×370 这种 3:1 只留天花板和地板，不要）；
   (b) 画面主体必须和这一节要配的图注对得上——踩过的坑：把「潜水课程价目表」配成「休息大厅」、
   把「垃圾桶机器人 + 饮料柜」配成「电玩城」、把「两个真人躺着的按摩椅区」配成「休息区」。
   弃用：博主出镜 / 正脸 / 自拍 / 第一人称手持 / 画面里有手或手指 / 路人儿童正脸 / 带播放器 UI /
   顶部霓虹字幕残留。凑不满就少图，绝不用自制信息卡充数，也不要为凑数塞错题的图。
4. **站内版** `article.html`：0 结论与适合年龄 → 1 怎么去 → 2 票价与身高线 → 3 进场动线 → 4..N 玩什么 →
   避坑 → 一页速查。站内版保留时间戳与出处（内部溯源用）。同时写 `meta.json`
   （title/slug/region/series=gd-family/date/steps/images/factsCheckedAt），images 必须等于实际张数。
5. **公众号版**（一律走渲染器，不要手写内联样式）：写 `data/gzh-spec/<slug>.json`，结构照
   `data/gzh-spec/zhuhai-2d.json`。硬要求：
   - **不写 `style` 字段（缺省即 classic「摸鱼绿」）**。2026-12-01 13:50 用户否掉了游记 v4
     （横滑大图 + 双线金句横幅），§9 已标「已回滚，仅存档」，本篇不要写 style=trip、不要横滑、不要金句横幅。
   - 章节用 no（01/02…）+ cn + en，toc 只列主要几节
   - items 用 p / table / ol / pill / tip / img / card；行内标记 `**加粗**` `__下划线__` `==高亮==` `!!红字!!`
   - 图片一律全宽单图（img + src + cap + alt），不做横滑、不生成 -sq 方图；每节最多 2 张
   - 票价、身高线、班次用 table（不超过三列）；避坑用两列 table「坑 / 怎么避」
   - 结尾用 pill 或 card 做一页速查
   - 图注写读者能核的事实（几点、多少钱、尺寸），不写「视频里…」
   - 公众号版必须干净：不写时间码、不写「视频截帧」图注、不出现 视频/原片/截帧/字幕/博主/频道/YouTube/作者；
     `gzh_build.py` 会拦，被拦就改 spec 重跑，不许绕过
   - 必须写 `slug` 与 `coverPrompt: {subject, detail[], mood, palette}`，画面要是文章里真实写到过的地方与时段
   先 `python3 scripts/gzh_build.py data/gzh-spec/<slug>.json data/yt-digest/<slug>/article-gzh.html --local`
   看效果，用 390 宽截图检查：图是否全宽、图注与画面对不对得上、表格有没有挤成竖排；确认后
   **去掉 `--local` 重跑**生成对外成品（绝对地址，微信按 src 抓图，相对路径会碎图）。
   再 `python3 scripts/gzh_preview.py` 出预览页。最后跑
   `~/.workbuddy/skills/gzh-design/scripts/validate_gzh_html.py` 校验，ERROR 与半角标点 WARNING 必须清零。
   自检：标签配对、`<img` 数 = 绝对地址数、视频词 0。
6. **事实纪律**：删掉对内地读者无效的信息（AlipayHK、口岸接驳、港币报价、报销车费）；正文每个数字都要能在
   facts 文件里对上；查不到的写「以现场公告为准」。站内版可以写溯源，公众号版不写。
7. `python3 scripts/yt_build_index.py` 重建索引；`python3 scripts/yt_check_digest.py` 自检这两篇。
8. `python3 scripts/gd_claim.py --done <id> --slug <slug>` 标记完成（两篇各一次）。
9. **提交**：`git add` 只加这几类路径 —— 本篇目录 `data/yt-digest/<slug>`、`data/gzh-spec/<slug>.json`、
   `data/gd-family-facts/<slug>.json`、`data/gd-family-plan.json`、`data/gd-family-plan.md`、
   `data/yt-digest/index.json`、`data/yt-embed.js`。commit「广东亲子 <日期> 第N篇：<地点>」，然后 `git push`。
   **禁止 `git add -A`，禁止 `workbuddy_sites_deploy`（会覆盖 p001 应用）。**

## 时间纪律

单次上限 60 分钟。45 分钟时第 2 篇还没开始写，就只收口第 1 篇（落盘 + 索引 + commit + push），
报告写清第 2 篇没做、队列里是哪一条，下一轮接手。宁可交 1 篇完整的，不要 2 篇半成品。

中途挂掉（网络、抽帧失败）不要凑稿：保持 claim 不动（6 小时后自动作废），报告里写清卡在第几步、缺什么。
