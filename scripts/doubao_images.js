#!/usr/bin/env node
// 用 ego 浏览器驱动豆包 Seedream 生成配图并下载到本地。
// 由定时任务通过 `ego-browser nodejs < scripts/doubao_images.js` 调用；需本机已登录豆包（Default profile）。
//
// 输入 data/image-jobs.json（两种写法都支持）：
//   单个：  {"jobs":[{"name":"slug","prompt":"...","out":"assets/images/xxx.jpeg"}]}
//   批量：  {"jobs":[{"name":"slug","prompt":"...","prefix":"assets/images/xxx","count":4}]}
//           → 一次生成的多张变体依次存成 xxx-1.jpeg / xxx-2.jpeg …
// 输出：覆盖 data/image-jobs.json 为 {"results":[...]}，逐张记录 out / url / bytes / ok / error。
//
// 2026-11-23 修复：豆包改版后生成图不在 img 的 src/href 上，而是挂在任意元素的属性里，
// 旧版只扫 src/href 会 120 秒空等。现在遍历全部属性 + 背景图，并按 hash 去重。
// 另外「图像生成」模式不再靠 Seedream 字样判断（首页已不显示），改为点按钮 + 抓到图为准。

const fs = await import("node:fs/promises");
const ROOT = "/Users/lee/WorkBuddy/hotspot-radar";
const JOBS = ROOT + "/data/image-jobs.json";
const SPACE = "豆包配图自动化";
const GEN_TIMEOUT = 180000; // 单轮生成最长等待
const MIN_BYTES = 30000;    // 小于这个数当失败，不写文件

async function getSpace() {
  let entries = [];
  try { entries = await listTaskSpaces(); } catch (e) {}
  const entry = entries.find((s) => s.name === SPACE);
  if (!entry) return await taskSpace(SPACE, { profileId: "Default" });
  if (entry.ownership === "user") return await claimTaskSpace(entry.id);
  if (entry.ownership === "agentDelegatedToUser") return await takeOverTaskSpace(entry.id);
  return await taskSpace(entry.id);
}

