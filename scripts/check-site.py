#!/usr/bin/env python3
"""Check static pages, structured data, local assets, links, and anchor targets.

Run from any directory: python scripts/check-site.py
No server or third-party packages required.
"""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = "https://eventech.cloud"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.structured_data = []
        self.current_json = None
        self.h1_count = 0
        self.base = None
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "h1":
            self.h1_count += 1
        if tag == "base":
            assert attrs.get("href") == "/", f"{self.path}: base must be same-origin"
            self.base = attrs["href"]
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.current_json = ""
        for key in ("src", "href"):
            if key in attrs and tag != "base":
                self.links.append(attrs[key])

    def handle_data(self, data):
        if self.current_json is not None:
            self.current_json += data

    def handle_endtag(self, tag):
        if tag == "script" and self.current_json is not None:
            self.structured_data.append(json.loads(self.current_json))
            self.current_json = None


def main():
    paths = sorted(ROOT.glob("*.html"))
    paths += sorted((ROOT / "services").glob("*.html"))
    paths += sorted((ROOT / "insights").glob("*.html"))
    paths += sorted((ROOT / "blog").glob("*.html"))
    pages = {p.relative_to(ROOT).as_posix(): Page(p) for p in paths}
    errors = []
    checked = 0
    for name, page in pages.items():
        if page.h1_count != 1:
            errors.append(f"{name}: expected one h1, got {page.h1_count}")
        for link in page.links:
            base = ORIGIN + (page.base if page.base is not None else "/" + name)
            url = urlsplit(urljoin(base, link))
            if url.scheme not in ("http", "https") or url.netloc != "eventech.cloud":
                continue
            target = unquote(url.path).lstrip("/")
            if not target or target.endswith("/"):
                target += "index.html"
            file = ROOT / target
            if not file.is_file():
                errors.append(f"{name}: missing local target {link}")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                # SVG use elements are references within the current document.
                if link.startswith("#") and unquote(url.fragment) in page.ids:
                    continue
                errors.append(f"{name}: missing anchor {link}")
            checked += 1
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS: {len(pages)} pages; {checked} local links/assets; valid JSON-LD and anchors.")


if __name__ == "__main__":
    main()
