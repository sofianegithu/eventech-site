# Eventech

Marketing site for **Eventech** — a Silicon Valley AI & automation studio founded in 2026 by Sofiane Moudjahed.

## Stack

- Static HTML / CSS / vanilla JS — no build step
- Self-hosted Inter + Instrument Serif (WOFF2, licenses in `assets/fonts/`)
- Warm ivory / charcoal / sage design system; responsive layouts and reduced-motion support
- Lightweight vanilla JS for accessible mobile navigation, scroll reveals, and form states
- Hosted on **Vercel**, custom domain on **Hostinger**, source on **GitHub**
- Contact form: **FormSubmit** → forwards to Hostinger mailbox (`help@eventech.cloud`)
- AI search: **IndexNow** for instant Bing/Yandex indexing

## Local preview

```bash
python -m http.server 5180 --bind 0.0.0.0
# → http://localhost:5180 (or the Arena live preview)
```

## Validate

```bash
python scripts/build-blog.py --check
python scripts/check-site.py
node --check script.js
node --check blog/blog.js
git diff --check
```

The dependency-free site checker validates all HTML pages, local links and assets, anchor targets, and JSON-LD. The contact form retains FormSubmit delivery and includes pending, success, error, and timeout handling. Live email delivery requires the existing FormSubmit configuration; local UI tests do not send real emails.

## Design

The homepage uses a spacious editorial layout with self-hosted typography, a custom vector wireframe artwork, three service cards, a Cuedelta project showcase, approach, FAQ, and contact sections. `theme.css` contains the shared visual tokens, secondary-page refinements, and responsive homepage styles. `styles.css` retains the underlying layouts for the existing editorial and service pages. There are no build dependencies or third-party visual runtime libraries.

## Journal / blog

The public blog is **`/blog/`**, with an RSS feed at **`/blog/feed.xml`**. It covers AI news for the events industry with original commentary, source links, source publication dates, explicit rollout status, and dated editorial review notes. Search and topic filters are progressive enhancements: all articles remain accessible without JavaScript. The former `/insights/` index redirects to the journal; the two original article URLs remain available.

To publish or update an article:

1. Verify the original announcement and its availability claims. Do not treat a planned launch as already shipped.
2. Add metadata and sources to `content/blog.json`.
3. Write the article in `content/posts/<slug>.html`, including source references such as `<a href="#source-1">[1]</a>`. Give each `h2` an `id` for the generated table of contents.
4. Run `python scripts/build-blog.py`. This generates the index, article pages, RSS feed, homepage previews, and blog sitemap entries.
5. Run the validation commands below, review the output, and commit both source and generated files.

```bash
python scripts/build-blog.py --check
python scripts/check-site.py
node --check blog/blog.js
```

This is an editorially maintained blog, not an automatic news scraper or mailing-list service. RSS provides updates without collecting subscriber data. Shared blog navigation and footer templates live in `content/blog-header.html` and `content/blog-footer.html`; visual styles are in `blog/blog.css`.

## Deploy

Merges into `main` auto-deploy through the existing Vercel integration. Push a working branch and open a pull request to `main`, allow the validation workflow and Vercel preview to complete, then merge the PR. Confirm the resulting **Production** deployment is successful in GitHub/Vercel before reporting it as live. No direct push to `main` is necessary.

## Ping search engines (IndexNow)

After every deploy, ping Bing/Yandex/Naver with the updated URLs:

```bash
node scripts/ping-indexnow.js
# or just one URL:
node scripts/ping-indexnow.js https://eventech.cloud/insights/some-new-article.html
```

This requires `node` on PATH. The script reads all URLs from `sitemap.xml` by default.

The IndexNow key file is hosted at `https://eventech.cloud/indexnow-<KEY>.txt`. If you rotate the key, regenerate the key file and update the `KEY` constant in `scripts/ping-indexnow.js`.

## Project structure

```
eventech-site/
├── index.html                                 # home page
├── work.html                                  # selected work (event + creative tech)
├── cuedelta-case-study.html                   # Cuedelta case study
├── 3-work-cuedelta.webp / 4-work-cuedelta.png  # case study image (png = social/OG)
├── about.html                                 # about + founder
├── press.html                                 # press kit / brand assets
├── terms.html                                 # terms & conditions
├── refund.html                                # refund policy
├── services/
│   ├── ai-automation-for-operations.html
│   ├── ai-product-development.html
│   └── custom-ai-systems.html
├── insights/
│   ├── index.html                             # articles hub
│   ├── rag-vs-fine-tuning.html
│   └── why-we-built-eventech.html
├── styles.css                                 # design system
├── script.js                                  # mobile nav, reveal, contact form
├── theme.css                                  # shared visual system + redesigned home
├── assets/                                    # vector artwork, wordmark, local fonts
├── logo.svg / favicon.svg / og-image.svg      # brand assets
├── robots.txt / sitemap.xml / llms.txt        # SEO / AEO
├── scripts/
│   └── ping-indexnow.js                       # IndexNow notifier
└── indexnow-<KEY>.txt                         # IndexNow key verification
```

## Contact

- General: `help@eventech.cloud`
- Press: `press@eventech.cloud`

Form submissions go to FormSubmit, which forwards to the configured Hostinger mailbox.
