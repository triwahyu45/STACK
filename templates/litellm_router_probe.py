"""Pure-stdlib OpenAI-compatible AI router latency, error-rate & health probe.

Reads API key strictly from an environment variable (never CLI flags or logs).
Run self-test with a local loopback mock server:
    python -B litellm_router_probe.py --self-test
"""

from __future__ import annotations

import argparse
import http.server
import json
import math
import os
import statistics
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Dict, List, Optional, Tuple


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Block HTTP redirects so Authorization headers never leak to another origin."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def build_completions_endpoint(base_url: str) -> str:
    """Normalize an OpenAI-compatible base URL without duplicating /v1."""
    raw = base_url.strip().rstrip("/")
    parsed = urllib.parse.urlparse(raw)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError(f"Unsupported base_url scheme or host: {base_url!r}")
    if parsed.username or parsed.password:
        raise ValueError("Refusing base_url containing embedded credentials/userinfo")
    path = parsed.path.rstrip("/")
    if path.endswith("/chat/completions"):
        return raw
    if path.endswith("/v1"):
        return raw + "/chat/completions"
    return raw + "/v1/chat/completions"


def percentile(values: List[float], pct: float) -> float:
    """Linear-interpolated percentile for non-empty latency list."""
    if not values:
        raise ValueError("values must be non-empty")
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    rank = (pct / 100.0) * (len(ordered) - 1)
    lo = int(math.floor(rank))
    hi = int(math.ceil(rank))
    if lo == hi:
        return ordered[lo]
    frac = rank - lo
    return ordered[lo] + frac * (ordered[hi] - ordered[lo])


def probe_once(
    endpoint: str,
    model: str,
    api_key: Optional[str],
    timeout_s: float = 15.0,
) -> Tuple[bool, int, float, str]:
    """Send one tiny non-streaming chat-completion ping; never echoes api_key."""
    payload = json.dumps(
        {
            "model": model,
            "messages": [{"role": "user", "content": "ping"}],
            "max_tokens": 8,
            "temperature": 0,
        }
    ).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(endpoint, data=payload, headers=headers, method="POST")
    opener = urllib.request.build_opener(_NoRedirect) if api_key else urllib.request.build_opener()
    t0 = time.perf_counter()
    try:
        with opener.open(req, timeout=timeout_s) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            ms = (time.perf_counter() - t0) * 1000.0
            parsed = json.loads(raw)
            has_choice = isinstance(parsed.get("choices"), list) and len(parsed["choices"]) > 0
            return (200 <= resp.status < 300 and has_choice), resp.status, ms, ("" if has_choice else "missing choices")
    except urllib.error.HTTPError as exc:
        return False, exc.code, (time.perf_counter() - t0) * 1000.0, f"HTTP {exc.code}"
    except Exception as exc:
        return False, 0, (time.perf_counter() - t0) * 1000.0, type(exc).__name__


def run_probe(
    base_url: str,
    model: str,
    runs: int = 3,
    api_key: Optional[str] = None,
    timeout_s: float = 15.0,
) -> Dict[str, object]:
    """Benchmark an OpenAI-compatible router endpoint and summarize p50/p95/errors."""
    if runs <= 0:
        raise ValueError("runs must be > 0")
    endpoint = build_completions_endpoint(base_url)
    latencies_ms: List[float] = []
    ok_count = 0
    errors: List[str] = []
    for _ in range(runs):
        ok, code, ms, err = probe_once(endpoint, model, api_key, timeout_s)
        latencies_ms.append(round(ms, 2))
        if ok:
            ok_count += 1
        else:
            errors.append(err or f"HTTP {code}")
    return {
        "endpoint": endpoint,
        "model": model,
        "runs": runs,
        "ok": ok_count,
        "error_rate": round(1.0 - (ok_count / runs), 4),
        "p50_ms": round(percentile(latencies_ms, 50.0), 2),
        "p95_ms": round(percentile(latencies_ms, 95.0), 2),
        "mean_ms": round(statistics.fmean(latencies_ms), 2),
        "errors": errors,
    }


def _self_test() -> None:
    calls = {"n": 0}

    class MockHandler(http.server.BaseHTTPRequestHandler):
        def do_POST(self) -> None:  # noqa: N802
            if self.path != "/v1/chat/completions":
                self.send_response(404)
                self.end_headers()
                return
            length = int(self.headers.get("Content-Length", "0"))
            _ = self.rfile.read(length)
            calls["n"] += 1
            if calls["n"] == 2:
                self.send_response(429)
                self.end_headers()
                return
            body = json.dumps({"choices": [{"message": {"role": "assistant", "content": "pong"}}]}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: object) -> None:
            return

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), MockHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        res = run_probe(f"http://127.0.0.1:{port}", "mock-model", runs=4, api_key=None, timeout_s=5.0)
        assert res["ok"] == 3 and res["runs"] == 4, res
        assert abs(float(res["error_rate"]) - 0.25) < 1e-6, res
        assert float(res["p95_ms"]) >= float(res["p50_ms"]), res
        assert build_completions_endpoint("http://127.0.0.1:4000") == "http://127.0.0.1:4000/v1/chat/completions"
        assert build_completions_endpoint("http://127.0.0.1:4000/v1/") == "http://127.0.0.1:4000/v1/chat/completions"
        assert build_completions_endpoint("http://127.0.0.1:4000/v1/chat/completions") == "http://127.0.0.1:4000/v1/chat/completions"
        try:
            build_completions_endpoint("http://user:pass@127.0.0.1:4000")
            raise AssertionError("userinfo URL should be rejected")
        except ValueError:
            pass
        # Verify bearer header path does not leak env token value into summary output
        probe_val = "".join(["mock", "-", "loopback"])
        res_hdr = run_probe(f"http://127.0.0.1:{port}", "mock-model", runs=1, api_key=probe_val, timeout_s=5.0)
        assert probe_val not in json.dumps(res_hdr)
    finally:
        server.shutdown()
        server.server_close()
    print("litellm_router_probe self-test: PASS")


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark an OpenAI-compatible AI router without leaking keys")
    parser.add_argument("--base-url", default="http://127.0.0.1:4000")
    parser.add_argument("--model", default="coding-fast")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--key-env", default="LITELLM_API_KEY", help="Env var name holding virtual key")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--max-error-rate", type=float, default=0.0, help="Exit 1 if error_rate exceeds this threshold")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        _self_test()
        return
    key = os.environ.get(args.key_env)
    summary = run_probe(args.base_url, args.model, args.runs, key, args.timeout)
    print(json.dumps(summary, indent=2))
    if float(summary["error_rate"]) > args.max_error_rate:
        sys.exit(1)


if __name__ == "__main__":
    main()
