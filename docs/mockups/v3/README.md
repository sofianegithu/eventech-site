# Eventech homepage mockups — v3 (premium exploration)

**Mockups only.** No production changes. PR #2 remains open and unmerged.

## Reference study

Above-fold captures and notes live in `references/` (Linear, Vercel, Framer, Stripe, Aleph, Visit Dubai, Anthropic substitute). Patterns: single hero sculpture (UI or motif), logo strip, bento sections, gradient depth, tight display type, product chrome owned by the marketing page.

## Product assets

| Asset | Source |
|--------|--------|
| `cuedelta-ui.png` | Live CueDelta marketing site |
| `cuedelta-dashboard.webp` | Repo product shot |
| `quotano-ui.png` | Rendered procurement dashboard mock (`quotano-dashboard.html`) — Quotano repo was not public |
| `dziriyat-play.png` | Google Play listing screenshot |

## Directions (pick one for implementation)

### 1. Nocturne (`direction-nocturne.html`)

**Description:** A dark cinematic homepage in the spirit of Linear and Stripe: near-black canvas, orange rim light, and a single owned browser frame showcasing the **CueDelta dashboard** (not third-party marketing chrome). Sections include a credibility strip for agency/hospitality/venue focus, three full product bands with real UI captures, a filled 3×2 bento platform grid, gradient industry panels, factual proof tiles, and a saturated CTA band. Type is compact Inter with a large display headline and solid button contrast (white on dark, dark on light).

| Desktop | Mobile |
|---------|--------|
| `nocturne-desktop.png` | `nocturne-mobile.png` |

### 2. Gulf Horizon (`direction-gulf-horizon.html`)

**Description:** A light Gulf-premium homepage closer to Visit Dubai and Framer: sand and sky gradients, teal/gold accents, and a hero that pairs editorial copy with an **Eventech-framed CueDelta** window. A dark trust band leads into an asymmetric product showcase (CueDelta hero UI, Quotano matrix, Dziriyat Play capture), white full-bleed platform bento, industry panels, proof row, and split CTA/footer. Same product facts, **Dziriyat Android / Google Play only**, contact `help@eventech.cloud`.

| Desktop | Mobile |
|---------|--------|
| `gulf-horizon-desktop.png` | `gulf-horizon-mobile.png` |

## Honest bar check

These are **directional comps** with real UI captures — stronger than v2 wireframes, but **not** yet Awwwards/Linear-final without a second art-directed pass (unified screenshot masking, partner logo strip, one dominant hero story). Sofiane should choose **Nocturne** or **Gulf Horizon** before any production build.

## Preview

```bash
python3 -m http.server 8765
# /docs/mockups/v3/direction-nocturne.html
# /docs/mockups/v3/direction-gulf-horizon.html
```