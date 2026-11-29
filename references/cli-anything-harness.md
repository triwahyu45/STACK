# CLI-Anything — No-MCP Software Control & GUI-to-CLI Harness (`HKUDS/CLI-Anything`)

Distilled from [`HKUDS/CLI-Anything`](https://github.com/HKUDS/CLI-Anything) (Apache-2.0). Turns desktop GUI software into agent-native CLIs with **zero MCP token overhead**, stateful REPL + one-shot subcommands, `--json` output, undo/redo, and real backend execution.

---

## 1. Fast Path — Pre-Built Harnesses via `CLI-Hub`

Before building from scratch, check if a community harness already exists:

```bash
pip install cli-anything-hub
cli-hub search <app>
cli-hub info <app>      # MANDATORY: inspect source repo & license first
cli-hub install <app>
```

> **Pre-Install Safety Rule**: Always run `cli-hub info <app>` and verify the source repository and license before executing `cli-hub install <app>` (especially for third-party community registry entries outside the main `HKUDS/CLI-Anything` monorepo).

Notable pre-built targets matching a 3D / creator / robotics / dev workflow:
- **3D & CAD**: `blender`, `freecad`, `3MF`, `cloudcompare`, `godot`, `renderdoc`
- **Creative, Video & Audio**: `gimp`, `inkscape`, `krita`, `audacity`, `kdenlive`, `shotcut`, `obs-studio`, `live2d`, `comfyui`, `musescore`, `videocaptioner`
- **Docs, Diagrams & Ops**: `libreoffice`, `drawio`, `mermaid`, `obsidian`, `n8n`, `ollama`, `notebooklm`, `pm2`, `zotero`

---

## 2. The 7-Phase GUI-to-CLI Harness SOP (When No MCP or Harness Exists)

Use this procedure whenever you need an agent to control a local GUI app cleanly without fragile screen-clicking:

1. **Phase 1 — Codebase & Data-Model Analysis**:
   - Identify the real backend engine and project file format (XML, JSON, SQLite, binary).
   - Map GUI actions/menus to backend functions, existing sub-CLIs (`ffmpeg`, `melt`, `FreeCADCmd`, `blender -b`), and the app's undo/redo command pattern.
2. **Phase 2 — Dual-Mode CLI Architecture (Python `click`)**:
   - Support **both** one-shot subcommands (pipelines/scripts) and a **stateful REPL** (multi-step editing).
   - Group commands cleanly (`project`, domain operations, `export`, `config`, `session`/`undo`/`redo`).
   - Support `--json` everywhere so agents parse structured output deterministically without regex-scraping human tables.
3. **Phase 3 — Implementation (`utils/<app>_backend.py`)**:
   - Start with the project-file data layer, add read-only `probe`/`info` commands first, then mutation commands.
   - Wrap the **real software executable** via `shutil.which()` + `subprocess.run()` with clear install errors if missing.
4. **Phase 4–6 — Unit + Real-Backend E2E Verification**:
   - Write unit tests for data-model/session/undo logic AND real E2E tests that invoke the actual installed binary and verify real output artifacts (e.g., probe rendered video frames, audio RMS/LUFS, PDF/PNG integrity, or STEP/GLB geometry).
5. **Phase 6.5 — Self-Describing `SKILL.md`**:
   - Ship a concise `SKILL.md` documenting command groups, `--json` contracts, and verification checks so any agent can operate the CLI autonomously on first read.
6. **Phase 7 — Installable Package**:
   - Expose a clean console entry point (`pyproject.toml`) so it runs globally with zero MCP server boot cost.

---

## 3. Non-Negotiable Harness Principles

- **Use the Real Software — Never Reimplement It**: Build valid native project files (e.g., `.blend`, `.FCStd`, `.odf`, `.mlt`, `.svg`), then invoke the real app's headless engine to render/export.
- **CLI-First Over Permanent MCPs**: Pair with `RAZOR` (`lean` mode) — a local CLI with `--help` and `--json` consumes **0 system-prompt tokens** when idle, unlike permanent MCP servers.
- **Truthful Output Verification**: Never claim an export succeeded based solely on exit code `0` — verify the generated artifact's file size, format metadata, or rendered preview.
