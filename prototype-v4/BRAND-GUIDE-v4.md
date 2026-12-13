# Upacut Boxing & Fitness — v4 brand guide: "Red Corner"

v4 is the free-rein direction. v2 (Heritage) leaned on sepia and boxing history; v3 (Clean Corner) was restrained, activewear-minimal. **v4 keeps v3's clarity but gives Upacut a signature it can own: a black-and-white world where only Upacut red survives.** The red bags, the red gloves on the crest, the red marker on the next class, the red price field. If it's red, it's Upacut, and red is where you book.

## 1. The idea in one line
**"Boxing. Keilor East."** Say what we are and where we are, as big as the screen allows. It's the search people type, it's the H1, and nobody else in the north-west owns it this plainly. The red square full stop at the end is the full brand mark in miniature.

- **Headline / H1:** Boxing. Keilor East. (two lines, "Keilor East" on line two; red square on the final full stop only)
- **Kicker above it:** Upacut Boxing & Fitness · Since 1986.
- **Secondary coach line (social/captions only):** "Hands up." Never as a headline.
- **Proof line:** One-hour classes for every level, from beginners to fighters. A welcoming room, 40 years strong. New here: 3 classes for $50.
- **The bulldog:** the crest is the hero character. It's on the wall above the ring, on every bag and in the footer. It's how we tell the 1986 story without making the site a museum.

## 2. Signature devices (what makes v4 recognisable)
1. **Only the red survives.** Every photo is black and white *except* the reds (bags, gloves, crest). This is a real photo treatment, not a filter, built from Upacut's own photos. Script: `tools/redkeep.py` (settings in §6).
2. **The next bell.** A live card that always knows the next class (Melbourne time): "Today 5:30 pm · 06:42:15 until the bell · Book this class". It appears in the hero, on /timetable, in the mobile dock ("Next class Today 5:30 pm · Book") and in the closing band ("See you today, 5:30 pm"). It turns the timetable into a reason to book now.
3. **Rounds.** Sections are numbered like a fight card: R1 First class, R2 The class, R3 Timetable, R4 Memberships, R5 The bulldog, R6 Reviews, R7 Find us, R8 Questions. Small mono label, red "R" number.
4. **The jab.** Headlines use a variable-width font. On load and as they scroll into view they snap from wide to condensed, like a punch landing. Off for users who prefer reduced motion.
5. **The red field.** Memberships sit on a full red section: two questions ("How often? How long?"), one price. The closing band is red too. Nowhere else.

## 3. Palette
| Token | Hex | Use |
|---|---|---|
| `--black` | `#0A0A0A` | Main canvas, hero, class, bulldog, footer, dock |
| `--coal` | `#151515` | Raised surfaces on black |
| `--bone` | `#F1EEE7` | Light sections (First class, Reviews, FAQ) |
| `--white` | `#FFFFFF` | Timetable and Find us (keeps embeds clean) |
| `--red` (Upacut Red) | `#D0141B` | Book/buy buttons, next-class marker, red field sections, step numbers, ticker |
| `--red-deep` | `#A50F15` | Pressed states, rules on red |
| `--steel` | `#8C8B87` | Labels on black (5.8:1) |
| `--ash` | `#5E5C57` | Secondary text on bone/white (5.6:1) |
| `--line` / `--line-dark` | `#D9D5CC` / `rgba(255,255,255,.14)` | Hairlines |

Rules: white on red is 5.5:1 (AA for all text). Black on red only at large sizes (headlines ≥ 24px). Buttons on a red field are **black**; everywhere else the primary button is **red**. Never put red text on black for body copy.

Section rhythm (home): black hero → red ticker → bone → black → white → **red** → black → black gallery → bone → white → bone → **red** close → black footer.

## 4. Typography (2 families, self-hosted, variable)
- **Archivo** (variable: weight 100–900, width 62–125%). One family does everything:
  - Display: 900, width 62%, UPPERCASE, line-height 0.8–0.86. Hero H1 `clamp(96px, 11.6vw, 200px)`, line-height 0.82, two lines on desktop ("Boxing." / "Keilor East."), three on mobile at 29vw ("Boxing." / "Keilor" / "East."); H2 `clamp(60px, 9.4vw, 150px)`; H3 30–44px.
  - Body: 400 at 100% width, 17px/1.55 (16px mobile). Lede 18–22px.
  - Buttons: 800, width 85%, 15px uppercase, +0.06em.
- **JetBrains Mono** 400–700: labels, round numbers, times, countdowns, captions. 11–13px UPPERCASE, +0.14em. Countdown digits 700, tabular.
- Files: `assets/fonts/archivo-var-latin.woff2`, `assets/fonts/jetbrains-mono-var-latin.woff2` (both SIL OFL). Preload Archivo.

