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

App downloads: `APP_IOS` and `APP_ANDROID` in `tools/build-prototype.py` point at the Upacut listings (App Store `id6796833859`, Play `com.vibefam.upacutboxingfitness`). The generator puts the official badges under “Download our app” in the footer of every page, and in the “Get the app” section on the home, timetable and memberships pages. An empty URL hides that badge.

## Placeholders to fill before launch
[FACEBOOK URL] · recurring membership weekly prices, billing method and membership cancellation (`MEMBERSHIPS` in `tools/build-prototype.py`; the site does not state billing or membership cancellation until those are confirmed) · Web3Forms access key (steps below) · Google Places browser key (`PLACES_KEY`, optional `PLACE_ID`, in `tools/build-prototype.py`; restrict it to teamupacut.com referrers, Maps JavaScript API and Places API (New)). With the key set, R6 loads the live Google rating and the top 4 highest-rated reviews in the browser. Without it, R6 shows the static 4.9 / 13 rating and the hand-picked reviews in `REVIEWS`. Google's terms forbid storing reviews, so they are never baked into the HTML. The privacy policy references Google's Privacy Policy and Terms. App Store and Google Play URLs are already set.

## Enquiry form (Web3Forms)
The contact block on the homepage posts to [Web3Forms](https://web3forms.com), a hosted form endpoint for static sites. Submissions are emailed to the address that created the access key. There is no server to run. To remove the form later, set `SHOW_ENQUIRY_FORM = False` in `tools/build-prototype.py` and regenerate.

1. Open https://web3forms.com and enter **info@teamupacut.com**.
2. Create the free access key. It arrives by email to that address.
3. The access key is already set in `prototype-v4/tools/build-prototype.py` (`WEB3FORMS_ACCESS_KEY`). To rotate it, replace that value and regenerate.
4. If the Web3Forms dashboard has an allowed-domains setting, limit the key to `teamupacut.com`.
5. From `prototype-v4/`, run `python3 tools/build-prototype.py`.
6. Send a test enquiry and confirm it arrives at info@teamupacut.com.

Until step 3, the form is on the page but a submit tells the visitor to email or call instead of posting a placeholder key. Spam protection is Web3Forms' `botcheck` honeypot plus their filter. The phone, email and Instagram sit beside the form.
