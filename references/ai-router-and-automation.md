# Self-Hosted AI Coding Router (`LiteLLM`) & Production `n8n` AI Webhooks

Compact operational reference distilled from official primary docs (`LiteLLM` & `n8n`) and verified local tooling (`2026-12-28`). Runnable router latency/error probe: [`templates/litellm_router_probe.py`](../templates/litellm_router_probe.py).

---

## 1. LiteLLM Proxy — Local-First Multi-Provider Router (Zero Secret Leaks)
- **Why use a local proxy:** unify OpenAI-compatible coding clients behind one loopback gateway (`http://127.0.0.1:4000`) with routing, failover, spend caps, and zero raw provider keys exposed inside client tools.
- **Security Hygiene (Mandatory):**
  - Bind strictly to **`127.0.0.1`** (never `0.0.0.0` on laptops/shared Wi-Fi).
  - Reference **1 official API key per provider** via environment variables (`os.environ/<VAR>`) inside `config.yaml` (do not pool multiple keys for the same provider to bypass rate limits), and keep credentials strictly in gitignored `.env`.
  - Generate scoped **Virtual Keys** (`POST /key/generate` with `models` allowlist + `max_budget`) instead of sharing `LITELLM_MASTER_KEY` with agents or scripts.
- **Minimal `config.yaml` Pattern:**
  ```yaml
  model_list:
    - model_name: coding-fast
      litellm_params:
        model: openai/gpt-4o-mini
        api_key: os.environ/PROVIDER_A_KEY
        rpm: 30
    - model_name: coding-fast
      litellm_params:
        model: openrouter/<provider>/<model>
        api_key: os.environ/OPENROUTER_API_KEY
  router_settings:
    routing_strategy: latency-based-routing  # simple-shuffle | least-busy | cost-based-routing
  fallbacks:
    - { "coding-fast": ["coding-backup"] }
  ```
- **Verify Router Before Trusting It:** run `python -B templates/litellm_router_probe.py --base-url http://127.0.0.1:4000 --model coding-fast --runs 5 --key-env LITELLM_API_KEY` to measure real `p50/p95` latency, HTTP error rate, and fallback readiness (never log raw keys!).
- **Agentic Coding Discipline:** keep human ownership of architecture, contracts, and tests — let agents scaffold/refactor while you verify diffs, benchmarks, and edge cases.

## 2. Production `n8n` AI Agent + Webhook Pattern ("Lead Inbox AI")
Build deterministic guardrails **around** the agent — never trust an autonomous LLM inside a raw public webhook:
1. **Authenticated Ingress:** require Header Auth, Basic Auth, or HMAC signature verification on the Webhook node.
2. **Sanitize & Bound Early:** strip HTML/control noise and truncate long payloads in a Code node *before* calling the LLM (stops token bombing & limits prompt-injection surface). Treat inbound text as untrusted **data**, never instructions.
3. **"Propose Only" + Schema Validator:** have the AI Agent output strict structured JSON (`intent`, `priority`, `draft_reply`, `confidence`). Validate schema, allowlists, and numeric types in a deterministic Code/`If`/`Switch` node before any DB write or outbound message.
4. **Human-in-the-Loop (HITL):** pause high-impact sends/mutations using a **`Wait` node** (callback webhook / Slack / email approval) backed by a `pending` row with unique token + auto-expire timeout.
5. **Cost & Failure Safety:** set **`Max Iterations`** on the Agent node, attach a dedicated **Error Workflow** trigger, modularize tools into sub-workflows, and run self-hosted `n8n` in **Queue Mode (Redis + workers)** under concurrent traffic.

## 3. Clean Skill Packaging Checklist (MIT / Apache-2.0 Ready)
- Modular layout: lean `SKILL.md` (`<100` lines routing) + on-demand `references/*.md` + runnable `templates/` + automated `tests/` + `LICENSE`.
- Zero secrets, zero unverified claims, zero third-party copyrighted files redistributed, and clean `SkillSpector` pass before sharing or selling.

## 4. Official Docs
- [LiteLLM Proxy Docs](https://docs.litellm.ai/docs/proxy/quick_start) · [LiteLLM Routing & Fallbacks](https://docs.litellm.ai/docs/proxy/reliability) · [n8n Docs](https://docs.n8n.io/)
