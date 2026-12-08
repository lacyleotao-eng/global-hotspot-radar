#!/usr/bin/env node
// 从 YouTube 播放器里抽帧（不下载视频）。
// 为什么这么干：2026-11 起 YouTube 对无 PO token 的客户端只返回 storyboard（320x180），
// 视频流格式全部不可用（yt-dlp 报 Requested format is not available）。浏览器里播放正常，
// 所以用播放器当前帧 canvas 导出，直接拿 1920x1080。
//
// 用法：
//   1) 写任务文件 /tmp/yt-frames-job.json：
//      { "url": "...", "outDir": "/tmp/xxx/frames", "times": [120, 300] }
//   2) ego-browser nodejs < scripts/yt_grab_frames.js
// 输出：outDir/t<秒>.png，并打印每帧实际落点、尺寸与字节数。
//
// 注意：seek 必须配合短播放，纯 paused 状态 seek 经常不落帧（会静默停在 0 秒）。

const fs = await import("node:fs/promises");

// 多轮出稿并发时共享的 /tmp/yt-frames-job.json 会被别的任务覆盖，本轮优先读专属文件
const JOB_PATH = "/tmp/yt-frames-job-round1.json";
let job;
try {
  job = JSON.parse(await fs.readFile(JOB_PATH, "utf8"));
} catch (e) {
  try {
    job = JSON.parse(await fs.readFile("/tmp/yt-frames-job.json", "utf8"));
  } catch (e2) {
    job = {
    url: "https://www.youtube.com/watch?v=rEH7BZK-Rt4",
    outDir: "/tmp/yt-shamian/frames",
    times: [138, 421, 470, 1378]
    };
  }
}
const URL_ = job.url;
const OUT_DIR = job.outDir;
const TIMES = job.times;
const SPACE = job.space || "YouTube 拆解";

await fs.mkdir(OUT_DIR, { recursive: true });

async function getSpace() {
  let entries = [];
  try { entries = await listTaskSpaces(); } catch (e) {}
  const found = entries.find((s) => s.name === SPACE);
  if (!found) return await taskSpace(SPACE, { profileId: "Default" });
  if (found.ownership === "user") return await claimTaskSpace(found.id);
  if (found.ownership === "agentDelegatedToUser") return await takeOverTaskSpace(found.id);
  return await taskSpace(found.id);
}

const task = await getSpace();
const pages = await task.pages();
const tabs = await task.tabs();
const page = pages[0] || (tabs.length ? await task.adopt(tabs[0].page) : await task.newPage());

const vid = (URL_.match(/[?&]v=([\w-]{6,})/) || [])[1] || "";
const cur = (await page.url()) || "";
if (!vid || cur.indexOf("v=" + vid) < 0) {
  await page.goto(URL_, { waitUntil: "domcontentloaded", timeout: 2147483647 });
}
await page.waitForSelector("video", { state: "visible", timeout: 2147483647 });

// 强制 1080p：播放器按窗口自适应，ego 视口小的时候只给 480p，截出来放大就糊。
await page.evaluate(() => {
  const p = document.querySelector("#movie_player");
  try {
    if (p && p.setPlaybackQualityRange) p.setPlaybackQualityRange("hd1080", "hd1080");
    if (p && p.setPlaybackQuality) p.setPlaybackQuality("hd1080");
  } catch (e) {}
});
let vw = 0;
while (vw < 1600) {
  vw = await page.evaluate(() => {
    const v = document.querySelector("video");
    return v ? v.videoWidth : 0;
  });
  if (vw < 1600) await page.waitForTimeout(600);
}
if (vw < 1200) console.log(`[warn] 画质只有 ${vw}px，截帧会糊`);
// 片头广告：广告播放时 seek 会落成广告帧，先等广告播完（可跳过就点跳过）再抽。
async function adShowingAndSkip() {
  return await page.evaluate(() => {
    const p = document.querySelector(".html5-video-player");
    const showing = !!(p && p.classList.contains("ad-showing"));
    const skip = document.querySelector(".ytp-skip-ad-button, .ytp-ad-skip-button, .ytp-ad-skip-button-modern");
    if (showing && skip) skip.click();
    return showing;
  }).catch(() => false);
}
while (await adShowingAndSkip()) await page.waitForTimeout(1000);
await page.waitForTimeout(2000);
await page.evaluate(() => {
  const v = document.querySelector("video");
  if (v) { v.pause(); v.muted = true; }
  return true;
});

const out = [];
for (const t of TIMES) {
  // 每次 page.evaluate 只做短操作，避免浏览器执行器的单次 15 秒上限；
  // 若播放器没有接受 seek，依据当前播放状态重新发起，不设总时限或重试次数。
  let info = null;
  let issueSeekAfter = 0;
  while (true) {
    const state = await page.evaluate((sec) => {
      const v = document.querySelector("video");
      const p = document.querySelector(".html5-video-player");
      const ad = !!(p && p.classList.contains("ad-showing"));
      const skip = document.querySelector(".ytp-skip-ad-button, .ytp-ad-skip-button, .ytp-ad-skip-button-modern");
      if (ad && skip) skip.click();
      return v ? { ad, time: v.currentTime, ready: v.readyState, seeking: v.seeking,
        width: v.videoWidth, height: v.videoHeight } : { ad, missing: true };
    });
    if (state.missing) { info = { ok: false, err: "no video" }; break; }
    if (state.ad) {
      await page.waitForTimeout(1000);
      continue;
    }
    const atTarget = Math.abs(state.time - t) <= 2.5;
    if (atTarget && state.width >= 1200 && !state.seeking && state.ready >= 2) {
      await page.evaluate(() => {
        const v = document.querySelector("video");
        if (v) v.pause();
      });
      await page.waitForTimeout(260);
      info = await page.evaluate((sec) => {
        const v = document.querySelector("video");
        if (!v) return { ok: false, err: "no video" };
        try {
          const c = document.createElement("canvas");
          c.width = v.videoWidth; c.height = v.videoHeight;
          c.getContext("2d").drawImage(v, 0, 0, c.width, c.height);
          const data = c.toDataURL("image/png").split(",")[1] || "";
          return { ok: data.length > 1000, w: c.width, h: c.height, data,
            got: +v.currentTime.toFixed(2), err: data ? "" : "empty video frame" };
        } catch (e) {
          return { ok: false, err: String(e) };
        }
      }, t);
      if (info.ok) break;
      await page.waitForTimeout(500);
    }
    if (!state.seeking && (!atTarget || state.width < 1200 || state.ready < 2)
        && Date.now() >= issueSeekAfter) {
      await page.evaluate((sec) => {
        const v = document.querySelector("video");
        if (v) {
          v.muted = true;
          v.pause();
          v.currentTime = sec;
          v.play().catch(() => {});
        }
      }, t);
      issueSeekAfter = Date.now() + 1500;
    }
    await page.waitForTimeout(250);
  }

  if (!info || !info.ok) { out.push({ want: t, ok: false, err: info?.err || "frame capture failed" }); continue; }
  const buf = Buffer.from(info.data, "base64");
  const path = `${OUT_DIR}/t${String(t).padStart(4, "0")}.png`;
  await fs.writeFile(path, buf);
  out.push({ want: t, got: info.got, w: info.w, h: info.h, kb: Math.round(buf.length / 1024), path });
  console.log(`[frame] ${t}s → ${info.got}s｜${info.w}x${info.h}｜${Math.round(buf.length / 1024)}KB`);
}

console.log(JSON.stringify(out, null, 1));
await task.finish({ keep: "all" });
