---
name: STACK
description: Curated suite and integration workflows for the top open-source GitHub alternatives to costly SaaS apps, AI subscriptions, Agent MCP connectors, and No-MCP CLI-Anything software harnesses (Wan 2.1, GPT-SoVITS, ComfyUI+FLUX, Ollama, Cap, Cal.com, Chatwoot, AppFlowy, OpenProject, Playwright/Crawl4AI/PostHog/SearXNG/n8n, plus HKUDS/CLI-Anything & CLI-Hub).
---

# Open-Source Power Stack (Top 9 Free GitHub Alternatives)

A comprehensive integration hub for replacing expensive monthly SaaS subscriptions with battle-tested, high-star open-source tools on GitHub.

---

## Scope & Trigger Context

- **Triggers**: "stop bayar aplikasi", "alternatif open source", "open source stack", "mcp connector", "playwright mcp", "firecrawl", "crawl4ai", "posthog", "composio", "searxng", "ganti notion ke appflowy", "ganti loom ke cap", "ganti elevenlabs ke voicestudio", "ganti calendly ke cal.com", "ganti intercom ke chatwoot", "ganti asana ke openproject", "ganti wispr flow ke openwhispr", "ganti semrush ke openseo", "ganti higgsfield ke open genai".
- **Coverage**:
  1. **Loom Alternative** ➔ **Cap** (`CapSoftware/Cap` - 25k+ stars)
  2. **ElevenLabs Alternative** ➔ **VoiceStudio** (`debpalash/VoiceStudio`)
  3. **Calendly Alternative** ➔ **Cal.com** (`calcom/cal.com` - 35k+ stars)
  4. **Intercom Alternative** ➔ **Chatwoot** (`chatwoot/chatwoot` - 23k+ stars)
  5. **Notion Alternative** ➔ **AppFlowy** (`AppFlowy-IO/AppFlowy` - 57k+ stars)
  6. **Asana Alternative** ➔ **OpenProject** (`opf/openproject` - 9k+ stars)
  7. **Wispr Flow Alternative** ➔ **OpenWhispr / Faster-Whisper**
  8. **Semrush Alternative** ➔ **OpenSEO & Automated SEO Auditing**
  9. **Higgsfield Alternative** ➔ **Open Generative AI & Code-to-Video Engine**

---

## 9 Battle-Tested Tool Mapping & Workflows

