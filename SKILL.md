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
- **Golden Starter**: [`templates/docker_local_ai_stack.yml`](templates/docker_local_ai_stack.yml) (profiled Compose starter for Ollama, Open-WebUI, SearXNG, n8n, Umami with `${VAR}` placeholders, memory limits, and healthchecks).

| Need | Reference Sub-Module | Highlights |
| :--- | :--- | :--- |
| **9 SaaS Replacements + 4-AI Suite + RTX 3050 Fixes** | [`references/oss-catalog.md`](references/oss-catalog.md) | Cap (Loom), VoiceStudio/`k2-fsa/OmniVoice`, Cal.diy, Chatwoot, AppFlowy, OpenProject, OpenWhispr/`faster-whisper`, OpenSEO, Ollama, `earshot`, & 4-bit VRAM fixes *(see `nova` for latest cloud GPU model versions like Wan 2.2)* |
| **Free Local Web Data & Scraping Stack** | [`references/data-scraping.md`](references/data-scraping.md) | `httpx` + `trafilatura`, headless Playwright, Crawl4AI, `yt-dlp`, `gh api`, & `reverse-api-engineer` (authorized API client gen) with rate-limit/HAR hygiene |
| **Local / Docker Tool Setup** | [`references/tools-setup.md`](references/tools-setup.md) | Self-hosting & local integration recipes |
| **5 Agent MCP Connectors (Free Local-First)** | [`references/mcp-connectors.md`](references/mcp-connectors.md) | Playwright MCP (free local), Crawl4AI (vs Firecrawl), Umami (vs PostHog), SearXNG (vs Perplexity), n8n/Activepieces (vs Composio) |
| **No-MCP Software Control (`CLI-Anything` / `CLI-Hub`)** | [`references/cli-anything-harness.md`](references/cli-anything-harness.md) | `pip install cli-anything-hub` -> `cli-hub install <app>` (`blender`, `freecad`, `gimp`, `inkscape`, `audacity`, `obs-studio`, `comfyui`, etc.) + 7-phase GUI-to-CLI SOP (*Use the Real Software — Don't Reimplement It*) |
| **AI Coding Router (`LiteLLM`) & `n8n` AI Webhooks** | [`references/ai-router-and-automation.md`](references/ai-router-and-automation.md), [`templates/litellm_router_probe.py`](templates/litellm_router_probe.py) | Loopback proxy virtual keys (`os.environ/`), routing/fallbacks, latency/error probe, hardened `n8n` Lead-Inbox webhook (auth/truncation/HITL/queue mode), & clean packaging checklist |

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

## Top Pitfalls

- **Pulling multi-GB models too early:** Start with lightweight local CLIs (`faster-whisper int8`, Edge-TTS, FFmpeg).
- **Exposing Docker ports on `0.0.0.0`:** Bind local services strictly to `127.0.0.1` and use `${VAR}` env placeholders.
- **Skipping pre-install audit:** Run `cli-hub info <app>` and check license/VRAM fit before installing.
- **Hardcoded API keys in Compose/scripts:** Keep secrets exclusively in `.env` (gitignored).

## Example Prompt → Output

- *Prompt:* "Pick a permissive self-hosted analytics tool and give me a safe local Compose profile."
- *Output:* `python -B scripts/oss_picker.py --category analytics --permissive-only --json` result + `docker compose --profile analytics up -d` using `templates/docker_local_ai_stack.yml`.

## Mandatory Self-Audit Gate

Before recommending or enabling any OSS tool, MCP connector, or `CLI-Anything` harness:
1. Verify repository license, active maintenance, and local hardware fit (VRAM/OS) — run `cli-hub info <app>` and SkillSpector before installing.
2. Confirm zero hardcoded credentials/tokens and test the actual CLI/endpoint locally before reporting ready.
- Compare local alternatives and their license files with [oss_picker.py](scripts/oss_picker.py): `python -B scripts/oss_picker.py --category analytics --permissive-only --json`.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. category (`automation / scraping / analytics / CLI harness`), license preference (`MIT/Apache`), and local VRAM budget) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: STACK` (or `Skill: STACK (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code Projects)
- Auto `git init` + binary/secret `.gitignore` (Docker volumes, downloaded models, scraped dumps, `.env*`) if missing, and create structured `git commit` (`feat:`/`fix:`/`chore:`) after every verified script/stack/config iteration.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill STACK --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).