# Build: teamupacut.com — v4 "Red Corner" (custom Astro site, replaces Webflow)

You are building the production website for **Upacut Boxing & Fitness**, a boxing gym in Keilor East, Melbourne, founded in 1986. Its one job: turn local searchers (Keilor East, Niddrie, Airport West, Essendon, Avondale Heights, Melbourne's north-west) into booked classes and memberships through **Vibefam**. It must be distinctive, premium and fast.

## Files in this project (source of truth)
- `index.html`, `timetable.html`, `memberships-pricing.html` + `styles.css` + `app.js`: the working v4 prototype. **Match its design, copy, section order, motion and responsive behaviour.** Port it into Astro components; don't redesign it.
- `BRAND-GUIDE-v4.md`: palette, type, logo, photo treatment, motion, voice and conversion rules. Follow it exactly.
- `assets/`: Upacut's own crest and photos, already processed in the v4 "red survives" treatment (`hero-ring`, `bag-work`, `class-ring`, `crew`, `red-bags`, each `.jpg` + `.webp` + `-800` sizes), `crest.png`/`crest-192.png`/`crest-256.png`, `og-image.jpg` (1200×630), `fonts/` (Archivo variable + JetBrains Mono variable, latin woff2, OFL), `originals/` (unprocessed sources).
- `tools/redkeep.py`: the photo treatment script (Python + Pillow + NumPy) for any new photo.
- `screenshots/`: the prototype at 1440px and 375px (hero + full page), for each page.
- Ignore earlier v2 "Heritage" and v3 "Clean Corner" files if present. v4 replaces them.

## Stack
- **Astro** (latest, `output: 'static'`) + plain CSS with custom properties (port the `:root` tokens from `styles.css`). No Tailwind, no UI framework. Ship `app.js` behaviour as small vanilla scripts (Astro `<script>` in the relevant components).
- Deploy on **Vercel**. Self-host the two variable fonts from `assets/fonts` with `font-display: swap`; preload Archivo. Keep `font-stretch` ranges in the `@font-face` (the width axis is the signature).
- Images through `astro:assets` `<Picture>` (AVIF + WebP, explicit width/height). Hero eager + `fetchpriority="high"`, everything else lazy.
- Performance targets (Lighthouse mobile): **Performance 95+, Accessibility 100, Best Practices 100, SEO 100**. LCP < 2.0s on 4G, CLS < 0.05, no layout shift from fonts or iframes.

## Components to build
`BaseLayout` (head/SEO/JSON-LD/GA4) · `Nav` (transparent over hero → solid black on scroll, red scroll-progress line, mobile "Menu" full-screen overlay with `aria-expanded`) · `NextBell` (live next-class card) · `Ticker` · `SectionHead` (round label + H2 + side) · `FirstClassSteps` · `ClassSpec` · `Timetable` · `VibefamEmbed` · `MembershipChooser` · `PriceTable` · `Bulldog` (crest + rotating text ring + 19/86) · `Gallery` · `Reviews` · `FindUs` (map) · `FAQ` · `FinalBell` · `Footer` · `MobileDock`.

### NextBell logic (port from `app.js`)
- Regular timetable in **Australia/Melbourne** time (use `Intl.DateTimeFormat` with `timeZone: 'Australia/Melbourne'`; never the visitor's local zone): Mon 18:00–19:00; Tue, Wed, Thu 17:30–18:30; Sat 09:00–10:00.
- Show "Today / Tomorrow / Weekday + time" of the next class and a ticking countdown ("06:42:15 until the bell", or "2d 04:10" when more than a day away). During a class show "On now" and time left.
- The same data highlights the next row in the Timetable (red left marker + "Next up" tag, today's day name in red), fills the mobile dock ("Next class · Today 5:30 pm") and the final band ("See you today, 5:30 pm").
- Render a sensible static fallback in HTML (e.g. "Mon–Thu evenings · Sat 9 am") so it works without JS and isn't blank for crawlers; hydrate on the client. Keep the timetable data in one file (`src/data/timetable.ts`) used by NextBell, Timetable, Footer, FAQ and JSON-LD.

### MembershipChooser (port from prototype)
Two segmented controls (`<button aria-pressed>` in a `role="group"` with a label): **How often?** 2× a week / Unlimited; **How long?** 12 months / 6 months. The black result card updates the plan name, the big weekly price, and the detail rows (`aria-live="polite"`). Prices: 2×/12m **$31.99**, 2×/6m **$36.99**, Unlimited/12m **$41.99**, Unlimited/6m **$46.99** per week. Walk-in **$20** row with its own black button. Under it, a static HTML price table with all prices (for SEO and no-JS). "Get this membership" scrolls to the packages widget (`#buy`).

### VibefamEmbed (booking + CRM: all bookings and payments go through Vibefam)
- Classes: `https://bookings.vibefam.com/upacutboxingandfitness/classes#widget`
- Packages: `https://bookings.vibefam.com/upacutboxingandfitness/packages`
- Both URLs allow framing (checked: no X-Frame-Options / frame-ancestors). Markup: black header bar ("Live timetable · book & cancel in Vibefam" + "Open full screen" link), the iframe (`title`, `loading="lazy"`, `allow="payment"`, no border) inside a frame with a reserved `min-height` (classes 900px desktop / 1100px mobile; packages 820/1000) so nothing shifts, a loading label that is removed on iframe `load`, and a footer with a **plain fallback link** to the same URL ("Calendar not showing? Open the booking calendar →"). Never let the embed be the only route to booking.
- Only load an iframe when it is near the viewport (IntersectionObserver with ~600px rootMargin, plus native `loading="lazy"`), so the home page's LCP and TBT stay clean even though it carries both widgets.
- Vibefam's widget calls `startWidgetHeightReporter` (undefined when framed this way). If Vibefam's dashboard provides an official embed snippet/resizer script, use it to auto-size the iframe (listen for its `postMessage` height); otherwise keep the fixed heights above. Note this in the README.
- Where it goes: home R3 (classes) and R4 (packages); `/timetable#book` (classes, first thing after the H1 block); `/memberships-pricing#buy` (packages, after the chooser). Every "Book a class" CTA → `/timetable#book`. Timetable-row "Book" buttons and the NextBell card may link straight to the Vibefam classes URL.
- In Vibefam settings, set the widget accent to `#D0141B` (its default red already sits close) and confirm the memberships are visible under "Recurring Packages" (on 1 Dec 2026 the public "Packages" tab only showed the $20 Casual Class).

## Pages and URLs (keep the existing URLs so rankings carry over)
1. `/`: exactly the prototype order: Nav → Hero (kicker `<p>` "Upacut Boxing & Fitness · Since 1986", then the H1 "Boxing. Keilor East." on two lines (desktop) / three lines "Boxing. / Keilor / East." (mobile, no overflow at 320px), red square on the final full stop only, each line "jabs" in; proof line, primary “3 for $50” + Book a class, NextBell card) → red Ticker → **R1 First class** (4 steps: Book, Park, Glove up, Box; intro-pack CTA) → **R2 The class** (sticky selective-red photo + spec table) → **R3 Timetable** (static rows + classes embed) → **R4 Packs** (red field: class-pack cards, membership chooser, price table, packages embed) → **R5 The bulldog / Since 1986** (crest ring, no founder name) → Gallery → **R6 Reviews** → **R7 Find us** (address, facts, enquiry form, grayscale Google map) → **R8 FAQ** → Final red band → Footer → Mobile dock.
2. `/timetable`: H1 "Boxing classes in Keilor East." (match `timetable.html`): black intro with NextBell, then the classes embed at `#book`, then the regular week rows.
3. `/memberships-pricing`: H1 "Boxing memberships in Keilor East." on the red field (match `memberships-pricing.html`): chooser, price table, packages embed at `#buy`.
4. `/about-us`: build in the R5 style: H1 "Upacut: boxing in Keilor East since 1986", crest ring, gallery (no captions over photos), final band. No founder name, founder/room story blocks or Johnny quote on the page. Short and factual. Invent no history, dates or quotes.
5. `/contact`: H1 "Contact Upacut Boxing & Fitness", the R7 Find us block (address, clickable phone/email, map, parking), class times, FAQ subset, final band.
6. `/privacy-policy`: bone-background text page based on the live policy, corrected and tailored to this site. The operator is Van Der Byl Group Pty Ltd (ACN 698 012 654, ABN 48 698 012 654). Name that company only on this page, never in the footer or elsewhere. Cover the enquiry form, Vibefam bookings, Google Maps and analytics. Contact is info@teamupacut.com. The live page mislabels the ABN as an ACN; label both correctly.
7. `404`: black page, "Wrong corner." H1, red "Book a class" + "Go home" buttons.
- `vercel.json`: 301 `/index.html` → `/`; also 301 any old Webflow paths you find in the live sitemap to their new equivalents. Clean URLs, no trailing slash (`trailingSlash: 'never'` in Astro and `"trailingSlash": false` in Vercel).
- Nav links on the real site go to pages (`/timetable`, `/memberships-pricing`, `/about-us`, `/contact`); "First class" goes to `/#first-class`.

## Content (use exactly; anything in [BRACKETS] is a placeholder: keep it visibly marked with the `.ph` style and list it in LAUNCH-CHECKLIST.md)
- Name: Upacut Boxing & Fitness. Address: Unit 7/22 Disney Ave, Keilor East VIC 3033. Founded 1986. Do not put a founder name or a company name in the footer, JSON-LD, or anywhere except the privacy policy. Footer line is "Keilor East's boxing gym, since 1986." The company, named only in the privacy policy, is Van Der Byl Group Pty Ltd (ACN 698 012 654, ABN 48 698 012 654).
- Classes: Group Boxing, all levels, 60 min, coached. Mon 6:00–7:00 pm; Tue–Thu 5:30–6:30 pm; Sat 9:00–10:00 am. Fri and Sun rest days. (Matches Vibefam on 1 Dec 2026.)
- Class packs, edited only in `PACKS`: Casual Class $20 (valid 1 week), Introduction pack 3 classes $50 (valid 1 year; the primary call to action for new people), 10 Class Pass $180 (valid 3 months; one class on us versus casual). Membership weekly prices live only in `MEMBERSHIPS` (currently the previous figures). Do not print billing or membership-cancellation placeholders. If a longer plan is cheaper per week, say "save more on a longer plan".
- Cancel bookings up to 1 hour before. Free parking front and rear.
- Phone **0430 306 707** (`tel:+61430306707`, JSON-LD `+61 430 306 707`), everywhere. Email **info@teamupacut.com**. Instagram https://www.instagram.com/upacutboxing/. Facebook **[FACEBOOK URL]** (hide until supplied).
- Gloves: first-timers can borrow a pair ("No gloves? Borrow a pair from us."). Class format: full-size ring, rows of heavy bags, pads, weighted equipment, strength and conditioning, cardio.
- Upacut member app (Vibefam white-label): App Store `https://apps.apple.com/au/app/upacut/id6796833859` and Google Play `https://play.google.com/store/apps/details?id=com.vibefam.upacutboxingfitness`. Official “Download on the App Store” (preferred black badge, first) and “Get it on Google Play” badges in the footer on every page, plus a “Get the app” section on `/` (after the timetable), `/timetable` and `/memberships-pricing`. Each badge opens in a new tab with `rel="noopener"`. Hide a badge if its URL is empty.
- Reviews: live from Google via the Maps JavaScript API Places library (`Place.fetchFields` with `rating`, `userRatingCount`, `reviews`, `googleMapsURI`). Load it client-side only when R6 nears the viewport, and never store or pre-render review content (Places API terms). Show the top 4 by rating (2×2 grid), newest first on ties. Each card shows the stars, the full review text, the author's avatar, name (linked to their profile), the relative date and a "View on Google" link to the review. Add the "Google Maps" text attribution under the cards. Fallback without a key or on error: the static rating block (4.9 / 13), "Read them on Google", and the hand-picked reviews in `REVIEWS` (word for word, author name linked to their profile when a URL is given). Key: `PUBLIC_GOOGLE_PLACES_KEY`, a browser key restricted to teamupacut.com referrers. The privacy policy must reference Google's Privacy Policy and Terms.
- Never mention: free trial, kids memberships, personal training, women's-only classes, a fighter membership, "no lock-in", "no contract", or "commitment". "From beginners to fighters" describes who trains here, not a product. Never use the phrase "old school". Avoid: elite, transform, beast mode, smash, no excuses, journey, grind, unleash.

## SEO and tracking (non-negotiable)
- Unique keyword-led `<title>` and meta description per page. Home: "Boxing Gym Keilor East | Upacut Boxing & Fitness · Since 1986". Timetable: "Boxing Classes Keilor East | Timetable & Booking | Upacut". Memberships: "Boxing Memberships & Prices Keilor East | Upacut". (Descriptions are in the prototype `<head>`s.)
- Exactly one H1 per page. `<html lang="en-AU">`. Absolute canonical on every page (`https://teamupacut.com/...`, no trailing-slash mismatch). Full Open Graph + Twitter card (og:url, og:image `assets/og-image.jpg` 1200×630, og:locale en_AU).
- **JSON-LD on every page:** `ExerciseGym` with name, url, logo, image, telephone (+61 format, once confirmed), email, full `PostalAddress` (streetAddress "Unit 7/22 Disney Ave", addressLocality "Keilor East", addressRegion "VIC", postalCode "3033", addressCountry "AU"), `geo` (-37.7328453, 144.8556985), `foundingDate` 1986, no `founder` field, `openingHoursSpecification` matching class times, `priceRange`, `areaServed` (the five suburbs), `sameAs` (Instagram, Facebook when supplied, Google Maps listing). Separate **`FAQPage`** JSON-LD on pages with an FAQ, matching the visible answers word for word (leave out any answer that still contains a placeholder). The prototype `index.html` has a working example; generate both from the shared data files.
- Google Maps listing (link + "Directions"): https://www.google.com/maps/place/Upacut+Boxing+and+Fitness/@-37.7328453,144.8556985,17z/data=!3m2!1e3!4b1!4m6!3m5!1s0x6ad65eb96937ffd9:0x31bdd211ae617eb5!8m2!3d-37.7328453!4d144.8556985!16s%2Fg%2F11dfhxqcgb. Embed map grayscale via CSS filter, lazy, with the crest/address placeholder behind it.
- `@astrojs/sitemap` → `sitemap-index.xml`; `public/robots.txt` allowing all and referencing the sitemap.
- Identical NAP (name, address, phone) in the footer of every page. All phones `tel:`, all emails `mailto:`. **No `href="#"` anywhere.** No links to accounts that don't exist.
- Mention nearby suburbs honestly ("a few minutes from Niddrie, Airport West, Essendon and Avondale Heights"). No fake suburb pages.
- **GA4** from env var `PUBLIC_GA4_ID`, loaded after `load` (non-blocking); render nothing if empty. **Search Console** verification meta from `PUBLIC_GSC_VERIFICATION`; render nothing if empty. GA4 events via the prototype's `data-ga` attributes: `book_click` (every book/buy button incl. dock, NextBell, timetable rows), `call_click`, `email_click`, `vibefam_fallback`. Send `location` from `data-loc`.

## Accessibility and quality
- Skip link, visible 2px focus ring, keyboard-usable menu/chooser/FAQ (native `<details>`), `aria-pressed` on chooser buttons, `aria-live` on the result, descriptive alt text (reuse the prototype's), decorative images `alt=""`, contrast ≥ 4.5:1 for text (tokens in the brand guide are checked).
- `prefers-reduced-motion: reduce` disables the jab, stretch, ticker, crest spin, image settle and smooth scroll.
- CSS scroll-driven animations (`animation-timeline: view()`) only inside `@supports`, so unsupported browsers show the final state. Never hide content behind JS animations.
- No horizontal scroll at 320px. Use `overflow-x: clip` on sections (the width animation briefly makes headings wider) and `minmax(0,1fr)` grid tracks.
- Mobile dock (< 1080px): fixed bottom, black: "Next class / Today 5:30 pm", round Call button (tel:), red "Book" → `/timetable#book`. Pad the body by the dock height and respect `env(safe-area-inset-bottom)`.

## Done when
- All pages build and match the prototype screenshots at 375px and 1440px. Every page has the dock on mobile and a Book CTA in view.
- Lighthouse mobile hits the targets on `/`, `/timetable` and `/memberships-pricing` (the iframes must not hurt LCP/CLS).
- Rich Results Test passes ExerciseGym + FAQPage with no errors. Sitemap and robots.txt are live.
- `grep -ri` for: old school, elite, transform, beast mode, kids, personal training, women's-only, lock-in, free trial returns nothing in `src/`.
- `LAUNCH-CHECKLIST.md` lists every bracketed placeholder with file and line, plus: set Vibefam widget colour and check Recurring Packages are public; add `PUBLIC_GA4_ID` and `PUBLIC_GSC_VERIFICATION` in Vercel; connect teamupacut.com (apex primary, www → apex, http → https); submit the sitemap in Search Console; set the Google Business Profile website link to https://teamupacut.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp.
- README covers local dev, env vars, Vercel deploy, the domain switch, how to re-run `tools/redkeep.py` for new photos, and the Vibefam embed notes.
