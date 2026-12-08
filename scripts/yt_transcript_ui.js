// 从 YouTube 网页版「转写文稿」面板抓字幕。
// 背景：yt-dlp 的 timedtext 端点现在经常返回 200 + 空内容（需要 pot），
// 但网页播放器自己的面板能正常渲染，且有登录态。
//
// 用法：
//   1) 写 data/yt-ui-params.json：{ "url": "...", "out": "data/yt-digest/<slug>/transcript-ui.json" }
//   2) ego-browser nodejs < scripts/yt_transcript_ui.js
// ego-browser 不继承 shell 环境变量，所以参数走文件。
const fs = await import("node:fs/promises");

// 优先读本轮专属参数文件：多任务并发时共享的 yt-ui-params.json 会被互相覆盖
const paramPath = "/Users/lee/WorkBuddy/hotspot-radar/data/yt-ui-params-round1.json";
let params;
try {
  params = JSON.parse(await fs.readFile(paramPath, "utf8"));
} catch {
  params = JSON.parse(await fs.readFile("/Users/lee/WorkBuddy/hotspot-radar/data/yt-ui-params.json", "utf8"));
}
const url = params.url;
const outPath = params.out || "/tmp/transcript-ui.json";

// 用自己的独立空间，避免和其他日更任务共用 p1 时互相把页面导航走
const SPACE = params.space || "视频拆解轮次";
const exist = (await listTaskSpaces()).find((s) => s.name === SPACE);
let task;
if (exist) {
  task = exist.ownership === "user" ? await claimTaskSpace(exist.id)
    : exist.ownership === "agentDelegatedToUser" ? await takeOverTaskSpace(exist.id)
    : await taskSpace(exist.id);
} else {
  task = await taskSpace(SPACE);
}
const pages = await task.pages();
const page = pages.find(p => p.label === "p1") || pages[0] || await task.newPage();

await page.goto(url, { waitUntil: "domcontentloaded", timeout: 2147483647 });
await page.waitForTimeout(4500);

// 元信息 + 展开描述
const meta = await page.evaluate(`(() => {
  const pr = window.ytInitialPlayerResponse || {};
  const vd = pr.videoDetails || {};
  const mf = pr.microformat?.playerMicroformatRenderer || {};
  return {
    id: vd.videoId, title: vd.title, channel: vd.author,
    duration: Number(vd.lengthSeconds) || null,
    viewCount: Number(vd.viewCount) || null,
    uploadDate: (mf.publishDate || mf.uploadDate || "").slice(0, 10).replace(/-/g, ""),
    description: (vd.shortDescription || "").slice(0, 4000),
    hasCaptions: !!pr.captions
  };
})()`);

await page.evaluate(`(() => { const ex = document.querySelector('#expand'); if (ex) ex.click(); return 1; })()`);
await page.waitForTimeout(1800);

const clicked = await page.evaluate(`(() => {
  const label = /^(转写文稿|轉寫文稿|Transcript)$/;
  const b = [...document.querySelectorAll('button')].find(x => label.test((x.innerText || '').trim()) || label.test((x.getAttribute('aria-label') || '').trim()));
  if (b) { b.click(); return true; }
  const old = document.querySelector('ytd-video-description-transcript-section-renderer button');
  if (old) { old.click(); return true; }
  return false;
})()`);

if (!clicked) {
  console.log(JSON.stringify({ ok: false, err: "no transcript button", meta }));
  process.exit(0);
}

// 等面板真的把分段渲染出来（首次点开可能还是空的，实测最长要十几秒）
let n = 0;
while (n === 0) {
  n = await page.evaluate(`(() => document.querySelectorAll('transcript-segment-view-model').length)()`);
  if (n === 0) await page.waitForTimeout(1000);
}
await page.waitForTimeout(1200);
console.log(JSON.stringify({ step: "panel", clicked, n, hasPanel: await page.evaluate(`(() => !!document.querySelector('#panels ytd-engagement-panel-section-list-renderer[target-id*="transcript"]'))()`) }));

// 滚到底，把懒加载的分段都逼出来
let stableRounds = 0;
let previousCount = -1;
while (stableRounds < 4) {
  const r = await page.evaluate(`(async () => {
    const panel = document.querySelector('#panels ytd-engagement-panel-section-list-renderer[target-id*="transcript"]');
    if (!panel) return { n: 0 };
    let sc = panel;
    const cands = Array.from(panel.querySelectorAll('*')).filter(e => e.scrollHeight > e.clientHeight + 80);
    if (cands.length) sc = cands.sort((a,b) => b.scrollHeight - a.scrollHeight)[0];
    const before = sc.scrollTop;
    sc.scrollTop = sc.scrollHeight;
    await new Promise(r => setTimeout(r, 500));
    return { n: panel.querySelectorAll('transcript-segment-view-model').length, moved: sc.scrollTop !== before };
  })()`);
  if (r.n === previousCount && !r.moved) stableRounds++;
  else stableRounds = 0;
  previousCount = r.n;
  n = r.n;
  await page.waitForTimeout(300);
}

const segs = await page.evaluate(`(() => {
  return Array.from(document.querySelectorAll('transcript-segment-view-model')).map(e => {
    const t = e.querySelector('.ytwTranscriptSegmentViewModelTimestamp');
    const x = e.querySelector('span.ytAttributedStringHost') || e.querySelector('span');
    return { t: t ? t.innerText.trim() : "", text: x ? x.innerText.trim() : "" };
  }).filter(s => s.t && s.text);
})()`);

console.log(JSON.stringify({ step: "extract", segs: segs.length, sample: segs.slice(0, 2), raw: await page.evaluate(`(() => { const e = document.querySelector('transcript-segment-view-model'); return e ? e.outerHTML.slice(0, 1200) : 'none'; })()`) }));
await fs.writeFile(outPath, JSON.stringify({ meta, segments: segs }, null, 1), "utf8");
console.log(JSON.stringify({ ok: true, n: segs.length, id: meta.id, title: (meta.title || "").slice(0, 50), dur: meta.duration, out: outPath }));
await task.finish({ keep: [] });
