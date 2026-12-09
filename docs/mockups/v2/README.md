# Eventech homepage mockups — v2 exploration

**Status:** Design exploration only. Not wired to production. PR #2 remains open and unmerged.

**How to preview locally:** from repo root, `python3 -m http.server 8765` and open:

- `/docs/mockups/v2/direction-obsidian-grid.html`
- `/docs/mockups/v2/direction-gulf-signal.html`
- `/docs/mockups/v2/direction-infra-light.html`

## Team review summary

- **Brand / visual** defined three distinct art directions (palette, hero, nav, product layout).
- **UX / conversion** set CTA hierarchy, above-fold message, and contact placement per direction.
- **Motion** documented intended scroll/hover behavior for a future build (not shown in PNGs).
- **Critic** flagged must-fix items baked into copy: explicit events + hospitality + consumer line, Dziriyat visibility, Inter-only compact type, symbol-led lockup.

---

## Direction A — Obsidian Grid

![Obsidian Grid desktop](obsidian-grid-desktop.png)

![Obsidian Grid mobile](obsidian-grid-mobile.png)

**Description:** A dark, Linear-inspired control-surface homepage: fine grid backdrop, cool blue accent on graphite cards, and a monospace-leaning ops panel beside a tight headline that names events, hospitality, and consumer work in one breath. Navigation is a slim sticky bar with a filled primary button; products appear as three equal columns with dividers (CueDelta, Quotano, Dziriyat with a Play chip). The page feels like infrastructure software for production teams — fast, precise, and credible for agency operators who live in timelines and approvals.

---

## Direction B — Gulf Signal

![Gulf Signal desktop](gulf-signal-desktop.png)

![Gulf Signal mobile](gulf-signal-mobile.png)

**Description:** A warm Framer-style editorial layout on sand paper: floating pill navigation, gold and teal accents used sparingly, and a dark poster column that lists the product stack with chevrons. Products scroll as tall asymmetric cards (production, procurement, consumer) with Dziriyat linking to Google Play. The tone is Dubai-premium and hospitality-forward — less devtool, more venue and experience brand — while keeping Inter at a compact 12–13px scale and symbol + wordmark lockup.

---

## Direction C — Infra Light

![Infra Light desktop](infra-light-desktop.png)

![Infra Light mobile](infra-light-mobile.png)

**Description:** A white Vercel/OpenAI documentation-style page: centered hero, command-row product list, dual black/outline CTAs, then a dense comparison table plus three proof tiles with placeholder screenshots. Contact is a checklist band and a solid black mailto button. It optimizes for scanability and RFP-style clarity — buyers can compare CueDelta, Quotano, and Dziriyat in seconds — with `help@eventech.cloud` in the header and footer.

---

**Next step:** Sofiane selects one direction; only then should production `index.html` / `home.css` work begin on a new implementation branch.