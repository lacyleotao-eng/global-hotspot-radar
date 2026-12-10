# AutoClip

autoclip
Public
Watch
72
 (72)
Fork3k
 (3k)
Star23.6k
 (23.6k)
main
38 Branches
47 Tags
t
T
Add file
Add file
Code
Latest commit
zhouxiaoka
fix: v1.7.3 Wave 3 T+6h findings (capabilities 500 guard, telemetry b…
dff692f
 · 
History
1,891 Commits
Folders and files
Name	Last commit message	Last commit date

.agents/plugins
	
feat: add agent skills plugin marketplace (#725)
	

.claude-plugin
	
feat(mcp,skills): turnkey Agent ecosystem (list_recordings, OBS gamin…
	

.codex-plugin
	
feat(mcp,skills): turnkey Agent ecosystem (list_recordings, OBS gamin…
	

.cursor/rules
	
feat(mcp,skills): turnkey Agent ecosystem (list_recordings, OBS gamin…
	

.github
	
refactor(slim-w15): shard CI backend tests 4-way, eliminate redline r…
	

backend
	
fix: v1.7.3 Wave 3 T+6h findings (capabilities 500 guard, telemetry b…
	

docker
	
refactor(studio): unify single-kernel Docker & durable multi-task que…
	

docs
	
fix: v1.7.3 Wave 3 T+6h findings (capabilities 500 guard, telemetry b…
	

frontend
	
fix: v1.7.3 Wave 3 T+6h findings (capabilities 500 guard, telemetry b…
	

mcpb
	
chore(release): prepare v1.7.2 candidate
	

prompt
	
feat(clip): introduce Editorial Clip Engine v2 (discourse index, quot…
	

requirements
	
chore: organize repository root into clean single-screen layout (#691)
	

scripts
	
refactor(slim-w17): split quick-output.css, modularize useModelSettin…
	

services/diagnostics-api
	
fix(diagnostics-api): add D1 indexes and remove N+1 sweep scans (#661)
	

skills
	
feat(mcp,skills): turnkey Agent ecosystem (list_recordings, OBS gamin…
	

src-tauri
	
chore(release): prepare v1.7.2 candidate
	

templates-catalog
	
refactor(slim-w3): prune dead frontend CSS/API wrappers, consolidate …
	

.coderabbit.yaml
	
chore(ci): add noise-reducing .coderabbit.yaml (chill profile, skip d…
	

.dockerignore
	
refactor: 整理旧运维入口与过时仓库文档 (#245)
	

.gitattributes
	
v1.2.1 hotfix: make the Docker / local-script paths complete a full r…
	

.gitignore
	
feat(mcp,skills): turnkey Agent ecosystem (list_recordings, OBS gamin…
	

.mcp.json
	
feat: add agent skills plugin marketplace (#725)
	

.taurignore
	
fix: desktop client, CI fixes, and backend (#61)
	

AGENTS.md
	
chore: organize repository root into clean single-screen layout (#691)
	

CHANGELOG.md
	
chore(release): prepare v1.7.2 candidate
	

CLAUDE.md
	
chore(docs): remove internal ops, business, and audit docs from publi…
	

CODE_SIGNING.md
	
docs(growth): upgrade README hero CTA, sponsors bar, CODE_SIGNING, TR…
	

CODE_SIGNING_POLICY.md
	
docs: add SignPath Foundation CODE_SIGNING_POLICY.md (#718)
	

CONTRIBUTING.en.md
	
chore(docs): remove internal ops, business, and audit docs from publi…
	

CONTRIBUTING.md
	
chore(docs): remove internal ops, business, and audit docs from publi…
	

Dockerfile
	
refactor(studio): unify single-kernel Docker & durable multi-task que…
	

LICENSE
	
feat: 添加视频标题编辑功能和Docker支持
	

MANIFEST.in
	
fix(1.5.7 E6): packaged backend Sentry init fails on missing event_ca…
	

README.md
	
docs(readme): add open-source infrastructure supporters and remove Ba…
	

SECURITY.md
	
docs(security): fix broken relative paths to DOCKER.md and STARTUP_GU…
	

TRANSLATING.md
	
docs(growth): upgrade README hero CTA, sponsors bar, CODE_SIGNING, TR…
	

docker-compose.yml
	
refactor(studio): unify single-kernel Docker & durable multi-task que…
	

env.example
	
refactor(studio): unify single-kernel Docker & durable multi-task que…
	

pyproject.toml
	
chore(release): prepare v1.7.2 candidate
	

requirements.txt
	
refactor(studio): unify single-kernel Docker & durable multi-task que…
	

server.json
	
chore(release): prepare v1.7.2 candidate
	

setup.py
	
fix(1.5.7 E6): packaged backend Sentry init fails on missing event_ca…
	
Repository files navigation
README
Contributing
MIT license
Security
AutoClip
Turn any video, link, or live stream into ready-to-post clips.

The open-source OpusClip alternative — local-first AI clipping for podcasts, interviews, and gaming streams with smart reframing, captions, covers, titles, and built-in MCP for AI agents. Zero subscriptions, no paywall.

        

   

Website  ·  Docs  ·  AI Style Cloner (New)  ·  Template Gallery (36)  ·  Download  ·  Live Replays (v1.6)  ·  Showcase  ·  Quick Start  ·  Docs  ·  Issues

English · 简体中文 · 繁體中文 · 日本語 · 한국어 · Español · Português · Русский · Français · Bahasa Indonesia · Türkçe · Tiếng Việt · Deutsch · Italiano · Polski · ไทย · Nederlands · Українська · हिन्दी · العربية

⭐ Free, MIT-licensed, zero subscriptions — everything cuts and renders on your machine. Star the repo if you find it useful!

🤝 Sponsor / Partner with AutoClip
Put your AI API or creator tool in front of AutoClip users worldwide (cloud dynamic provider listing supported, zero client release needed) · christine_zhouye@163.com
Overview

Drop in a link, local video, or live stream replay — AutoClip finds the best moments, tracks the speaker, burns in captions, generates covers, and exports ready-to-post clips for TikTok, Shorts, Reels, YouTube, Douyin, Xiaohongshu, and Bilibili.

Local-first by design: cutting and rendering run directly on your computer with no upload queues and no monthly fee. Bring your own API key or run 100% offline with Ollama / LM Studio + Whisper / SenseVoice.

Home → 6 Live Replay sources → OBS WebSocket setup → Twitch import → Finished clip with captions & one-click publish.

What's New in v1.6
Feature	Details
✦ AI Style Cloner (v1.6)	Clone once, Clip forever — drop any viral Short/Reel reference clip into the app to extract its typography, palette, motion, and 3D depth into a reusable .zip template pack in ~60s. Preview on your own footage, tweak brand colors/scale live, save your Brand Kit, and share .zip packs in one click. Explore AI Style Cloner →
36-Template Studio & GSAP Motion	5 built-in + 31 hot-updatable viral templates (including 14 Brand-Variable flagships, 5 local ONNX 3-layer 3D depth templates where giant typography passes behind the speaker at 119 FPS on CPU, and 2 GSAP motion flagships kinetic_slam_pro & cinema_card_motion). Browse the live Template Gallery.
6 Live Replay Sources	Dedicated Live Replay tab supporting OBS Studio, Twitch, YouTube, Kick, Discord, and local recordings.
OBS Auto-Capture	Connect OBS WebSocket (4455), trim losslessly (-c copy), and auto-queue clips right after you end stream.
Game Highlights	Generalized highlight detection supporting 8s+ standalone plays with tighter vision/OCR budgets.
One-Click Repurpose	Unified playable clip cards — switch target platforms in one click without losing previous exports.
20 Languages	Full desktop UI, tray menus, and docs in 20 languages (+ it, pl, th, nl, uk, hi, ar) with Arabic RTL support.
✦ AI Style Cloner & Brand-Variable Studio

Clone once, Clip forever. Turn any viral Short or Reel you love into your own reusable local template — then apply your brand color and typography across every future clip automatically. See live showcase & Golden Cases →

36 Templates · Live Brand Color / Scale / 3D Depth · One-click ✦ Clone Style & .zip Import	
Drop any reference clip → Preview on your own footage → Save & share as .zip
📸 Inside the App (5 screenshots)
Examples

Click any thumbnail or ▶ Play to watch full clips rendered by AutoClip. Language labels indicate burned-in subtitle language.

Vertical · Interview & Podcast

Bill Gates
Interview · Douyin · ZH
▶ Play 1:01 · Source	
AI Experts Debate
Interview · Shorts · EN
▶ Play 1:25 · Source	
Tony Robbins
Podcast · Douyin · ZH
▶ Play 1:45 · Source	
Garfield × Poehler
Podcast · Shorts · EN
▶ Play 1:01 · Source
Landscape · Original Aspect Ratio

佟丽娅 × 鲁豫 · 16:9 · Bilibili · ZH
▶ Play 1:41 · Source	
Sam Altman · 16:9 · Bilibili · ZH
▶ Play 2:02 · Source
See 10 more clips

Browse 16+ clips, covers, and post copy in the Showcase →, or share your own clips. Source copyrights remain with their original creators.

Quick Start
Use case	Recommended setup	Requirements
Desktop app (easiest)	Download .dmg / -setup.exe from Releases	Apple Silicon macOS or Windows 10/11 x64 (Python & FFmpeg bundled)
AI agents / CLI / MCP	uvx autoclip-mcp or npx skills add zhouxiaoka/autoclip	Python 3.10+ (3.11 recommended) & FFmpeg
Self-hosted / Linux / Intel Mac	docker compose up -d --build	Docker & Compose v2
1. Desktop App
Download the latest installer from GitHub Releases (aarch64.dmg for Apple Silicon macOS, x64-setup.exe for Windows). Portable Python and FFmpeg are bundled.
Open Settings, pick a cloud provider (or start Ollama / LM Studio), test the connection, and save — or click Try the built-in example with no API key.
Paste a video link, drop a file, or switch to Live Replay to connect OBS or import a stream recording. Pick your platforms and click Generate.

New to AutoClip? Follow the 2-Minute Desktop Quickstart (with UI GIFs) → — step-by-step setup with zero paid configuration needed.

Installers are built publicly on GitHub Actions (Desktop Build) with build-provenance.json SHA-256 verification. First launch on an unsigned build: on macOS run xattr -dr com.apple.quarantine "/Applications/AutoClip Desktop.app" (or System Settings → Privacy & Security → Open Anyway); on Windows click More info → Run anyway on SmartScreen. See Code Signing & Verification Policy (notarization tracked in #119).

2. CLI & MCP (Claude Code, Cursor, Codex, OpenCode & scripts)

Let AI coding agents clip videos directly from your terminal (claude mcp add autoclip -- uvx autoclip-mcp). Full MCP setup guides: English · 简体中文 · 日本語 · 한국어 · Español · Deutsch.

uvx autoclip-mcp
pip install autoclip-mcp
npx skills add zhouxiaoka/autoclip

autoclip --version
autoclip produce talk.mp4 --srt talk.srt --platform tiktok --portrait-style podcast --json
autoclip outputs PROJECT_ID --export-kits

An agent-agnostic plugin marketplace registers the autoclip and template-cloner skills plus an .mcp.json that starts uvx autoclip-mcp and forwards AUTOCLIP_API_KEY from the environment (leave it unset if the desktop app already has a model key or when using the zero-key split workflow). Codex and Claude Code manifests live at the repository root. Codex: codex plugin marketplace add zhouxiaoka/autoclip, then codex plugin add autoclip@autoclip (first uvx startup can exceed the default 10s timeout; the bundled config sets startup_timeout_sec to 120). Claude Code: /plugin marketplace add zhouxiaoka/autoclip, then install the autoclip plugin.

Offline wheel, source install & MCPB packaging
3. Docker / Web
git clone https://github.com/zhouxiaoka/autoclip.git
cd autoclip
cp env.example .env
mkdir -p data logs uploads
docker compose up -d --build

Open the web UI at http://localhost:3000 (API docs at http://localhost:8000/docs). See Docker Guide for bind-mount permissions and custom origins.

Benchmarks

Measured on an Apple Silicon Mac (LLM cost estimated with qwen-plus; excludes cloud ASR and AI image generation; check your provider bill for exact usage):

Input	Source	Time & Output	Est. LLM Cost
With existing subtitles	Jensen Huang · 1h 43m (EN → Xiaohongshu)	7.5 min / 10 clips	¥0.09
No subtitles (local Whisper)	TIM × Luo Yonghao · 2h 52m (ZH → Douyin)	29.5 min / 10 clips	¥0.20
Sponsor ❤️

Thanks to ModelGo for flagship sponsoring AutoClip! ModelGo is an all-in-one AI model gateway for developers, teams, and enterprises — offering Claude, GPT, Gemini, DeepSeek, and the latest image, audio, and video multimodal models. Compatible with both OpenAI and Anthropic protocols with 99.99% uptime, 24/7 engineering support, per-call billing visibility, and budget spend caps.

🎁 Sign up via this exclusive AutoClip link for 40% off DeepSeek V4.1 Flash and up to $25 bonus credit on your first top-up · Setup Guide

APIMart	Thanks to APIMart for sponsoring AutoClip! APIMart is a low-cost API platform for AI image & video generation — GPT-Image-2 from $0.006/image (160+ images per dollar). One async API covers both image and video: submit a task, get an ID, fetch results via polling or callback. Batch tens of thousands of images without timeouts and switch models without changing code. Pay-as-you-go with no monthly fee — sign up here.

SSY Cloud	Thanks to SSY Cloud (胜算云) for sponsoring AutoClip! SSY Cloud is an all-in-one OpenAI-compatible AI model router gateway — one API key unlocks leading language, vision, image, and video models, with the endpoint pre-configured in AutoClip. Sign up via this AutoClip referral link to receive ¥5 free credit.
Open-Source Infrastructure & Supporters

Grateful to the open-source and startup programs powering AutoClip's engineering, CI security, documentation, and global localization:

Sentry
Error Monitoring	
PostHog
Product Analytics	
Cloudflare
Edge, DNS & R2	
Mintlify
Docs Platform	
Algolia
DocSearch

Crowdin
Localization	
CodeRabbit
AI PR Reviews	
Snyk
Security CI	
Codecov
Test Coverage	
GitHub Copilot
OSS Maintainer AI
FAQ
Is AutoClip free? Do I need an API key?
Does my video get uploaded to the cloud?
What kind of videos work best?
Why weren't any clips generated?

Troubleshooting · Known Issues

Documentation
Topic	Guide
Install & first clips	2-Minute Quickstart (with GIFs) · Installation Guide
Self-hosting & agents	Docker · MCP & AI Agents (ZH · JA · KO · ES · DE) · Agent Skill (ZH) · OpenCode
Models & troubleshooting	Multi-LLM Setup (ZH) · FAQ
Releases & privacy	Changelog · Code Signing · Roadmap (ZH) · Community Board (ZH) · Privacy
Research	Pick the Moment, Not the Effect · 中文
Contributing & i18n	Contributing (ZH) · Translating AutoClip · Translation Guide (ZH)
Contribute

PRs, bug reports, sample clips, and translations are welcome. If AutoClip saves you time, a ⭐ star helps!

Community: GitHub Discussions · First-Clip Q&A · Feature Ideas
Bug reports: use the issue template with OS, version, model, repro steps, and redacted logs
Partnerships: christine_zhouye@163.com

AutoClip is maintained solo — please expect async replies (no live or 1-on-1 setup support).

Built with FastAPI, React, Tauri, FFmpeg, yt-dlp, Whisper, and FunASR. MIT License.

About

AutoClip｜The open-source OpusClip alternative — local-first AI clipping & MCP server, zero subscriptions. 一个链接，一键出片。开源 AI 视频剪辑桌面工具，将播客、访谈、课程等长视频自动剪成短视频，生成字幕、封面和发布文案，适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。

autoclip.tv/
Topics
ai-agent
ai-video-editor
claude-code
content-repurposing
desktop-app
douyin
instagram-reels
local-first
mcp
mcp-server
open-source
opusclip-alternative
podcast
subtitles
tiktok
video-clipping
video-editing-software
whisper
xiaohongshu
youtube-shorts
Resources
Readme
MIT license
Contributing
Contributing
Security policy
Security policy
Activity
Stars
23.6k stars
Watchers
72 watching
Forks
3.0k forks
Report repository
Releases
34
 (34)
AutoClip Desktop v1.7.2
Latest
+ 33 releases
Packages
No packages published
Contributors
30
 (30)
+ 16 contributors
Languages
Python
70.7%
TypeScript
12.5%
JavaScript
12%
CSS
2.3%
Rust
1.2%
Shell
0.5%
Other
0.8%
