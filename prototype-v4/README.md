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

App downloads: `APP_IOS` and `APP_ANDROID` in `tools/build-prototype.py` point at the Upacut listings (App Store `id6796833859`, Play `com.vibefam.upacutboxingfitness`). The generator puts the official badges in the footer of every page and in the “Get the app” section on the home, timetable and memberships pages. An empty URL hides that badge.

## Placeholders to fill before launch
[FACEBOOK URL] · membership billing/terms/cancellation · Google Places browser key (`PLACES_KEY`, optional `PLACE_ID`, in `tools/build-prototype.py`; restrict it to teamupacut.com referrers, Maps JavaScript API and Places API (New)). With the key set, R6 loads the live Google rating and the top 4 highest-rated reviews in the browser. Without it, R6 shows the static 4.9 / 13 rating and the hand-picked reviews in `REVIEWS`. Google's terms forbid storing reviews, so they are never baked into the HTML. Using Places content also requires a privacy policy and terms page that reference Google's. Also check in Vibefam that the memberships are visible under "Recurring Packages" (on 1 Dec 2026 the public Packages tab only showed the $20 Casual Class).
