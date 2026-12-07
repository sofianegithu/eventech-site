#!/usr/bin/env python3
"""Build Eventech's static journal, RSS feed, sitemap entries, and homepage teaser.

Edit content/blog.json and content/posts/<slug>.html, then run this script.
Use --check in CI to fail when committed pages are out of date. No dependencies.
"""
import argparse
import calendar
import json
import math
import re
from datetime import date, datetime, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = "https://eventech.cloud"
DATA = json.loads((ROOT / "content/blog.json").read_text())
POSTS = sorted(DATA["posts"], key=lambda p: p["published"], reverse=True)
HEADER = (ROOT / "content/blog-header.html").read_text()
FOOTER = (ROOT / "content/blog-footer.html").read_text()
TITLE = "The Eventech Journal — AI news for the events industry"
DESCRIPTION = "What AI is changing in the events industry. Source-linked news, product updates, and practical analysis for event teams, agencies, and organizers."


def pretty_date(value):
    d = date.fromisoformat(value)
    return f"{d.day} {calendar.month_abbr[d.month]} {d.year}"


def href(post):
    return post.get("url", f'/blog/{post.get("slug", "")}.html')


def read_time(post):
    body = (ROOT / f'content/posts/{post["slug"]}.html').read_text()
    return max(1, math.ceil(len(re.sub(r"<[^>]+>", " ", body).split()) / 200))


def art(post):
    kind = post["art"]
    if kind == "orbit":
        drawing = '<img src="/assets/intelligence-form.svg" width="640" height="620" alt="" loading="lazy" />'
    elif kind == "flow":
        drawing = '<svg viewBox="0 0 500 300"><path d="M90 150h320M250 65v170"/><rect x="48" y="108" width="84" height="84" rx="42"/><rect x="208" y="108" width="84" height="84" rx="9"/><rect x="368" y="108" width="84" height="84" rx="42"/><path d="m235 151 10 10 20-23M159 141l9 9-9 9M322 141l9 9-9 9"/><circle cx="250" cy="65" r="7"/><circle cx="250" cy="235" r="7"/></svg>'
    elif kind == "match":
        drawing = '<svg viewBox="0 0 500 300"><circle cx="205" cy="150" r="85"/><circle cx="295" cy="150" r="85"/><circle cx="205" cy="150" r="65"/><circle cx="295" cy="150" r="65"/><circle cx="205" cy="150" r="45"/><circle cx="295" cy="150" r="45"/><path d="M80 150h340M250 35v230"/><circle cx="250" cy="150" r="7"/></svg>'
    else:
        drawing = '<svg viewBox="0 0 500 300"><path d="m250 38 105 59v110l-105 57-105-57V97zM145 97l105 59 105-59M250 156v108M197 67l105 59v110M303 67l-105 59v110M145 151l105 59 105-59"/><circle cx="250" cy="156" r="8"/></svg>'
    return f'<div class="j-art j-art--{kind}" aria-hidden="true"><span>{escape(post["label"])}</span>{drawing}<span class="j-art__foot">EVENTECH / FIELD NOTES <b>↗</b></span></div>'


def card(post, teaser=False):
    meta = f'<time datetime="{post["published"]}">{pretty_date(post["published"])}</time> · {read_time(post)} min read' if "published" in post else "From the archive"
    return f'''<article class="j-card" data-category="{escape(post['category'])}">
      <a class="j-card__art-link" href="{href(post)}" tabindex="-1" aria-hidden="true">{art(post)}</a>
      <div class="j-card__meta"><span>{escape(post['category'])}</span><span>{meta}</span></div>
      <h3><a href="{href(post)}">{escape(post['title'])}</a></h3>
      <p>{escape(post['description'])}</p>
      <a class="s-text-link" href="{href(post)}" aria-label="Read: {escape(post['title'], quote=True)}">Read the story <span aria-hidden="true">↗</span></a>
    </article>'''


def page(title, description, path, main, schema, extra=""):
    jsonld = json.dumps(schema, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}" />
