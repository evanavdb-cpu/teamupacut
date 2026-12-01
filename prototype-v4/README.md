# Upacut v4 — "Red Corner" (Cursor pack)

The free-rein direction for teamupacut.com: a black-and-white world where only Upacut red survives, a live "next bell" countdown that always points to the next class, and Vibefam classes + memberships embedded on the page.

## What's in here
| Path | What it is |
|---|---|
| `CURSOR-PROMPT-v4.md` | **Paste this into Cursor.** Complete, self-contained Astro + Vercel build spec (pages, components, Vibefam, SEO, GA4/GSC, accessibility, done-when). |
| `BRAND-GUIDE-v4.md` | The v4 brand system: idea, signature devices, palette, type, logo, photo treatment, motion, voice. |
| `index.html`, `timetable.html`, `memberships-pricing.html` | Working prototype pages with live Vibefam embeds. |
| `styles.css`, `app.js` | Prototype design tokens/styles and behaviour (next-class countdown, membership chooser, nav, GA4 hooks). |
| `assets/` | Upacut's own crest + photos in the "red survives" treatment (`.jpg`/`.webp`, `-800` sizes), `og-image.jpg`, `fonts/` (Archivo + JetBrains Mono, self-hosted, OFL), `originals/`. |
| `tools/redkeep.py` | Photo treatment script for new photos: `python3 tools/redkeep.py in.jpg assets/name 1400`. |
| `tools/build-prototype.py` | Regenerates the three prototype HTML pages (edit copy here, then run). |
| `screenshots/` | 1440px desktop and 375px mobile, hero + full page, for each prototype page. |

## Use it in Cursor
1. Create a new folder/project in Cursor and unzip `upacut-v4-cursor.zip` into it.
2. Open Agent, attach or reference `CURSOR-PROMPT-v4.md`, and say: "Build this." It points the agent at the prototype, brand guide and assets.
3. Preview: `npm run dev`. When it looks right, deploy to Vercel and add `PUBLIC_GA4_ID` and `PUBLIC_GSC_VERIFICATION`.

## Preview the prototype on its own
From this folder: `python3 -m http.server 8080`, then open http://localhost:8080 (the Vibefam iframes need http, not file://).

## Placeholders to fill before launch
[OFFICIAL PHONE] · [OFFICIAL EMAIL] · [FACEBOOK URL] · membership billing/terms/cancellation · gloves & wraps for first-timers · class format · Google rating/review count (4.9 from 12, verify) · real reviews (word for word, with permission) · a short Johnny quote (with permission). Also check in Vibefam that the memberships are visible under "Recurring Packages" (on 1 Dec 2026 the public Packages tab only showed the $20 Casual Class).
