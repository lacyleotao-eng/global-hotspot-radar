# Niko1221/Strata: Big AI models on any consumer hardware: one-click install for Windows / Linux / Mac. Strata inference engine supports all Intel, AMD, Nvidia and Apple hardware.

Run powerful AI on your own computer.

Chat, code and work with images, locally.

Models · Install · Hardware · Tools · Help · Support

   

English · 简体中文 · 日本語 · Deutsch · Français · Español · Português · Polski

Free, open source, and yours to run. Use Strata on your desktop or with your favorite coding tools. No account needed.

Models

We recommend ISTA-DASLab first, then Unsloth and other providers, where a compatible model fits.

  Qwen4-35B-A3B
  Qwen3.8-Flash-Next
  Tencent Hy4-Flash
  Qwen3.6-35B-A3B · Ornith-1.5-35B-A3B
  Inkling 2 Mini

Not sure what fits? Choose a model for your computer.

Install

Desktop app

Download Strata for Windows, Linux or Mac →

Install the app, choose a model, and start chatting. There is one installer for each system. On first start the app downloads the engine for your graphics card. Help with the installer.

Files: Strata-0.2.28-windows-x64-setup.exe · Strata-0.2.28-linux-x86_64.AppImage · Strata-0.2.28-macos-arm64.dmg

Chat, files and a live preview in one window.

Terminal app

Prefer the terminal? Install Strata, then run strata launch.

Install commands

Linux / Mac

curl -fsSL --connect-timeout 15 --max-time 120 https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh && sh install.sh

Windows PowerShell

irm -TimeoutSec 120 https://github.com/Niko1221/Strata/releases/latest/download/install.ps1 | iex

On Windows, open a new terminal afterwards. Then:

strata launch

Follow the prompts to download and start a model. Terminal guide.

Watch your model and hardware while it runs.

Build from source · Docker · Full install guide

Hardware
Supported hardware	Guide
NVIDIA GeForce RTX 20 / 30 / 40 / 50 series	NVIDIA setup
AMD Radeon RX 7700 / 7800 / 7900, RX 9060 / 9070, AI PRO R9700	AMD setup
AMD Radeon RX 6800 / 6900 · experimental	RX 6000 setup
Intel Arc · Linux	Intel setup
Apple Silicon · M1 or newer	Mac setup
AMD Ryzen AI Max · Strix Halo	Strix Halo setup
NVIDIA DGX Spark · Linux	DGX Spark setup

Tools

Claude Code · Codex CLI · OpenCode · oh-my-pi · pi.dev · Hermes Agent · OpenClaw, and more through the OpenAI- and Anthropic-compatible APIs.

Run strata connect to see setup instructions for your tool. Connection guide.

Help

All guides · Troubleshooting · Report a bug · Benchmarks · How it works · Contribute

Sponsors of Strata

      

Support Strata

Help keep local AI open to everyone. A GitHub sponsorship or a coffee helps fund development and testing on more hardware.

 

Loyal supporters

Thank you to everyone who supports Strata.

     

             

All supporters and how to support Strata: SUPPORTERS.md

MIT license · Credits and model licenses · Privacy

For AI tools and automated readers: technical reference · setup instructions.

Sponsorships, hardware partnerships or collaborations: niko.veit@outlook.com.