## 5. Logo
- The existing round bulldog crest (`assets/crest.png`, transparent outside the circle). Don't redraw, recolour, outline, stretch or crop. Get a vector made before print.
- Web lockup: crest 44px + "UPACUT" in Archivo 900/62% + mono sub-line "BOXING & FITNESS · EST. 1986" (sub-line hidden under 640px).
- Feature use: the crest at 300–520px inside a slowly rotating mono text ring ("UPACUT BOXING & FITNESS · KEILOR EAST · EST. 1986 · GROUP BOXING"), flanked by "19" (outlined) and "86" (solid). This is the R5 "bulldog" moment.
- Watermark: crest at 7% opacity, greyscale, cropped by the membership result card only.

## 6. Photography
- **Only Upacut's own photos** (ring/crest wall, bag work, coach on pads, the crew, the red bags). No stock, no AI imagery, no photos of children.
- **Treatment "red survives":** convert to black and white (contrast ×1.22), keep pixels whose hue is red (±5.5° around 0°) and saturation ≥ 0.42 in full colour, feathered 1.2px. The crew photo uses saturation ≥ 0.62 so the floor stays grey. Re-run the script on new photos so everything matches.
- Shot list to collect next: coach on pads (vertical, for mobile hero), hands being wrapped, gloves on bag close-up, the street front of Unit 7 with signage, the rear car park, Johnny portrait (with permission).

## 7. Layout
- Max width 1440px, gutter `clamp(20px, 4vw, 56px)`. Spacing 8/16/24/32/48/64/96/144. Section padding 144 desktop / 96 tablet / 96 mobile.
- Section head: mono label (R-number) → giant H2 left; lede + one action right.
- Corners: square. Shadows: none (one red glow behind the big crest). Structure comes from 2px top rules and 1px hairlines.
- Spec tables (mono labels, bold values) for facts: class details, membership details, address facts. This is the "product page" clarity borrowed from premium apparel.

## 8. Conversion rules (non-negotiable)
- **Book is always one tap away:** nav button (desktop), mobile dock (Next class + Call + Book), next-bell card, every timetable row, step CTA, final band.
- **First-visit path is explicit:** R1 has four steps: Book, Park, Glove up, Box.
- **Price is never hidden:** hero leads new people to the $50 introduction pack; R2 spec table; R4 packs + chooser + table; FAQ. Book stays one tap away in the nav, the dock, the next-bell card and the timetable.
- **Vibefam is the only checkout.** Classes widget at `/timetable#book` (also on home R3); packages widget at `/memberships-pricing#buy` (also on home R4). Each has a visible fallback link.

## 9. Motion
- Hero image settles in (scale 1.12 → 1, 2.6s). Headline lines "jab" in (width 125% → 62%, 0.9s, overshoot easing; line two 0.12s later).
- H2s stretch from 100% to 62% width as they scroll into view (CSS scroll-driven animation; static where unsupported).
- Ticker marquee (38s loop). Crest ring rotates (40s). Next-class countdown ticks every second. Buttons: black wipe on hover, arrow nudges 4px.
- `prefers-reduced-motion: reduce` turns all of it off.

## 10. Voice
Like a good coach between rounds: short, direct, warm. Facts first.
- Do: "Boxing. Keilor East." · "Never boxed? Good. Start here." · "One room. Every level." · "Two questions. One price." · "See you today, 5:30 pm." · "Ask the regulars." · "Before you walk in."
- Never: "old school". Also avoid: elite, transform, beast mode, smash it, no excuses, journey, grind, unleash.
- Don't advertise anything the gym doesn't sell: no free trial, kids memberships, personal training, women's-only classes, or a fighter membership. Don't say "no lock-in", "no contract", or "commitment". Flexibility is the class packs (casual $20, introduction 3 for $50, 10 classes $180). If a longer membership is cheaper per week, say "save more on a longer plan". "Every level, from beginners to fighters" describes who trains here, not a product.

## 11. Social carry-over
- Post template: B&W photo with red kept, "BOXING. KEILOR EAST." or the class time in Archivo 900/62%, red dot after the last word.
- Captions: "Today 5:30 pm. Hands up." · "Never boxed? Good. Walk in for $20." · "The bulldog's been watching since 1986."

## 12. Placeholders to confirm
[FACEBOOK URL] · recurring membership weekly prices (edit `MEMBERSHIPS` in `tools/build-prototype.py`; billing method and membership cancellation are not stated on the site until the owner confirms them) · Web3Forms access key (`WEB3FORMS_ACCESS_KEY`) · Google Places browser key (live rating + top reviews in R6). The legal entity is named only in the privacy policy. App Store and Google Play links are set (`APP_IOS` / `APP_ANDROID`).