// 抓页面里所有 rc_gen_image 直链（含原图模板）。按 hash 去重，避免同一张图多个 CDN 前缀算多张。
async function grabGenUrls(page) {
  return await page.evaluate(() => {
    const map = new Map();
    const push = (v) => {
      if (!v || !v.includes("rc_gen_image")) return;
      // Doubao sometimes exposes the byteimg path without its host. Resolve
      // that form against the image CDN so Node fetch() can download it.
      const url = /^https?:\/\//i.test(v)
        ? v
        : v.startsWith("//")
          ? "https:" + v
          : "https://p5-flow-imagex-sign.byteimg.com/" + v.replace(/^\/+/, "");
      // 只要原图，不要头像/图标类
      if (/\/rc\/icon\//.test(url)) return;
      const m = url.match(/rc_gen_image\/([0-9a-f]{16,})/);
      if (!m) return;
      const key = m[1];
      // 同一 hash 优先保留分辨率更高的模板（cgen 前缀）或首个
      if (!map.has(key) || /cgen/.test(url)) map.set(key, url);
    };
    document.querySelectorAll("*").forEach((e) => {
      for (const a of Array.from(e.attributes || [])) push(a.value);
      const bg = getComputedStyle(e).backgroundImage;
      if (bg && bg.includes("rc_gen_image")) {
        const m = bg.match(/url\(["']?([^"')]+)/);
        if (m) push(m[1]);
      }
    });
    return Array.from(map.values());
  });
}

const raw = JSON.parse(await fs.readFile(JOBS, "utf-8"));
const jobs = Array.isArray(raw) ? raw : (raw.jobs || []);
const results = [];

// 下载：byteimg 签名链接必须带 Referer
async function download(url, outPath) {
  const resp = await fetch(url, {
    headers: { Referer: "https://www.doubao.com/", "User-Agent": "Mozilla/5.0" },
  });
  const buf = Buffer.from(await resp.arrayBuffer());
  if (buf.length < MIN_BYTES) throw new Error("下载图片过小(" + buf.length + "B)");
  const abs = ROOT + "/" + String(outPath).replace(/^\/+/, "");
  await fs.mkdir(abs.substring(0, abs.lastIndexOf("/")), { recursive: true });
  await fs.writeFile(abs, buf);
  return buf.length;
}

try {
  const task = await getSpace();
  let page = (await task.pages())[0] || await task.newPage();

  async function preparePage(target) {
    await target.goto("https://www.doubao.com/chat/create-image", { waitUntil: "domcontentloaded", timeout: 45000 });
    await target.waitForTimeout(12000); // 2026-12-05：冷启动更慢，9 秒仍会误判「无输入框 / 无模式按钮」

    // 专页用「图像 / 视频」标签选择任务；确认图像标签已选中后才提交提示词。
    let hasEditor = false;
    let imageModeOn = false;
    for (let attempt = 0; attempt < 12 && !(hasEditor && imageModeOn); attempt++) {
      hasEditor = await target.evaluate(() => !!document.querySelector('[contenteditable="true"]'));
      imageModeOn = await target.evaluate(() =>
        Array.from(document.querySelectorAll('[role="tab"]')).some((tab) =>
          tab.textContent.trim() === "图像" && tab.getAttribute("aria-selected") === "true")
      );
      if (!imageModeOn) {
        const hasImageTab = await target.evaluate(() =>
          Array.from(document.querySelectorAll('[role="tab"]')).some((tab) => tab.textContent.trim() === "图像")
        );
        if (hasImageTab) {
          await target.click('loc=role:tab[name="图像"]');
          imageModeOn = true;
        }
      }
      if (!(hasEditor && imageModeOn)) await target.waitForTimeout(1500);
    }
    if (!hasEditor) throw new Error("豆包图像创作页无输入框，可能未登录或页面结构变化");
    if (!imageModeOn) throw new Error("豆包图像创作页无法确认「图像」模式");
    console.log("[mode] 图像创作专页已确认", target.label);
    return target;
  }

  async function ensurePage() {
    const pages = await task.pages();
    const current = pages.find((p) => p.label === page.label);
    if (current) return current;
    console.log("[recover] 任务空间页面已关闭，在原任务空间重开");
    page = await task.newPage();
    return await preparePage(page);
  }

  page = await preparePage(page);

  for (const job of jobs) {
    const count = Math.max(1, Math.min(4, job.count || 1));
    const rec = { name: job.name, prompt: job.prompt, outs: [], urls: [], ok: false, error: null };
    try {
      page = await ensurePage();
      const before = await grabGenUrls(page);
      await page.fill('[contenteditable="true"]', job.prompt);
      await page.press('[contenteditable="true"]', "Enter");

      const deadline = Date.now() + GEN_TIMEOUT;
      let fresh = [];
      while (Date.now() < deadline) {
        await page.waitForTimeout(3000);
        const now = await grabGenUrls(page);
        fresh = now.filter((u) => !before.includes(u));
        if (fresh.length >= count) break;
      }
      if (!fresh.length) throw new Error(Math.round(GEN_TIMEOUT / 1000) + " 秒内没抓到新生成图");

      const picked = fresh.slice(0, count);
      // 同一个 slug 补图时前缀相同，从 -1 重新编号会把上一轮的图覆盖掉（图是新的，旧的没了）。
      // 这里先扫一遍已有文件，接着最大序号往后排，保证补图是"加"而不是"盖"。
      let startIdx = 0;
      if (job.prefix && !(job.out && count === 1)) {
        try {
          const dir = job.prefix.slice(0, job.prefix.lastIndexOf("/"));
          const base = job.prefix.slice(job.prefix.lastIndexOf("/") + 1);
          const ents = await fs.readdir(ROOT + "/" + dir);
          for (const f of ents) {
            const m = f.match(new RegExp("^" + base.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "-(\\d+)\\.jpe?g$", "i"));
            if (m) startIdx = Math.max(startIdx, parseInt(m[1], 10));
          }
        } catch (e) {}
      }
      for (let i = 0; i < picked.length; i++) {
        const out = job.out && count === 1
          ? job.out
          : (job.prefix || "assets/images/gen") + "-" + (startIdx + i + 1) + ".jpeg";
        const bytes = await download(picked[i], out);
        rec.outs.push(out);
        rec.urls.push(picked[i]);
        rec.bytes = rec.bytes || [];
        rec.bytes.push(bytes);
        console.log("[ok]", job.name, "#" + (i + 1), bytes + "B", "->", out);
      }
      rec.ok = true;
    } catch (e) {
      rec.error = String((e && e.message) || e);
      console.log("[fail]", job.name, rec.error);
    }
    results.push(rec);
    try { await page.waitForTimeout(2000); } catch (e) {}
  }

  // Reuse this same TaskSpace across image batches; keep its managed page
  // available for the next run. The caller closes it after all batches finish.
  try { await task.finish({ keep: [page.label] }); } catch (e) {
    console.log("[warn] 无法保留最后一页：", String((e && e.message) || e));
  }
} catch (e) {
  const msg = String((e && e.message) || e);
  console.log("[fatal]", msg);
  for (let i = results.length; i < jobs.length; i++) {
    const j = jobs[i];
    results.push({ name: j.name, prompt: j.prompt, outs: [], urls: [], ok: false, error: "fatal: " + msg });
  }
}

await fs.writeFile(JOBS, JSON.stringify({ results }, null, 2));

// 产出一份映射表，后续 rebind_images.py 据此把图绑到稿件上（不用人肉记文件名）
const map = {};
for (const rec of results) {
  for (let i = 0; i < (rec.outs || []).length; i++) {
    const key = rec.name;
    (map[key] = map[key] || []).push({ src: rec.outs[i], prompt: rec.prompt, bytes: (rec.bytes || [])[i] || 0 });
  }
}
const MAP = ROOT + "/data/image-map.json";
let old = {};
try { old = JSON.parse(await fs.readFile(MAP, "utf-8")).items || {}; } catch (e) {}
// 同一个 slug 可能分几轮出图（补图），旧版直接 Object.assign 会让后一轮把前一轮整条覆盖掉，
// 表现是"明明生成了 4 张，rebind 只认 1 张"。这里按 src 去重合并，保留历史图。
for (const key of Object.keys(map)) {
  const prev = old[key] || [];
  const seen = new Set();
  const merged = [];
  for (const it of [...prev, ...map[key]]) {
    if (seen.has(it.src)) continue;
    seen.add(it.src);
    merged.push(it);
  }
  merged.sort((a, b) => String(a.src).localeCompare(String(b.src), "en", { numeric: true }));
  old[key] = merged;
}
await fs.writeFile(MAP, JSON.stringify({
  updatedAt: new Date().toISOString(),
  items: old,
}, null, 2));

const okCount = results.filter((r) => r.ok).length;
const imgCount = results.reduce((n, r) => n + (r.outs || []).length, 0);
console.log("[done] 任务成功", okCount, "/", results.length, "，共下载", imgCount, "张");
if (okCount < results.length) {
  console.log("[warn] 失败任务：", results.filter((r) => !r.ok).map((r) => r.name + "(" + (r.error || "") + ")").join("；"));
}
