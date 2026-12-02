---
name: STACK
description: Curated suite and integration workflows for the top open-source GitHub alternatives to costly SaaS apps, AI subscriptions, Agent MCP connectors, and No-MCP CLI-Anything software harnesses (Wan 2.1, GPT-SoVITS, ComfyUI+FLUX, Ollama, Cap, Cal.com, Chatwoot, AppFlowy, OpenProject, Playwright/Crawl4AI/PostHog/SearXNG/n8n, plus HKUDS/CLI-Anything & CLI-Hub).
---

# STACK — Open-Source Power Stack & No-MCP Harnesses

Curated local-first hub for replacing paid SaaS/AI subscriptions, choosing free Agent MCP connectors, controlling desktop GUI apps with `CLI-Anything` (0 MCP token overhead), and studying public GitHub repos with zero-signup URL hacks.

---

## Routing Matrix (Load Reference Only When Needed)

| Need | Reference Sub-Module | Highlights |
| :--- | :--- | :--- |
| **9 SaaS Replacements + 4-AI Suite + RTX 3050 Fixes** | [`references/oss-catalog.md`](references/oss-catalog.md) | Cap (Loom), VoiceStudio/`k2-fsa/OmniVoice` (ElevenLabs), Cal.diy, Chatwoot, AppFlowy, OpenProject, OpenWhispr/`faster-whisper`, OpenSEO, Open-Generative-AI, Wan 2.1, GPT-SoVITS, ComfyUI+FLUX, Ollama, `earshot`, & 4-bit VoxCPM2 VRAM fix |
| **Local / Docker Tool Setup** | [`references/tools-setup.md`](references/tools-setup.md) | Self-hosting & local integration recipes |
| **5 Agent MCP Connectors (Free Local-First)** | [`references/mcp-connectors.md`](references/mcp-connectors.md) | Playwright MCP (free local), Crawl4AI (vs Firecrawl), Umami (vs PostHog), SearXNG (vs Perplexity), n8n/Activepieces (vs Composio) |
| **No-MCP Software Control (`CLI-Anything` / `CLI-Hub`)** | [`references/cli-anything-harness.md`](references/cli-anything-harness.md) | `pip install cli-anything-hub` -> `cli-hub install <app>` (`blender`, `freecad`, `gimp`, `inkscape`, `audacity`, `obs-studio`, `comfyui`, etc.) + 7-phase GUI-to-CLI SOP (*Use the Real Software — Don't Reimplement It*) |

---

## Zero-Signup GitHub URL Hacks (Instant Codebase Study)

Swap 1 word in any public `github.com/<owner>/<repo>` URL (zero cost, no login except `github.dev`):

| Swap | Tool | Instant Output |
| :--- | :--- | :--- |
| `github.com` -> **`gitreverse.com`** | **GitReverse** (~2.1k stars) | Reads README + tree -> single AI reconstruction prompt *(verify license before commercial use)* |
| `github.com` -> **`gitdiagram.com`** | **GitDiagram** (~19.2k stars) | Interactive architecture diagram of the repo without opening files |
| `github.com` -> **`gitingest.com`** | **Gitingest** (~16.2k stars) | Flattens repo into one prompt-ready text digest (CLI: `pip install gitingest`) |
| `github.com` -> **`deepwiki.com`** | **DeepWiki** | Auto-generated interactive wiki + Q&A for any public repo |
| `github.com` -> **`github.dev`** *(or press `.`)* | **GitHub Web Editor** | Instant VS Code in browser *(requires GitHub login)* |

---

## Non-Negotiable Rules

1. **Lightweight Fast-Path First**: Prefer `faster-whisper int8`, Edge-TTS, FFmpeg, and local CLIs before pulling multi-GB models or heavy MCPs.
2. **Pre-Install Security Gate**: Run `cli-hub info <app>` and inspect repos/licenses before installing any third-party package; never hardcode API keys or webhook tokens in git files.
