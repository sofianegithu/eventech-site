#!/usr/bin/env python3
"""Replace legacy header/footer chrome with shared site chrome on static pages."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
HEADER = (ROOT / "content/site-header.html").read_text().strip()
FOOTER = (ROOT / "content/site-footer.html").read_text().strip()

SKIP = {
    "index.html",
    "blog/index.html",
    "blog/ai-events-briefing-december-2026.html",
    "blog/bizzabo-agentic-events-human-approval.html",
    "blog/bizzabo-sponsor-roi-ai-matchmaking.html",
    "blog/jifflenow-ai-meeting-insights-december-release.html",
    "insights/index.html",
}


def patch_html(path: Path) -> str:
    text = path.read_text()
    text = re.sub(r'<link rel="stylesheet" href="(?:\./|\.\./|/)*theme\.css"\s*/>', "", text)
    rel_home = "./home.css" if path.parent == ROOT else "../home.css"
    if "home.css" not in text:
        if path.parent == ROOT:
            text = text.replace(
                '<link rel="stylesheet" href="./styles.css" />',
                f'<link rel="stylesheet" href="./styles.css" />\n  <link rel="stylesheet" href="{rel_home}" />',
            )
        else:
            text = text.replace(
                '<link rel="stylesheet" href="../styles.css" />',
                f'<link rel="stylesheet" href="../styles.css" />\n  <link rel="stylesheet" href="{rel_home}" />',
            )
    text = re.sub(r"<body[^>]*>", '<body class="site-page">', text, count=1)
    text = re.sub(
        r'<div class="noise"[^>]*></div>\s*<div class="cursor-dot"[^>]*></div>\s*',
        "",
        text,
    )
    if re.search(r"<header class=\"nav\">", text):
        text = re.sub(
            r"(?:<a class=\"skip-link\"[^>]*>.*?</a>\s*)?<header class=\"nav\">.*?</header>",
            HEADER,
            text,
            count=1,
            flags=re.S,
        )
    text = re.sub(
        r"<footer class=\"[^\"]+\">.*?</footer>",
        FOOTER,
        text,
        count=1,
        flags=re.S,
    )
    text = text.replace(
        '<meta name="author" content="Sofiane Moudjahed" />',
        '<meta name="author" content="Eventech" />',
    )
    text = re.sub(
        r'<meta name="theme-color" content="[^"]+"\s*/>',
        '<meta name="theme-color" content="#fafafa" />',
        text,
    )
    return text


def main():
    paths = []
    paths.extend(ROOT.glob("*.html"))
    paths.extend((ROOT / "services").glob("*.html"))
    paths.extend((ROOT / "insights").glob("*.html"))
    for path in sorted(paths):
        rel = path.relative_to(ROOT).as_posix()
        if rel in SKIP:
            continue
        path.write_text(patch_html(path))
        print("patched", rel)


if __name__ == "__main__":
    main()