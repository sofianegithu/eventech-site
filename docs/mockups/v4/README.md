# Homepage mockups v4 — company / services positioning

**Branch:** `cursor/homepage-mockups-v4`  
**Scope:** Mockups only. No production changes. PR #2 untouched.

## Strategic shift (per owner)

Eventech is positioned as a **Dubai technology and AI company for the events industry** that builds **custom AI solutions and event tech for clients** (agencies, venues, organisers, brands). Product names appear only in a small **Built by Eventech** strip—not as the hero or main showcase.

## Reference study

Above-fold captures (1440px) in `references/`:

| Site | File |
|------|------|
| Linear | `linear-app-abovefold.png` |
| Vercel | `vercel-abovefold.png` |
| Stripe | `stripe-abovefold.png` |
| Thoughtworks | `thoughtworks-abovefold.png` |
| Akka | `akka-abovefold.png` |
| ElevenLabs | `elevenlabs-abovefold.png` |

**Premium patterns noted:** one strong hero moment, atmospheric or abstract art (not app chrome), sparse above-fold type with display scale, credible proof (logos or concrete outcomes), bento or editorial sections with depth—not empty wireframes.

## Directions

| Direction | HTML | Desktop PNG | Mobile PNG |
|-----------|------|-------------|------------|
| **Stage Noir** (dark cinematic) | `direction-stage-noir.html` | `stage-noir-desktop.png` | `stage-noir-mobile.png` |
| **Gulf Studio** (light premium) | `direction-gulf-studio.html` | `gulf-studio-desktop.png` | `gulf-studio-mobile.png` |

**Preview locally:** from repo root, `python3 -m http.server 8765` → open `/docs/mockups/v4/direction-*.html`

### Stage Noir (plain language)

Dark, stage-lit hero (event atmosphere + light beams, no product UI). Services-first narrative: AI agents, custom apps, platforms, data, consulting; lifecycle use cases; four industries; Discover–Design–Build–Run; why Eventech including Dubai and security; compact **Built by Eventech** chips; **Start a project** → `help@eventech.cloud`.

### Gulf Studio (plain language)

Light sand-and-teal premium studio feel: split hero with venue photography and capability overlay stats; dark trust band; full services grid; numbered use cases; gradient industry band; four-phase process; three “why” pillars; minimal built-by line; ink CTA band.

## Assets

- `assets/mark.svg` — symbol logo mark  
- `assets/hero-stage-dark.jpg`, `hero-venue-light.jpg` — generated hero photography (mockup use)  
- `assets/hero-data-viz-dark.jpg` — unused after critic pass (kept for reference)

## Constraints honored

- Inter only, compact dense type, accessible primary buttons  
- No personal names  
- Contact: `help@eventech.cloud`  
- Dziriyat: **Android / Google Play only** (no iOS)

## Critic pass (honest)

**Better strategic fit than v3** (services company, not product catalog). **Still directional**, not award-final: trust strip uses program-type labels (no licensed client logos), post-hero sections are card-heavy vs Linear/Stripe restraint, typography is single-scale Inter throughout. **Gulf Studio** rated stronger for services positioning; Stage Noir revised to remove hero data-viz panel after review.

**Stopped after one iteration** — awaiting owner pick before production.