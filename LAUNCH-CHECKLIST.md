# Launch checklist — teamupacut.com (v4 Red Corner)

Complete every item before cutting DNS / announcing the new site.

## Bracketed placeholders (`.ph`)

| Placeholder | Where | Action |
| --- | --- | --- |
| `[OFFICIAL PHONE]` | Nav, Find us, FAQ intro, Footer, Mobile dock (`src/data/site.ts` → `phoneDisplay` / `phoneTel`; components that read `SITE`) | Confirm one number (old site 0430 306 707 vs Google 0438 005 556). Set display + `tel:+61…` everywhere. Add to JSON-LD `telephone`. |
| `[OFFICIAL EMAIL]` | Find us, Footer (`src/data/site.ts`) | Confirm address. Set `mailto:` + JSON-LD `email`. Privacy page currently lists `info@teamupacut.com` from the live policy — align if different. |
| `[FACEBOOK URL]` | Not rendered (hidden until supplied). `SITE.facebook` in `src/data/site.ts` | Add URL; include in `sameAs` and a footer/social link. |
| `[CONFIRM: gloves & wraps to borrow or buy]` | Home R1 step 03 — `src/components/FirstClassSteps.astro` | Confirm first-timer glove/wrap policy; replace `.ph` text. |
| `[CONFIRM class format]` | Home R2 spec table — `src/components/ClassSpec.astro` | Confirm pads/bags/conditioning detail; replace `.ph`. |
| `[CONFIRM billing & terms]` | Membership chooser result — `src/components/MembershipChooser.astro` | Confirm billing/terms copy. |
| `[CONFIRM membership terms & cancellation]` | Packages embed footers — home + `/memberships-pricing` (`VibefamEmbed` `footerNoteHtml`) | Confirm terms/cancellation copy. |
| `[CONFIRM whether first-timers can borrow or buy them on the day]` | FAQ “What should I bring?” — `src/data/faq.ts` (omitted from FAQPage JSON-LD while marked) | Same as gloves/wraps; then include in FAQ JSON-LD. |
| `[VERIFY at launch]` | Reviews rating line — `src/components/Reviews.astro` / `SITE.reviews.verified` | Re-check Google 4.9 / 12 reviews; set `verified: true` and drop `.ph`. |
| Johnny quote | Hidden until `SITE.johnnyQuote` is set — `src/components/Bulldog.astro` | Supply word-for-word quote with permission, or leave hidden. |
| Review cards | Hidden until `SITE.reviews.cards` has real reviews — `src/components/Reviews.astro` | Add only real Google reviews with permission. |

## Vibefam

- [ ] Widget accent colour `#D0141B`
- [ ] Recurring Packages visible on the public Packages tab (not only $20 Casual Class)
- [ ] Cancel window still 1 hour before class

## Analytics & Search Console

- [ ] Set `PUBLIC_GA4_ID` in Vercel
- [ ] Set `PUBLIC_GSC_VERIFICATION` in Vercel
- [ ] Confirm `data-ga` events fire (`book_click`, `call_click`, `email_click`, `vibefam_fallback`)

## Domain & listings

- [ ] Connect teamupacut.com (apex primary, www → apex, http → https)
- [ ] Submit `https://teamupacut.com/sitemap-index.xml` in Search Console
- [ ] Google Business Profile website → `https://teamupacut.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp`
- [ ] Rich Results Test: ExerciseGym + FAQPage on `/` and `/contact`

## Content bans (must stay clean in `src/`)

`grep -ri` should return nothing for: old school, elite, transform, beast mode, kids, personal training, women's-only, lock-in, free trial.

## Performance smoke

- [ ] Lighthouse mobile on `/`, `/timetable`, `/memberships-pricing`: Perf 95+, A11y/BP/SEO 100; LCP < 2s; CLS < 0.05
- [ ] No horizontal scroll at 320px; mobile dock present; Book CTA in view on every page