<meta name="theme-color" content="#f8f7f3" /><meta name="color-scheme" content="light" />
<link rel="canonical" href="{ORIGIN}{path}" />
<meta property="og:type" content="{'article' if path.endswith('.html') else 'website'}" />
<meta property="og:title" content="{escape(title, quote=True)}" /><meta property="og:description" content="{escape(description, quote=True)}" />
<meta property="og:url" content="{ORIGIN}{path}" /><meta property="og:site_name" content="Eventech" />
<meta property="og:image" content="{ORIGIN}/og-image.svg" /><meta property="og:image:alt" content="Eventech — Intelligence, engineered" />
<meta name="twitter:card" content="summary_large_image" /><meta name="twitter:title" content="{escape(title, quote=True)}" />
<meta name="twitter:description" content="{escape(description, quote=True)}" /><meta name="twitter:image" content="{ORIGIN}/og-image.svg" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="stylesheet" href="/styles.css" /><link rel="stylesheet" href="/theme.css" /><link rel="stylesheet" href="/blog/blog.css" />
<link rel="alternate" type="application/rss+xml" title="Eventech Journal" href="/blog/feed.xml" />
<link rel="preload" as="font" type="font/woff2" crossorigin href="/assets/fonts/inter-latin-400-normal.woff2" />
{extra}<script type="application/ld+json">{jsonld}</script>
</head><body class="studio-home journal-page"><a class="skip-link" href="#main">Skip to content</a>
{HEADER}<main id="main">{main}</main>{FOOTER}<script src="/script.js" defer></script><script src="/blog/blog.js" defer></script>
</body></html>
'''


def listing():
    featured = POSTS[0]
    all_posts = POSTS + DATA["archive"]
    categories = list(dict.fromkeys(p["category"] for p in all_posts))
    buttons = ''.join(f'<button type="button" data-filter="{escape(c)}" aria-pressed="false">{escape(c)}</button>' for c in categories)
    main = f'''<section class="j-hero s-container"><p class="s-eyebrow"><span class="status-dot"></span>The Eventech Journal</p>
      <div class="j-hero__line"><h1>New intelligence.<br><em>Real-world perspective.</em></h1><p>AI is changing the events industry.<br>We follow what matters, question the hype,<br>and bring it back to the work.</p></div>
      <div class="j-dateline"><span>NEWS · PRODUCT UPDATES · PRACTICAL ANALYSIS</span><span>Latest editorial update / {pretty_date(DATA['updated'])}</span></div></section>
      <section class="s-container j-featured" aria-labelledby="featured-title"><a href="{href(featured)}" class="j-featured__visual" tabindex="-1" aria-hidden="true">{art(featured)}</a>
      <div class="j-featured__body"><p class="s-eyebrow">The latest briefing / {pretty_date(featured['published'])}</p><h2 id="featured-title"><a href="{href(featured)}">{escape(featured['title'])}</a></h2><p>{escape(featured['description'])}</p><a class="s-text-link" href="{href(featured)}">Read the briefing <span aria-hidden="true">↗</span></a><span class="j-featured__note">Source-linked. Independently interpreted. Always human-centred.</span></div></section>
      <section class="s-container j-stories" aria-labelledby="stories-heading"><div class="j-stories__heading"><h2 id="stories-heading">On our radar.</h2><a class="s-text-link" href="/blog/feed.xml">Follow via RSS <span aria-hidden="true">↗</span></a></div>
      <div class="j-controls" hidden><div class="j-filters" role="group" aria-label="Filter articles by topic"><button type="button" data-filter="all" aria-pressed="true">All stories</button>{buttons}</div><label class="j-search"><span class="sr-only">Search articles</span><input type="search" placeholder="Search the journal" id="journal-search" /></label></div>
      <p class="j-result-count sr-only" role="status" aria-live="polite"></p><div class="j-grid">{''.join(card(p) for p in all_posts)}</div>
      <div class="j-empty" hidden><h3>No stories found.</h3><p>Try another topic or a different search.</p><button type="button" id="journal-reset" class="s-text-link">Clear filters ↗</button></div></section>
      <aside class="s-container j-editorial"><span class="s-eyebrow">A note on our coverage</span><p>We link to original announcements, distinguish available features from planned releases, and separate vendor claims from our analysis. Articles are dated snapshots, not a live news feed. Our existing engineering and studio writing stays in the archive.</p><a class="s-text-link" href="mailto:help@eventech.cloud">Suggest a story or correction ↗</a></aside>'''
    schema = {"@context":"https://schema.org", "@type":"Blog", "name":"The Eventech Journal", "url":ORIGIN+"/blog/", "description":DESCRIPTION, "inLanguage":"en", "publisher":{"@type":"Organization","name":"Eventech","url":ORIGIN}, "blogPost":[{"@type":"BlogPosting","headline":p["title"],"url":ORIGIN+href(p),"datePublished":p["published"]} for p in POSTS]}
    return page(TITLE, DESCRIPTION, "/blog/", main, schema)


def article(post):
    body = (ROOT / f'content/posts/{post["slug"]}.html').read_text()
    headings = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = ''.join(f'<a href="#{id_}">{escape(title)}</a>' for id_, title in headings)
    sources = ''.join(f'<li id="source-{i}"><a href="{escape(s["url"], quote=True)}">{escape(s["title"])} ↗</a><span>{escape(s["publisher"])} · Published {pretty_date(s["date"])}</span></li>' for i,s in enumerate(post["sources"],1))
    related = [p for p in POSTS if p["slug"] != post["slug"]][:2]
    main = f'''<header class="s-container j-article-head"><a class="s-text-link" href="/blog/">← Back to the journal</a><p class="s-eyebrow">{escape(post['category'])} / News &amp; analysis</p><h1>{escape(post['title'])}</h1><p class="j-deck">{escape(post['description'])}</p><div class="j-byline"><span>By Eventech editorial</span><span><time datetime="{post['published']}">{pretty_date(post['published'])}</time> · {read_time(post)} min read</span></div></header>
      <div class="s-container j-article-art">{art(post)}</div><div class="s-container j-reading-layout"><aside class="j-toc"><p class="s-eyebrow">In this story</p><nav aria-label="Table of contents">{toc}<a href="#sources">Sources &amp; editorial note</a></nav><a class="s-text-link" href="/blog/feed.xml">Follow via RSS ↗</a></aside>
      <article class="j-prose">{body}<section class="j-sources" id="sources" aria-labelledby="sources-title"><h2 id="sources-title">Sources &amp; editorial note</h2><p>Source review: {pretty_date(post['updated'])}. Product details and rollout plans are attributed to the publishers below. Eventech’s recommendations are editorial analysis, not independent product testing or a vendor endorsement. Availability may change after publication.</p><ol>{sources}</ol><p>Something changed? <a href="mailto:help@eventech.cloud">Send a correction</a>.</p></section><div class="j-article-cta"><h2>Make the useful part work for your team.</h2><p>We build thoughtful AI systems for real event operations.</p><a class="s-button" href="/#contact">Talk to Eventech <span aria-hidden="true">↗</span></a></div></article></div>
      <section class="s-container j-related" aria-labelledby="related-heading"><div class="j-stories__heading"><h2 id="related-heading">Keep exploring.</h2><a class="s-text-link" href="/blog/">All stories ↗</a></div><div class="j-grid j-grid--two">{''.join(card(p) for p in related)}</div></section>'''
    schema={"@context":"https://schema.org","@graph":[{"@type":"BlogPosting","headline":post["title"],"description":post["description"],"datePublished":post["published"],"dateModified":post["updated"],"mainEntityOfPage":ORIGIN+href(post),"image":ORIGIN+"/og-image.svg","author":{"@type":"Organization","name":"Eventech editorial","url":ORIGIN+"/about.html"},"publisher":{"@type":"Organization","name":"Eventech","url":ORIGIN},"articleSection":post["category"],"inLanguage":"en","citation":[s["url"] for s in post["sources"]]},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":ORIGIN+"/"},{"@type":"ListItem","position":2,"name":"Journal","item":ORIGIN+"/blog/"},{"@type":"ListItem","position":3,"name":post["title"],"item":ORIGIN+href(post)}]}]}
    extra=f'<meta property="article:published_time" content="{post["published"]}" /><meta property="article:modified_time" content="{post["updated"]}" />'
    return page(post["title"]+" | Eventech Journal",post["description"],href(post),main,schema,extra)


def rss():
    def rfc(value):
        return format_datetime(datetime.fromisoformat(value).replace(tzinfo=timezone.utc),usegmt=True)
    items=''.join(f'<item><title>{xml_escape(p["title"])}</title><link>{ORIGIN}{href(p)}</link><guid isPermaLink="true">{ORIGIN}{href(p)}</guid><description>{xml_escape(p["description"])}</description><category>{xml_escape(p["category"])}</category><pubDate>{rfc(p["published"])}</pubDate></item>' for p in POSTS)
    return f'''<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>The Eventech Journal</title><link>{ORIGIN}/blog/</link><description>{xml_escape(DESCRIPTION)}</description><language>en</language><lastBuildDate>{rfc(DATA['updated'])}</lastBuildDate><atom:link href="{ORIGIN}/blog/feed.xml" rel="self" type="application/rss+xml" />{items}</channel></rss>\n'''


def outputs():
    result = {"blog/index.html":listing(),"blog/feed.xml":rss()}
    for p in POSTS:
        assert re.fullmatch(r"[a-z0-9-]+",p["slug"]), "Unsafe slug"
        assert p["published"] <= p["updated"] <= DATA["updated"], "Invalid editorial dates"
        assert all(s["date"] <= p["updated"] for s in p["sources"]), "Source after review date"
        result[f'blog/{p["slug"]}.html'] = article(p)
    assert len({p["slug"] for p in POSTS}) == len(POSTS), "Duplicate slug"
    home = (ROOT / "index.html").read_text()
    teaser = '<!-- BLOG:START -->\n<section class="s-section j-home" aria-labelledby="home-journal-title"><div class="s-container"><div class="j-stories__heading"><div><p class="s-eyebrow">04 / The Eventech Journal</p><h2 id="home-journal-title">A clearer view of what’s next.</h2></div><a class="s-text-link" href="/blog/">Explore the journal ↗</a></div><div class="j-grid">'+''.join(card(p,True) for p in POSTS[:3])+'</div></div></section>\n<!-- BLOG:END -->'
    if '<!-- BLOG:START -->' in home:
        home = re.sub(r'<!-- BLOG:START -->.*?<!-- BLOG:END -->',lambda _:teaser,home,flags=re.S)
    else:
        home = home.replace('    <section class="s-section s-faq"', teaser+'\n    <section class="s-section s-faq"',1)
        if '<!-- BLOG:START -->' not in home:
            # Formatting-independent insertion before the FAQ section.
            home = re.sub(r'(<section\s+class="s-section s-faq")',lambda m:teaser+'\n'+m.group(1),home,count=1)
    assert '<!-- BLOG:START -->' in home, "Homepage insertion point missing"
    if 'href="/blog/blog.css"' not in home:
        home = home.replace('</head>','  <link rel="stylesheet" href="/blog/blog.css" />\n</head>')
    result['index.html'] = home
    sitemap = (ROOT / 'sitemap.xml').read_text()
    sitemap = re.sub(r'\s*<url>\s*<loc>https://eventech\.cloud/blog/.*?</url>', '', sitemap, flags=re.S)
    entries = ''.join(f'  <url><loc>{ORIGIN}{path}</loc><lastmod>{DATA["updated"]}</lastmod><changefreq>{"weekly" if path=="/blog/" else "monthly"}</changefreq><priority>0.8</priority></url>\n' for path in ['/blog/']+[href(p) for p in POSTS])
    result['sitemap.xml'] = sitemap.replace('</urlset>', '').rstrip() + '\n\n' + entries + '</urlset>\n'
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    stale=[]
    for path,content in outputs().items():
        dest=ROOT/path
        if args.check:
            if not dest.exists() or dest.read_text()!=content:
                stale.append(path)
        else:
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_text(content)
    if stale:
        raise SystemExit('Generated files out of date: '+', '.join(stale)+'\nRun python scripts/build-blog.py')
    print(f'{"Checked" if args.check else "Built"} {len(POSTS)} articles, journal index, RSS feed, homepage teaser, and sitemap.')


if __name__=='__main__':
    main()