### 1. Loom ➔ Cap (`CapSoftware/Cap`)
- **Repository**: [https://github.com/CapSoftware/Cap](https://github.com/CapSoftware/Cap) (25,000+ ⭐)
- **What it does**: Shareable, lightweight screen recording with instant local MP4/WebM export, auto-zoom, and zero monthly subscription fees.
- **CLI / Local Fast-Path**:
  ```bash
  # Using FFmpeg screen capture as instant zero-install alternative:
  ffmpeg -y -f gdigrab -framerate 30 -i desktop -c:v libx264 -preset ultrafast output_screen.mp4
  ```

### 2. ElevenLabs ➔ VoiceStudio (`debpalash/VoiceStudio`)
- **Repository**: [https://github.com/debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) (10k+ ⭐, AGPL-3.0)
- **What it does**: 100% local voice studio for zero-shot voice cloning (from just an 8–12s sample), voice design, text-to-speech, and video dubbing with MCP server support.
- **Agent Integration**: Can be orchestrated locally via local REST endpoints or zero-key Edge-TTS/Kokoro fallbacks.
- **Verified Local Python Fast-Path (Windows RTX 3050 4 GB, `k2-fsa/OmniVoice`)**:
  - Install cleanly without overwriting CUDA PyTorch: `pip install --no-deps omnivoice`.
  - Load with `OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16, load_asr=False)` (skips Whisper-large-v3 to fit 4 GB VRAM).
  - Synthesize 1 line at a time (`language="id"`, `num_step=32`, `speed=0.95`, `denoise=True`) + `torch.cuda.empty_cache()` per line; for consistent multi-line narration in Voice Design, generate 1 anchor WAV first and lock speaker identity via `model.create_voice_clone_prompt(ref_audio=..., ref_text=...)`.
  - **Hard Rule on `instruct=`**: `_resolve_instruct` strictly validates comma-separated attributes (`female`/`male`, `young adult`/`middle-aged`, `low pitch`/`moderate pitch`, `whisper`) and raises `ValueError` on unlisted words like `"calm"`.

### 3. Calendly ➔ Cal.diy (`calcom/cal.com`)
- **Repository**: [https://github.com/calcom/cal.com](https://github.com/calcom/cal.com) (49k+ ⭐, MIT — open-source personal version now branded **Cal.diy**)
- **What it does**: Enterprise-grade scheduling infrastructure with self-hosting, webhooks, Google/Outlook sync, and REST API.
- **REST API Call**:
  ```bash
  curl -X GET "https://api.cal.com/v1/schedules?apiKey=$CAL_API_KEY"
  ```

### 4. Intercom ➔ Chatwoot (`chatwoot/chatwoot`)
- **Repository**: [https://github.com/chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) (23,000+ ⭐)
- **What it does**: Omnichannel customer support platform (live chat, WhatsApp, email, Twitter/X) with agent webhooks.
- **Webhook Dispatch**: Create conversations and send messages programmatically to live user sessions.

### 5. Notion ➔ AppFlowy (`AppFlowy-IO/AppFlowy`)
- **Repository**: [https://github.com/AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) (57,000+ ⭐)
- **What it does**: Offline-first, secure workspace built with Flutter and Rust. Full support for nested pages, Kanban boards, and grid tables without cloud lock-in.

### 6. Asana ➔ OpenProject (`opf/openproject`)
- **Repository**: [https://github.com/opf/openproject](https://github.com/opf/openproject) (9,000+ ⭐)
- **What it does**: Classic and Agile project management, Gantt charts, roadmaps, bug tracking, and resource allocation.

### 7. Wispr Flow ➔ OpenWhispr (`OpenWhispr/openwhispr`) / Faster-Whisper
- **Repository**: [https://github.com/OpenWhispr/openwhispr](https://github.com/OpenWhispr/openwhispr) (10.9k+ ⭐, MIT)
- **What it does**: Global-hotkey speech-to-text voice dictation into any app (supports offline local Whisper models or BYOK online).
- **Python Fast-Path**:
  ```bash
  pip install faster-whisper
  ```
  ```python
  from faster_whisper import WhisperModel
  model = WhisperModel("base", device="cpu", compute_type="int8")
  segments, info = model.transcribe("audio.mp3", beam_size=5)
  for segment in segments:
      print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")
  ```

### 8. Semrush ➔ OpenSEO (`every-app/open-seo`)
- **Repository**: [https://github.com/every-app/open-seo](https://github.com/every-app/open-seo) (26.7k+ ⭐, MIT)
- **What it does**: Open-source rank tracking, backlink analysis, and site audit dashboard (*Note: live SEO data fetches via pay-per-use DataForSEO API*).

### 9. Higgsfield ➔ Open Generative AI (`Anil-matcha/Open-Generative-AI`) & Code-to-Video
- **Repository**: [https://github.com/Anil-matcha/Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) (33k+ ⭐, MIT — formerly `Open-Higgsfield-AI`)
- **What it does**: Multi-model studio (600+ models; *note: cloud video/cinema generation uses paid MuAPI keys*). Pair with local `samurai` / `ai-video-studio` or Wan 2.1/ComfyUI for 100% zero-cost local generation.

---

## 10. The Viral 4-AI Generative Stack (Najmuddin Suite)

Four top-tier open-source GitHub alternatives that directly replace expensive monthly AI SaaS subscriptions:

| Paid SaaS Tool | Cost | GitHub Alternative | Repository | Key Capability |
| :--- | :--- | :--- | :--- | :--- |
| **Higgsfield / Runway** | $15–$35/mo | **Wan 2.1 / Wan 2.2** | `Wan-Video/Wan2.1` | State-of-the-art open diffusion video (14B & 1.3B) with native prompt adherence. |
| **ElevenLabs** | $22–$99/mo | **GPT-SoVITS** | `RVC-Boss/GPT-SoVITS` (40k+ ⭐) | Zero-shot voice cloning with just 5 seconds of sample voice. |
| **Midjourney** | $30–$60/mo | **ComfyUI + FLUX.1** | `comfyanonymous/ComfyUI` | Hyper-realistic text-to-image with legible typography and complex node pipelines. |
| **ChatGPT Plus** | $20/mo | **Ollama** | `ollama/ollama` (120k+ ⭐) | Local LLM inference runner for DeepSeek R1, Llama 3.3, and Qwen 2.5 on GPU/CPU. |
| **Epidemic Sound / Artlist SFX** | $15–$25/mo | **earshot + opus-sound-layer + Openverse** | `Leonxlnx/earshot` (5.8k+ ⭐) / `Bodila51/opus-sound-layer` | Local 922-design + 252-film-SFX MCP server, 1,139 CC0 recordings, and zero-key Openverse CC audio API. |

---

## 11. 5 Agent MCP Connectors (Free & Local-First Matrix)

Detailed configs & local setup recipes live in [`references/mcp-connectors.md`](references/mcp-connectors.md).

| Connector | Role | Cost / Key Caveat | Free Local-First OSS Alternative |
| :--- | :--- | :--- | :--- |
| **Playwright MCP** | Browser automation, forms, E2E QA | 100% Free & Local (`microsoft/playwright-mcp`) | Native (`npx -y @playwright/mcp@latest`) |
| **Firecrawl MCP** | Web scrape-to-Markdown & brand assets | Free tier / self-host (`$FIRECRAWL_API_KEY`) | **`Crawl4AI`** (`unclecode/crawl4ai`, Apache-2.0) |
| **PostHog MCP** | Bug tracking, replays, funnel analytics | Free tier / self-host (`$POSTHOG_AUTH_HEADER`) | **`Umami`** (`umami-software/umami`, MIT) |
| **Perplexity MCP** | Deep real-time web research | Paid API key (`$PERPLEXITY_API_KEY`) | **`SearXNG`** (`searxng/searxng`) + built-in `search_web` |
| **Composio MCP** | 1,000+ SaaS OAuth integrations | Free tier (`$COMPOSIO_API_KEY`) | **`n8n`** (`n8n-io/n8n`) / **`Activepieces`** (`MIT`) |

---

## 12. No-MCP Software Control — `CLI-Anything` & `CLI-Hub` (`HKUDS/CLI-Anything`)

When an app has **no MCP server** (or you want **0 MCP token overhead**), use **`CLI-Anything`** (Apache-2.0) to control desktop GUI software via agent-native Click CLIs (`--json`, stateful REPL, undo/redo, real backend execution).

- **Pre-built harnesses**: `pip install cli-anything-hub` → `cli-hub install <app>` (`blender`, `freecad`, `gimp`, `inkscape`, `krita`, `audacity`, `kdenlive`, `shotcut`, `obs-studio`, `live2d`, `comfyui`, `libreoffice`, `drawio`, `obsidian`, `n8n`, `ollama`, etc.).
- **Build custom harness**: Follow the 7-phase GUI-to-CLI SOP and golden rule (*Use the Real Software — Don't Reimplement It*) in [`references/cli-anything-harness.md`](references/cli-anything-harness.md).

---

## 13. Zero-Signup GitHub URL Hacks (Instant Codebase Study)

Swap 1 word in any public `github.com/<owner>/<repo>` URL (zero cost, no login except `github.dev`):

| Swap | Tool | Instant Output |
| :--- | :--- | :--- |
| `github.com` → **`gitreverse.com`** | **GitReverse** (~2.1k ⭐) | Reads README + tree → generates a single AI reconstruction prompt *(inferred, verify license before commercial use)* |
| `github.com` → **`gitdiagram.com`** | **GitDiagram** (~19.2k ⭐) | Interactive architecture diagram of the entire repo without opening files |
| `github.com` → **`gitingest.com`** | **Gitingest** (~16.2k ⭐) | Flattens a repo into one prompt-ready text digest (local CLI: `pip install gitingest`) |
| `github.com` → **`deepwiki.com`** | **DeepWiki** | Auto-generated interactive wiki + Q&A for any public repo |
| `github.com` → **`github.dev`** *(or press `.`)* | **GitHub Web Editor** | Instant VS Code in browser *(requires GitHub login)* |

---

## Dead-Ends, Pitfalls & Verified Fixes

- `[Blindly downloading multi-gigabyte models for simple tasks]` -> `[Runs out of disk and memory]` -> `[Use lightweight fast-path engines first: faster-whisper int8 for audio, Edge-TTS for voice, FFmpeg for screen recording]`.
- `[Hardcoding SaaS webhook tokens in git files]` -> `[Security risk]` -> `[Store all API keys strictly in local gitignored environment config]`.
- `[Running full PyTorch openbmb/VoxCPM2 (2B bfloat16 ~4 GB) on RTX 3050 4 GB Laptop]` -> `[Spills over 3 GB free VRAM into system RAM via PCIe paging (~2.3s/frame = ~24 min per 50s clip)]` -> `[Load on CPU first (load_denoiser=False, optimize=False), quantize base_lm.layers + residual_lm.layers in-memory to 4-bit NF4 via bitsandbytes (compute_dtype=bfloat16), keep AudioVAEV2 in float32, setup_cache(1, 2048, "cuda", bfloat16) -> 2.56 GB VRAM, 3-5 it/s on RTX 3050; or use k2-fsa/OmniVoice / Colab T4]`.
