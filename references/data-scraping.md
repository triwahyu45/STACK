# Free Local-First Web Data & Scraping Stack

Zero-SaaS data extraction toolkit respecting rate limits, `robots.txt`, and zero CAPTCHA/paywall bypass:

| Target Type | Best Free Local Tool | Notes |
| :--- | :--- | :--- |
| **Static HTML / Docs / Blogs** | `httpx` + `trafilatura` or `BeautifulSoup4` | Fast, low memory, clean Markdown/article extraction |
| **JS-Rendered SPAs & Public Feeds** | Python **Playwright (`chromium.launch(headless=True)`)** | Handles hydration cleanly without visible Chrome popups |
| **LLM-Ready Site Crawling** | **Crawl4AI** (`pip install crawl4ai`) | Free local replacement for Firecrawl; outputs clean Markdown + structured JSON |
| **Public Media Metadata & Subtitles** | **`yt-dlp --no-download --dump-json`** | Strip UTF-8 BOM before `json.loads()` on Windows |
| **GitHub Repos & Issues** | **`gh api`** (official CLI) | Authenticated higher rate limits, zero HTML scraping |

- **Hygiene Rules**: Always throttle concurrency (`<= 2–4` requests/sec), honor `robots.txt`/ToS, never attempt to bypass logins/CAPTCHAs, and delete temporary scratch dumps after extraction.
