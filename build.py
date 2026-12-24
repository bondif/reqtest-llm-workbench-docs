"""Build dependency-light static documentation for GitHub Pages."""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
SITE = ROOT / "site"
REVISION = "9c6fdeb26e25124ac445dd2778135e8c16b0febc"
NAV = [
    ("index", "Start here", "Purpose, scope, and a route through the documentation"),
    ("quickstart", "Quick start", "Install ReqTest and inspect saved results without inference"),
    ("interface", "Browser workbench", "Requirements, Generate, and Evaluation views"),
    ("cli", "Command line", "Commands and complete example workflows"),
    ("architecture", "Architecture", "Modules, data flow, and extension points"),
    ("data", "Data and artifacts", "Input formats, output schema, manifests, and provenance"),
    ("generation", "Generation methods", "Prompt strategies, retrieval, and inference settings"),
    ("measurement", "Measurement", "Structural proxies, reference gates, mutants, and uncertainty"),
    ("diagnostics", "Diagnostic protocol", "Same-suite diagnostic records, strict execution and assertion evidence"),
    ("benchmarks", "Benchmark adapters", "RESTestBench and RAITG integration boundaries"),
    ("studies", "Saved studies", "Reproduction map and mixed outcomes"),
    ("scoring", "Scoring experiments", "Paired scoring, controlled fixture information and stateful services"),
    ("review", "Failure analysis", "Selected cases and human oracle review"),
    ("development", "Development", "Tests, maintenance, and Pages release process"),
    ("limitations", "Limitations", "Threats to validity and responsible interpretation"),
]


def linkify(html_text: str) -> str:
    return re.sub(r'href="([a-z0-9-]+)\.md(#[a-z0-9-]+)?"',
                  lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', html_text)


def render() -> dict[str, bytes]:
    pages: dict[str, bytes] = {}
    index = []
    for pos, (slug, label, summary) in enumerate(NAV):
        source = CONTENT / f"{slug}.md"
        if not source.is_file():
            raise FileNotFoundError(source)
        body = linkify(markdown.markdown(source.read_text(encoding="utf-8"),
                                          extensions=["fenced_code", "tables", "toc", "sane_lists", "attr_list"],
                                          extension_configs={"toc": {"permalink": True}}))
        nav_items = []
        for name, title, _ in NAV:
            active = " active" if slug == name else ""
            current = ' aria-current="page"' if slug == name else ""
            nav_items.append(f'<a class="nav-link{active}" href="{name}.html"{current}>{html.escape(title)}</a>')
        nav = "\n".join(nav_items)
        prev_link = f'<a href="{NAV[pos-1][0]}.html">← {html.escape(NAV[pos-1][1])}</a>' if pos else "<span></span>"
        next_link = f'<a href="{NAV[pos+1][0]}.html">{html.escape(NAV[pos+1][1])} →</a>' if pos + 1 < len(NAV) else "<span></span>"
        document = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{html.escape(summary, quote=True)}"><title>{html.escape(label)} · ReqTest docs</title>
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/style.css"><script src="assets/site.js" defer></script></head>
<body><a class="skip" href="#content">Skip to content</a><div class="shell">
<aside class="sidebar"><a class="brand" href="index.html"><span class="brand-mark">R</span><span><strong>ReqTest</strong><small>Documentation · v0.2.0</small></span></a>
<label class="search-label" for="site-search">Search documentation</label><input id="site-search" type="search" placeholder="Search the guide" autocomplete="off">
<div id="search-results" class="search-results" hidden></div><nav aria-label="Documentation">{nav}</nav>
<div class="sidebar-foot">Inference only<br><a href="https://github.com/bondif/reqtest-llm-workbench">Software repository ↗</a></div></aside>
<div class="main-wrap"><header class="topbar"><span>PROJECT GUIDE / {html.escape(label.upper())}</span><a href="https://github.com/bondif/reqtest-llm-workbench/tree/{REVISION}">Source revision {REVISION[:7]} ↗</a></header>
<main id="content" class="content">{body}<div class="page-nav">{prev_link}{next_link}</div></main>
<footer>ReqTest documentation · Software version 0.2.0 · Claims reflect saved artifacts, not a general performance guarantee.</footer></div></div></body></html>'''
        pages[f"{slug}.html"] = document.encode("utf-8")
        plain = re.sub(r"<[^>]+>", " ", body)
        index.append({"title": label, "url": f"{slug}.html", "summary": summary,
                      "text": html.unescape(re.sub(r"\s+", " ", plain))})
    pages["search-index.json"] = (json.dumps(index, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    pages[".nojekyll"] = b""
    for name in ("style.css", "site.js", "favicon.svg"):
        pages[f"assets/{name}"] = (ROOT / "assets" / name).read_bytes()
    for image in (CONTENT / "images").iterdir():
        if image.is_file():
            pages[f"images/{image.name}"] = image.read_bytes()
    return pages


def verify_links(pages: dict[str, bytes]) -> None:
    hrefs = re.compile(r'(?:href|src)="([^"]+)"')
    for name, payload in pages.items():
        if not name.endswith(".html"):
            continue
        for target in hrefs.findall(payload.decode("utf-8")):
            prefix = "https://github.com/bondif/reqtest-llm-workbench/"
            if target.startswith((prefix+"tree/", prefix+"blob/")):
                if target[len(prefix):].split("/")[1] != REVISION:
                    raise ValueError(f"Wrong software revision in {name}: {target}")
            if target.startswith(("https://", "http://", "mailto:")):
                continue
            path = target.split("#", 1)[0]
            if path and path not in pages:
                raise ValueError(f"Broken local link in {name}: {target}")
            fragment = target.partition("#")[2]
            if fragment and f'id="{fragment}"'.encode() not in pages[path or name]:
                raise ValueError(f"Missing section in {name}: {target}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify committed site matches source")
    args = parser.parse_args()
    pages = render()
    verify_links(pages)
    if args.check:
        bad = [name for name, payload in pages.items()
               if not (SITE / name).is_file() or (SITE / name).read_bytes() != payload]
        if bad:
            raise SystemExit("Site differs from source: " + ", ".join(bad))
        print(f"Verified {len(NAV)} pages and {len(pages)} generated files")
    else:
        for name, payload in pages.items():
            target = SITE / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
        print(f"Built {len(NAV)} pages in {SITE}")


if __name__ == "__main__":
    main()
