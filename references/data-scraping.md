# Free Local-First Web Data & Scraping Stack

Zero-SaaS data extraction toolkit respecting rate limits, `robots.txt`, and zero CAPTCHA/paywall bypass:

| Target Type | Best Free Local Tool | Notes |
| :--- | :--- | :--- |
| **Static HTML / Docs / Blogs** | `httpx` + `trafilatura` or `BeautifulSoup4` | Fast, low memory, clean Markdown/article extraction |
| **JS-Rendered SPAs & Public Feeds** | Python **Playwright (`chromium.launch(headless=True)`)** | Handles hydration cleanly without visible Chrome popups |
| **LLM-Ready Site Crawling** | **Crawl4AI** (`pip install crawl4ai`) | Free local replacement for Firecrawl; outputs clean Markdown + structured JSON |
| **Public Media Metadata & Subtitles** | **`yt-dlp --no-download --dump-json`** | Strip UTF-8 BOM before `json.loads()` on Windows |
| **GitHub Repos & Issues** | **`gh api`** (official CLI) | Authenticated higher rate limits, zero HTML scraping |
| **Authorized Backend API Client Gen** | **`reverse-api-engineer`** (`kalil0321/reverse-api-engineer`, MIT, ~12.1K★) | Records authorized browser traffic (HAR/CDP) and emits typed API clients (`Python/TS/JS/Go/...`) so integrations stay resilient to UI redesigns (`uv tool install reverse-api-engineer`) |

- **Hygiene Rules**: Always throttle concurrency (`<= 2–4` requests/sec), honor `robots.txt`/ToS, never attempt to bypass logins/CAPTCHAs/Cloudflare challenges, review generated API clients before running, and delete temporary scratch dumps/HAR files (may hold session cookies!) after extraction.
