#!/usr/bin/env python3
"""Find local-first open source alternatives from an offline catalog."""

import argparse
from dataclasses import asdict, dataclass
import json
import re

LICENSE_NOTE = (
    "MIT, Apache-2.0, BSD-2-Clause, and BSD-3-Clause are permissive; retain applicable notices. "
    "GPL-3.0 and AGPL-3.0 are copyleft families (use the exact SPDX -only or -or-later identifier). "
    "GPL obligations can apply when distributing covered software; AGPL adds a source-offer "
    "requirement for network users of a modified version. Check the linked license and component notices."
)
PERMISSIVE = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "PostgreSQL", "CC0-1.0"}


@dataclass(frozen=True)
class Entry:
    name: str
    category: str
    license: str
    license_url: str
    use: str

    @property
    def permissive(self):
        return self.license in PERMISSIVE


def entry(name, category, license_id, source, use):
    return Entry(name, category, license_id, "https://github.com/" + source, use)


# Each source points to the upstream license used for the catalog entry.
CATALOG = (
    entry("Audacity", "video-audio", "GPL-3.0-only", "audacity/audacity/blob/master/LICENSE.txt", "Audio recording, editing and restoration; Audition alternative"),
    entry("LosslessCut", "video-audio", "GPL-2.0-only", "mifi/lossless-cut/blob/master/LICENSE", "Quick video and audio trimming without re-encoding"),
    entry("Shotcut", "video-audio", "GPL-3.0-only", "mltframework/shotcut/blob/master/COPYING", "Video editing, transitions and export; Adobe Premiere alternative"),
    entry("CadQuery", "3d-cad", "Apache-2.0", "CadQuery/cadquery/blob/master/LICENSE", "Scripted parametric CAD and STEP exports"),
    entry("FreeCAD", "3d-cad", "LGPL-2.1-or-later", "FreeCAD/FreeCAD/blob/main/LICENSE", "Parametric mechanical design; Fusion 360 alternative"),
    entry("Godot", "3d-cad", "MIT", "godotengine/godot/blob/master/LICENSE.txt", "Interactive 3D scenes and game engine; Unity alternative"),
    entry("Playwright", "scraping-browser", "Apache-2.0", "microsoft/playwright/blob/main/LICENSE", "Browser testing, rendering and page data extraction"),
    entry("Requests", "scraping-browser", "Apache-2.0", "psf/requests/blob/main/LICENSE", "Local HTTP client for API and HTML retrieval"),
    entry("Scrapy", "scraping-browser", "BSD-3-Clause", "scrapy/scrapy/blob/master/LICENSE", "Structured crawling and web scraping pipelines"),
    entry("Ansible", "automation", "GPL-3.0-or-later", "ansible/ansible/blob/devel/COPYING", "Provisioning and configuration automation"),
    entry("Invoke", "automation", "BSD-2-Clause", "pyinvoke/invoke/blob/main/LICENSE", "Python task runner for local project automation"),
    entry("just", "automation", "CC0-1.0", "casey/just/blob/master/LICENSE", "Local command runner for repeatable project tasks"),
    entry("Keycloak", "auth-db", "Apache-2.0", "keycloak/keycloak/blob/main/LICENSE.txt", "Self-hosted identity, SSO and OAuth; Auth0 alternative"),
    entry("PocketBase", "auth-db", "MIT", "pocketbase/pocketbase/blob/master/LICENSE.md", "Embedded database, auth and file storage; Firebase alternative"),
    entry("PostgreSQL", "auth-db", "PostgreSQL", "postgres/postgres/blob/master/COPYRIGHT", "Relational SQL database and vector extension host"),
    entry("Matomo", "analytics", "GPL-3.0-or-later", "matomo-org/matomo/blob/6.x-dev/LICENSE", "Self-hosted web analytics; Google Analytics alternative"),
    entry("Superset", "analytics", "Apache-2.0", "apache/superset/blob/master/LICENSE.txt", "Self-hosted business intelligence and dashboards"),
    entry("Umami", "analytics", "MIT", "umami-software/umami/blob/master/LICENSE", "Self-hosted website analytics and usage dashboards"),
    entry("Gitleaks", "security", "MIT", "gitleaks/gitleaks/blob/master/LICENSE", "Local secret scanning and repository hygiene"),
    entry("Trivy", "security", "Apache-2.0", "aquasecurity/trivy/blob/main/LICENSE", "Container and dependency security inventory"),
    entry("Caddy", "security", "Apache-2.0", "caddyserver/caddy/blob/master/LICENSE", "Local web server and TLS reverse proxy"),
    entry("llama.cpp", "ai-llm", "MIT", "ggml-org/llama.cpp/blob/master/LICENSE", "Local LLM inference and quantized GGUF models"),
    entry("Ollama", "ai-llm", "MIT", "ollama/ollama/blob/main/LICENSE", "Local language model runtime and API"),
    entry("whisper.cpp", "ai-llm", "MIT", "ggml-org/whisper.cpp/blob/master/LICENSE", "Local speech recognition and transcription"),
)
CATEGORIES = tuple(sorted({item.category for item in CATALOG}))


def lookup(query="", category=None, permissive_only=False):
    terms = re.findall(r"[\w+]+", query.casefold())
    results = []
    for item in CATALOG:
        if category is not None and item.category != category:
            continue
        if permissive_only and not item.permissive:
            continue
        searchable = " ".join((item.name, item.category, item.license, item.use)).casefold()
        if all(term in searchable for term in terms):
            results.append(item)
    return sorted(results, key=lambda item: (item.category, item.name.casefold()))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="")
    parser.add_argument("--category", type=lambda value: value.casefold().replace("/", "-"),
                        choices=CATEGORIES)
    parser.add_argument("--permissive-only", action="store_true")
    parser.add_argument("--list-categories", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    report = {"license_note": LICENSE_NOTE}
    if args.list_categories:
        report["categories"] = CATEGORIES
    else:
        report["results"] = [{**asdict(item), "permissive": item.permissive}
                             for item in lookup(args.query, args.category, args.permissive_only)]
    if args.json:
        print(json.dumps(report))
    else:
        print(LICENSE_NOTE)
        if args.list_categories:
            print("\n".join(CATEGORIES))
        elif report["results"]:
            for item in report["results"]:
                print(f"{item['name']} [{item['category']}, {item['license']}] {item['use']}")
                print(f"  {item['license_url']}")
        else:
            print("No matches.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
