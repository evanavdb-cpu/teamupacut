# teamupacut.com — Upacut Boxing & Fitness (v4 Red Corner)

Production static site for **Upacut Boxing & Fitness** (Keilor East, Melbourne). Built with Astro from the `prototype-v4/` design package. Bookings and payments go through **Vibefam**.

## Stack

- [Astro](https://astro.build) (`output: 'static'`, `trailingSlash: 'never'`)
- Plain CSS with `:root` tokens (`src/styles/global.css`) — no Tailwind / UI framework
- Vanilla client scripts (`src/scripts/app.ts`) for NextBell, nav, membership chooser, Vibefam lazy-load, GA4 clicks
- Deploy: **Vercel** (`vercel.json`)

## Local development

```bash
npm install
npm run dev
```

Build and preview:

```bash
npm run build
npm run preview
```

Requires Node ≥ 22.23.4.

## Environment variables

Set in `.env` locally and in the Vercel project:

| Variable | Purpose |
| --- | --- |
| `PUBLIC_GA4_ID` | Google Analytics 4 measurement ID. Loaded after `window` `load`. Omit or leave empty to render no GA. |
| `PUBLIC_GSC_VERIFICATION` | Google Search Console verification meta content. Omit to render nothing. |

Copy `.env.example` if present. Never commit secrets.

## Pages

| URL | Page |
| --- | --- |
| `/` | Home (full Red Corner story) |
| `/timetable` | Classes + Vibefam booking embed |
| `/memberships-pricing` | Chooser, prices, packages embed |
| `/about-us` | Since 1986 / bulldog |
| `/contact` | Find us + FAQ subset |
| `/privacy-policy` | Privacy policy (carried from live site) |
| `404` | “Wrong corner.” |

## Vibefam embeds

- Classes: `https://bookings.vibefam.com/upacutboxingandfitness/classes#widget`
- Packages: `https://bookings.vibefam.com/upacutboxingandfitness/packages`

Both allow framing. `VibefamEmbed` reserves a fixed `min-height` (classes 900/1100, packages 820/1000 by default) so CLS stays low, lazy-loads the iframe `src` with `IntersectionObserver` (~600px rootMargin) plus native `loading="lazy"`, and always shows a plain fallback link.

Vibefam’s widget calls `startWidgetHeightReporter`, which is undefined when framed this way. If Vibefam’s dashboard later provides an official embed / resizer `postMessage` script, wire it in `VibefamEmbed` to auto-size; until then keep the fixed heights.

In Vibefam settings: set widget accent to `#D0141B`, and confirm Recurring Packages are public (as of 1 Dec 2026 the public Packages tab only showed the $20 Casual Class).

## Photo treatment (`tools/redkeep.py`)

New gym photos should use the same “red survives” treatment as `prototype-v4/assets/`.

```bash
# Needs Python 3 + Pillow + NumPy
python tools/redkeep.py path/to/source.jpg --out src/assets/images/name
```

See `prototype-v4/BRAND-GUIDE-v4.md` and `tools/redkeep.py` for the pipeline. Keep originals under `prototype-v4/assets/originals/` (or a private originals folder) and commit processed jpg/webp (+ `-800` sizes as needed). Site images used by `astro:assets` live in `src/assets/images/`.

## Vercel deploy + domain switch

1. Import this repo in Vercel; framework preset Astro (or build `npm run build`, output `dist`).
2. Add `PUBLIC_GA4_ID` and `PUBLIC_GSC_VERIFICATION`.
3. Connect **teamupacut.com** with apex as primary, `www` → apex, http → https.
4. After DNS cutover: submit `https://teamupacut.com/sitemap-index.xml` in Search Console; set the Google Business Profile website to `https://teamupacut.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp`.
5. Walk `LAUNCH-CHECKLIST.md` before announcing the switch.

`vercel.json` sets `trailingSlash: false` and 301s `/index.html` → `/`.

## Prototype reference

`prototype-v4/` on `main` is the design source of truth (HTML/CSS/JS + screenshots). Do not delete it. Port changes into Astro components rather than redesigning.

## Licence notes

Self-hosted fonts (Archivo, JetBrains Mono) are OFL. Brand photography and crest belong to Upacut / Sfyris Enterprises Pty Ltd.
