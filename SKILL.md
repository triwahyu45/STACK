---
name: stack
description: Free open-source GitHub SaaS/AI replacements, free local-first MCP connectors, web data-scraping stack, HKUDS/CLI-Anything no-MCP harnesses, and zero-signup GitHub URL hacks. Use when choosing free OSS alternatives, scraping tools, or CLI harnesses. Do NOT use for cloud GPU model version tracking (use nova).
license: MIT
compatibility: Cross-platform, Python 3.10+, Docker/CLI tools
---

# STACK — Open-Source Power Stack & No-MCP Harnesses

Curated local-first hub for replacing paid SaaS/AI subscriptions, choosing free Agent MCP connectors, controlling desktop GUI apps with `CLI-Anything` (0 MCP token overhead), and studying public GitHub repos with zero-signup URL hacks.

---

## Routing Matrix (Load Reference Only When Needed)

| Need | Reference Sub-Module | Highlights |
| :--- | :--- | :--- |
| **9 SaaS Replacements + 4-AI Suite + RTX 3050 Fixes** | [`references/oss-catalog.md`](references/oss-catalog.md) | Cap (Loom), VoiceStudio/`k2-fsa/OmniVoice`, Cal.diy, Chatwoot, AppFlowy, OpenProject, OpenWhispr/`faster-whisper`, OpenSEO, Ollama, `earshot`, & 4-bit VRAM fixes *(see `nova` for latest cloud GPU model versions like Wan 2.2)* |
| **Free Local Web Data & Scraping Stack** | [`references/data-scraping.md`](references/data-scraping.md) | `httpx` + `trafilatura`, headless Playwright, Crawl4AI, `yt-dlp`, & `gh api` with rate-limit hygiene |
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

---

## Mandatory Self-Audit Gate

Before recommending or enabling any OSS tool, MCP connector, or `CLI-Anything` harness:
1. Verify repository license, active maintenance, and local hardware fit (VRAM/OS) — run `cli-hub info <app>` and SkillSpector before installing.
2. Confirm zero hardcoded credentials/tokens and test the actual CLI/endpoint locally before reporting ready.

## Weekly Update Check (Read-Only)

At most once every 7 days, if `~/.config/arsenal/check_updates.py` exists, run `python -B ~/.config/arsenal/check_updates.py --quiet`. It compares local commit SHAs against public `triwahyu45/ARSENAL/skills.lock` over HTTPS with zero telemetry, zero user/device identifiers, and never auto-overwrites files. When an update exists, notify the user with the manual update command (`git pull --ff-only` or re-run the installer); stay silent otherwise. Disable anytime with `--disable`.

## Optional Skill Feedback (One-Time Consent)

The ARSENAL installer asks once (default **off**). Standalone setup may offer the same choice once during installation. During tasks, missing or outdated `~/.config/arsenal/feedback.json` means off. Never interrupt work for feedback or queue reports without opt-in. Consent applies across ARSENAL skills and can be revoked with `python -B ~/.config/arsenal/report_feedback.py --consent off`.

When the user explicitly reports a problem, correction, or improvement to this skill, an opted-in agent may submit only the skill name, category, concise generalized summary, and optional verified fix. Never copy raw prompts, transcripts, files, user/account identifiers, credentials, or passive usage data. Do not ask again for each report after consent.

Use `python -B ~/.config/arsenal/report_feedback.py --skill SKILL --kind correction|bug|feature|learning --title "short title" --summary "sanitized summary" [--fix "verified fix"] --submit`. The helper verifies an owner-only private inbox; if it is unavailable, it keeps the redacted report in the local outbox. Never submit to a public repo, issue, discussion, or URL. If the helper is missing, do not create a public fallback.

