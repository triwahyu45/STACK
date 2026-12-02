# Open-Source Power Stack — Full SaaS & AI Catalog

Detailed repository mappings, local fast-path recipes, and VRAM-safe hardware notes offloaded from `SKILL.md`.

---

## 9 Battle-Tested SaaS Replacements

### 1. Loom -> Cap (`CapSoftware/Cap`)
- **Repository**: `https://github.com/CapSoftware/Cap` (25k+ stars)
- **What it does**: Shareable, lightweight screen recording with instant local MP4/WebM export, auto-zoom, and zero monthly fees.
- **Zero-Install FFmpeg Fast-Path**:
  `ffmpeg -y -f gdigrab -framerate 30 -i desktop -c:v libx264 -preset ultrafast output_screen.mp4`

### 2. ElevenLabs -> VoiceStudio (`debpalash/VoiceStudio`) & `k2-fsa/OmniVoice`
- **Repository**: `https://github.com/debpalash/VoiceStudio` (10k+ stars, AGPL-3.0)
- **What it does**: 100% local voice studio for zero-shot voice cloning (8–12s sample), voice design, TTS, and video dubbing with MCP support.
- **Verified Local Python Fast-Path (Windows RTX 3050 4 GB, `k2-fsa/OmniVoice`)**:
  - Install cleanly without overwriting CUDA PyTorch: `pip install --no-deps omnivoice`.
  - Load with `OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16, load_asr=False)` (skips Whisper-large-v3 to fit 4 GB VRAM).
  - Synthesize 1 line at a time (`language="id"`, `num_step=32`, `speed=0.95`, `denoise=True`) + `torch.cuda.empty_cache()` per line; for consistent multi-line narration in Voice Design, generate 1 anchor WAV first and lock speaker identity via `model.create_voice_clone_prompt(ref_audio=..., ref_text=...)`.
  - **Hard Rule on `instruct=`**: `_resolve_instruct` strictly validates comma-separated attributes (`female`/`male`, `young adult`/`middle-aged`, `low pitch`/`moderate pitch`, `whisper`) and raises `ValueError` on unlisted words like `"calm"`.

### 3. Calendly -> Cal.diy (`calcom/cal.com`)
- **Repository**: `https://github.com/calcom/cal.com` (49k+ stars, MIT — personal OSS edition branded **Cal.diy**)
- **What it does**: Self-hosted scheduling infrastructure with webhooks, Google/Outlook sync, and REST API (`GET https://api.cal.com/v1/schedules?apiKey=$CAL_API_KEY`).

### 4. Intercom -> Chatwoot (`chatwoot/chatwoot`)
- **Repository**: `https://github.com/chatwoot/chatwoot` (23k+ stars)
- **What it does**: Omnichannel customer support (live chat, WhatsApp, email, X) with agent webhooks.

### 5. Notion -> AppFlowy (`AppFlowy-IO/AppFlowy`)
- **Repository**: `https://github.com/AppFlowy-IO/AppFlowy` (57k+ stars)
- **What it does**: Offline-first workspace (Flutter + Rust) with nested pages, Kanban boards, and grid tables without cloud lock-in.

### 6. Asana -> OpenProject (`opf/openproject`)
- **Repository**: `https://github.com/opf/openproject` (9k+ stars)
- **What it does**: Classic and Agile project management, Gantt charts, roadmaps, bug tracking, and resource allocation.

### 7. Wispr Flow -> OpenWhispr (`OpenWhispr/openwhispr`) / Faster-Whisper
- **Repository**: `https://github.com/OpenWhispr/openwhispr` (10.9k+ stars, MIT)
- **What it does**: Global-hotkey speech-to-text dictation (offline local Whisper or BYOK).
- **Python Fast-Path**: `pip install faster-whisper` -> `WhisperModel("base", device="cpu", compute_type="int8")`.

### 8. Semrush -> OpenSEO (`every-app/open-seo`)
- **Repository**: `https://github.com/every-app/open-seo` (26.7k+ stars, MIT)
- **What it does**: Open-source rank tracking, backlink analysis, and site audit dashboard (*Note: live SEO data uses pay-per-use DataForSEO API*).

### 9. Higgsfield -> Open Generative AI (`Anil-matcha/Open-Generative-AI`) & Code-to-Video
- **Repository**: `https://github.com/Anil-matcha/Open-Generative-AI` (33k+ stars, MIT — formerly `Open-Higgsfield-AI`)
- **What it does**: Multi-model studio (600+ models; *cloud video uses paid MuAPI keys*). Pair with local `STUDIO`/`SAMURAI` or Wan 2.1 + ComfyUI for 100% zero-cost local generation.

---

## Viral 4-AI Generative Stack (Najmuddin Suite)

| Paid SaaS Tool | Cost | GitHub Alternative | Repository | Key Capability |
| :--- | :--- | :--- | :--- | :--- |
| **Higgsfield / Runway** | \$15–\$35/mo | **Wan 2.1 / Wan 2.2** | `Wan-Video/Wan2.1` | Open diffusion video (14B & 1.3B) with native prompt adherence |
| **ElevenLabs** | \$22–\$99/mo | **GPT-SoVITS** | `RVC-Boss/GPT-SoVITS` (40k+ stars) | Zero-shot voice cloning from 5s sample |
| **Midjourney** | \$30–\$60/mo | **ComfyUI + FLUX.1** | `comfyanonymous/ComfyUI` | Text-to-image with legible typography and node pipelines |
| **ChatGPT Plus** | \$20/mo | **Ollama** | `ollama/ollama` (120k+ stars) | Local LLM runner (DeepSeek R1, Llama 3.3, Qwen 2.5) on GPU/CPU |
| **Epidemic Sound / Artlist SFX** | \$15–\$25/mo | **earshot + opus-sound-layer + Openverse** | `Leonxlnx/earshot` / `Bodila51/opus-sound-layer` | Local 922-design + 252-film SFX MCP, 1,139 CC0 recordings, zero-key Openverse API |

---

## Dead-Ends, Pitfalls & Verified Fixes

- `[Blindly downloading multi-gigabyte models for simple tasks]` -> `[Runs out of disk and memory]` -> `[Use lightweight fast-path engines first: faster-whisper int8 for audio, Edge-TTS for voice, FFmpeg for screen recording]`.
- `[Hardcoding SaaS webhook tokens in git files]` -> `[Security risk]` -> `[Store all API keys strictly in local gitignored environment config]`.
- `[Running full PyTorch openbmb/VoxCPM2 (2B bfloat16 ~4 GB) on RTX 3050 4 GB Laptop]` -> `[Spills over 3 GB free VRAM into system RAM via PCIe paging (~2.3s/frame = ~24 min per 50s clip)]` -> `[Load on CPU first (load_denoiser=False, optimize=False), quantize base_lm.layers + residual_lm.layers in-memory to 4-bit NF4 via bitsandbytes (compute_dtype=bfloat16), keep AudioVAEV2 in float32, setup_cache(1, 2048, "cuda", bfloat16) -> 2.56 GB VRAM, 3-5 it/s on RTX 3050; or use k2-fsa/OmniVoice / Colab T4]`.
