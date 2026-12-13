import json, re
ARR='<svg class="arr" viewBox="0 0 18 12" aria-hidden="true"><path d="M0 6h16M11 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>'
VF_C="https://bookings.vibefam.com/upacutboxingandfitness/classes#widget"
VF_P="https://bookings.vibefam.com/upacutboxingandfitness/packages"
VF_ALLOW='allow="payment; fullscreen; clipboard-read; clipboard-write" allowfullscreen'
MAPS="https://www.google.com/maps/place/Upacut+Boxing+and+Fitness/@-37.7328453,144.8556985,17z/data=!3m2!1e3!4b1!4m6!3m5!1s0x6ad65eb96937ffd9:0x31bdd211ae617eb5!8m2!3d-37.7328453!4d144.8556985!16s%2Fg%2F11dfhxqcgb"
TEL="tel:+61430306707"
PHONE="0430 306 707"
EMAIL="info@teamupacut.com"
APP_IOS="https://apps.apple.com/au/app/upacut/id6796833859"
APP_ANDROID="https://play.google.com/store/apps/details?id=com.vibefam.upacutboxingfitness"
# Google reviews load live in the browser (Places API terms forbid storing them).
# Browser key restricted to teamupacut.com referrers + Maps JavaScript API & Places API (New).
PLACES_KEY=""
PLACE_ID=""  # optional; found by name search when empty
# Hand-picked Google reviews, word for word (shown while PLACES_KEY is empty).
REVIEWS=[  # (name, profile URL or "", text, source label)
 ("The local Explorer","https://www.google.com/maps/contrib/114665057037433798004/reviews","Really good boxing and fitness gym with a welcoming and energetic atmosphere. Looks like a great place to train, whether you\u2019re into boxing or just looking to improve your fitness. Definitely seems like a solid local gym.","Google review"),
 ("Tracie Trey","https://www.google.com/maps/contrib/115532671907673852745/reviews","Great vibe, excellent work out!","Google review"),
 ("Laura Di Lizia","","An awesome class with awesome people","Recommends Upacut"),
 ("Chris Gray","","Great environment! Johnny and the team are very welcoming! Highly recommend.","Recommends Upacut"),
]
FAQ=[
 ("Do I need boxing experience?","No. Group Boxing is coached for all levels, and beginners train in the same room as everyone else. Your coach shows you what to do from the first bell."),
 ("What does it cost?","A walk-in class is $20. Memberships start at $31.99 a week (2× a week, 12 months). Unlimited is $41.99 a week on 12 months or $46.99 on 6 months."),
 ("When are classes?","Monday 6:00–7:00 pm, Tuesday to Thursday 5:30–6:30 pm, and Saturday 9:00–10:00 am. Every class runs for 60 minutes. Friday and Sunday are rest days."),
 ("Can I cancel a booking?","Yes. Cancel in Vibefam up to 1 hour before your class starts."),
 ("Where do I park?","Free parking at the front and rear of Unit 7/22 Disney Ave, Keilor East. We're a few minutes from Niddrie, Airport West, Essendon and Avondale Heights."),
 ("What should I bring?","Comfortable training gear and a water bottle. No gloves? Borrow a pair from us."),
]
def faq_html():
    out=[]
    for i,(q,a) in enumerate(FAQ):
        a2=re.sub(r"\[(CONFIRM[^\]]*)\]",r'<span class="ph">[\1]</span>',a)
        out.append(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a2}</p></details>')
    return "\n".join(out)
def faq_ld():
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ if "[" not in a]}
GYM={"@context":"https://schema.org","@type":"ExerciseGym","@id":"https://teamupacut.com/#gym","name":"Upacut Boxing & Fitness","url":"https://teamupacut.com/","logo":"https://teamupacut.com/assets/crest.png","image":"https://teamupacut.com/assets/og-image.jpg","telephone":"+61 430 306 707","email":EMAIL,"foundingDate":"1986","founder":{"@type":"Person","name":"John Sfyris"},"priceRange":"$20–$46.99/week",
 "address":{"@type":"PostalAddress","streetAddress":"Unit 7/22 Disney Ave","addressLocality":"Keilor East","addressRegion":"VIC","postalCode":"3033","addressCountry":"AU"},
 "geo":{"@type":"GeoCoordinates","latitude":-37.7328453,"longitude":144.8556985},
 "areaServed":["Keilor East","Niddrie","Airport West","Essendon","Avondale Heights"],
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":"Monday","opens":"18:00","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Tuesday","Wednesday","Thursday"],"opens":"17:30","closes":"18:30"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"10:00"}],
 "sameAs":["https://www.instagram.com/upacutboxing/",MAPS]}

def head(title,desc,path,extra_ld=None):
    lds=[GYM]+([extra_ld] if extra_ld else [])
    ld="\n".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    return f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://teamupacut.com{path}">
<meta name="theme-color" content="#0A0A0A">
<meta property="og:type" content="website"><meta property="og:site_name" content="Upacut Boxing &amp; Fitness"><meta property="og:locale" content="en_AU">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://teamupacut.com{path}">
<meta property="og:image" content="https://teamupacut.com/assets/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<!-- PUBLIC_GSC_VERIFICATION: <meta name="google-site-verification" content="…"> (production only) -->
<link rel="icon" href="assets/crest-192.png" type="image/png"><link rel="apple-touch-icon" href="assets/crest-192.png">
<link rel="preload" href="assets/fonts/archivo-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''
def nav(prefix=""):
    p=prefix
    return f'''<header class="nav" id="top">
  <div class="wrap">
    <a class="brand" href="{p}index.html" aria-label="Upacut Boxing &amp; Fitness, home">
      <img src="assets/crest-192.png" width="44" height="44" alt="">
      <span><b>UPACUT</b><small>BOXING &amp; FITNESS · EST. 1986</small></span>
    </a>
    <nav aria-label="Main"><ul>
      <li><a href="{p}timetable.html">Timetable</a></li>
      <li><a href="{p}memberships-pricing.html">Memberships</a></li>
      <li><a href="{p}index.html#first-class">First class</a></li>
      <li><a href="{p}index.html#since-1986">Since 1986</a></li>
      <li><a href="{p}index.html#find-us">Find us</a></li>
    </ul></nav>
    <a class="tel" href="{TEL}" data-ga="call_click" data-loc="nav">{PHONE}</a>
    <a class="btn btn--sm" href="{p}timetable.html#book" data-ga="book_click" data-loc="nav">Book a class {ARR}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="top">Menu</button>
  </div>
  <div class="progress" aria-hidden="true"></div>
</header>
'''
def embed(kind,h=900,hm=1100):
    if kind=="classes":
        return f'''<div class="embed" id="book">
  <div class="embed__bar"><span class="label"><i aria-hidden="true"></i>Live timetable · book &amp; cancel in Vibefam</span><a class="textlink" href="{VF_C}" target="_blank" rel="noopener" data-ga="vibefam_fallback" data-loc="classes-bar">Open full screen</a></div>
  <div class="embed__frame" style="--h:{h}px;--hm:{hm}px"><span class="loading">Loading the live timetable…</span>
    <iframe src="{VF_C}" title="Book a class at Upacut Boxing &amp; Fitness (Vibefam)" loading="lazy" {VF_ALLOW}></iframe></div>
  <div class="embed__foot"><span>Calendar not showing? <a href="{VF_C}" target="_blank" rel="noopener" data-ga="vibefam_fallback" data-loc="classes-foot">Open the booking calendar →</a></span><span>Cancel up to 1 hour before class.</span></div>
</div>'''
    return f'''<div class="embed" id="buy">
  <div class="embed__bar"><span class="label"><i aria-hidden="true"></i>Memberships &amp; passes · secure checkout in Vibefam</span><a class="textlink" href="{VF_P}" target="_blank" rel="noopener" data-ga="vibefam_fallback" data-loc="packages-bar">Open full screen</a></div>
  <div class="embed__frame" style="--h:{h}px;--hm:{hm}px"><span class="loading">Loading memberships…</span>
    <iframe src="{VF_P}#widget" title="Buy an Upacut membership or walk-in pass (Vibefam)" loading="lazy" {VF_ALLOW}></iframe></div>
  <div class="embed__foot"><span>Packages not showing? <a href="{VF_P}" target="_blank" rel="noopener" data-ga="vibefam_fallback" data-loc="packages-foot">Open memberships in Vibefam →</a></span><span><span class="ph">[CONFIRM membership terms &amp; cancellation]</span></span></div>
</div>'''

TT=[(1,"Mon","6:00–7:00 pm"),(2,"Tue","5:30–6:30 pm"),(3,"Wed","5:30–6:30 pm"),(4,"Thu","5:30–6:30 pm"),(5,"Fri",None),(6,"Sat","9:00–10:00 am"),(0,"Sun",None)]
def timetable():
    rows=[]
    for d,name,t in TT:
        if t: rows.append(f'<li data-day="{d}"><span class="day">{name}</span><span class="time">{t}</span><span class="what"><b>Group Boxing</b><span>All levels · 60 min · coached</span></span><span class="tag">Next up</span><a class="btn btn--sm btn--ghost tt-btn" href="{VF_C}" data-ga="book_click" data-loc="tt-{name}" aria-label="Book {name} {t} Group Boxing">Book</a></li>')
        else: rows.append(f'<li class="rest" data-rest="{d}"><span class="day">{name}</span><span class="time">—</span><span class="what"><b>Rest day</b><span>No classes</span></span><span class="tag"></span><span></span></li>')
    return '<ol class="tt" aria-label="Weekly class timetable">'+"".join(rows)+'</ol>'

def chooser():
    return f'''<div class="chooser" data-chooser>
  <div>
    <div class="q"><span class="label" id="q1">01 — How often?</span>
      <div class="seg" role="group" aria-labelledby="q1">
        <button type="button" data-set="freq:2x" aria-pressed="true">2× a week<small>Two classes, every week</small></button>
        <button type="button" data-set="freq:unl" aria-pressed="false">Unlimited<small>Every class on the timetable</small></button>
      </div></div>
    <div class="q"><span class="label" id="q2">02 — How long?</span>
      <div class="seg" role="group" aria-labelledby="q2">
        <button type="button" data-set="term:12" aria-pressed="true">12 months<small>Lowest weekly price</small></button>
        <button type="button" data-set="term:6" aria-pressed="false">6 months<small>Shorter commitment</small></button>
      </div></div>
    <div class="walkin">
      <div><span class="label" style="color:#fff">Just want to try it?</span><span class="h3">Walk-in class</span></div>
      <b>$20</b>
      <a class="btn btn--black" href="{VF_C}" data-ga="book_click" data-loc="walkin">Book a walk-in {ARR}</a>
    </div>
  </div>
  <div class="result" aria-live="polite">
    <img class="crest-wm" src="assets/crest-256.png" width="256" height="256" alt="" loading="lazy">
    <div><span class="label">03 — Your membership</span>
      <div class="result__name" data-plan-name style="margin-top:14px">2× a week · 12 months</div></div>
    <div class="result__price"><sup>$</sup><span data-price-d>31</span><span data-price-c>.99</span><em>per<br>week</em></div>
    <ul>
      <li><span>Classes</span><span data-plan-classes>2 classes a week</span></li>
      <li><span>Term</span><span data-plan-term>12 months</span></li>
      <li><span>Bookings</span><span>Book &amp; cancel in the app, up to 1 hr before</span></li>
      <li><span>Billing</span><span><span class="ph">[CONFIRM billing &amp; terms]</span></span></li>
    </ul>
    <a class="btn" href="#buy" data-ga="book_click" data-loc="chooser">Get this membership {ARR}</a>
  </div>
</div>'''
def price_table():
    return '''<table class="prices">
  <caption class="label" style="color:#fff">All prices, per week</caption>
  <thead><tr><th scope="col">Plan</th><th scope="col">12 months</th><th scope="col">6 months</th></tr></thead>
  <tbody><tr><th scope="row">2× a week</th><td>$31.99</td><td>$36.99</td></tr><tr><th scope="row">Unlimited</th><td>$41.99</td><td>$46.99</td></tr><tr><th scope="row">Walk-in (one class)</th><td colspan="2">$20</td></tr></tbody>
</table>'''

def reviews_html():
    from html import escape
    def who(n,u): return f'<a class="rv-name" href="{u}" target="_blank" rel="noopener">{escape(n)}</a>' if u else f'<span class="rv-name">{escape(n)}</span>'
    return "\n".join(f'<figure class="quote" style="margin:0"><span class="q-mark" aria-hidden="true">\u201c</span><blockquote class="rv-text">{escape(t)}</blockquote><footer class="rv-by"><div>{who(n,u)}<span class="label muted">{escape(src)}</span></div></footer></figure>' for n,u,t,src in REVIEWS)
def store_badges(loc):
    # Official artwork, unmodified. Apple's preferred black badge comes first
    # whenever another store badge is in the same layout.
    parts=[]
    if APP_IOS:
        parts.append(
            f'<a class="store-badge store-badge--apple" href="{APP_IOS}" target="_blank" rel="noopener" '
            f'aria-label="Download on the App Store (opens in a new tab)" data-ga="app_click" data-loc="{loc}-ios">'
            f'<img src="assets/app-store-badge.svg" width="132" height="44" alt="Download on the App Store"></a>'
        )
    if APP_ANDROID:
        parts.append(
            f'<a class="store-badge store-badge--play" href="{APP_ANDROID}" target="_blank" rel="noopener" '
            f'aria-label="Get it on Google Play (opens in a new tab)" data-ga="app_click" data-loc="{loc}-android">'
            f'<img src="assets/google-play-badge.png" width="171" height="66" alt="Get it on Google Play"></a>'
        )
    if not parts: return ""
    return f'<div class="store-badges">{"".join(parts)}</div>'
def app_links():
    badges=store_badges("footer")
    if not badges: return ""
    return f'<h2>Get the app</h2><div class="foot__badges">{badges}</div>'
def app_section(loc):
    badges=store_badges(loc)
    if not badges: return ""
    return f'''<section class="sec sec--bone app-band" id="get-the-app" aria-labelledby="app-h">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <p class="label"><span class="r">App</span> — Book, cancel, track</p>
        <h2 class="h2" id="app-h">Get the<br>app.</h2>
      </div>
      <div class="sec-head__side">
        <p class="lede">Book a class, cancel up to an hour before, and keep track of your training. The Upacut app, on iPhone and Android.</p>
        {badges}
      </div>
    </div>
  </div>
</section>
'''
def footer(prefix=""):
    p=prefix
    tm=""
    if APP_IOS or APP_ANDROID:
        tm='<p class="foot__tm">Apple and the Apple logo are trademarks of Apple Inc., registered in the U.S. and other countries. App Store is a service mark of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC.</p>'
    return f'''<section class="final" aria-labelledby="final-h">
  <div class="wrap">
    <span class="label" style="color:#fff">The next bell</span>
    <h2 class="mega" id="final-h" style="margin-top:18px">See you <b data-next-day>Tuesday, 5:30 pm</b></h2>
    <div class="final__row">
      <p>Group Boxing, all levels, 60 minutes. Walk in for $20, park free out the front, and cancel up to an hour before if plans change.</p>
      <a class="btn btn--black" href="{p}timetable.html#book" data-ga="book_click" data-loc="final">Book a class {ARR}</a>
    </div>
  </div>
</section>
<footer class="foot">
  <div class="wrap">
    <div class="foot__grid">
      <div>
        <a class="brand" href="{p}index.html"><img src="assets/crest-192.png" width="44" height="44" alt="Upacut bulldog crest" loading="lazy"><span><b>UPACUT</b><small>BOXING &amp; FITNESS · EST. 1986</small></span></a>
        <p style="margin-top:24px;max-width:34ch">Keilor East's boxing gym, since 1986.</p>{app_links()}
      </div>
      <div><h2>Visit</h2><address><b>Upacut Boxing &amp; Fitness</b><br>Unit 7/22 Disney Ave<br>Keilor East VIC 3033</address>
        <ul style="margin-top:12px"><li><a href="{TEL}" data-ga="call_click" data-loc="footer">{PHONE}</a></li><li><a href="mailto:{EMAIL}" data-ga="email_click" data-loc="footer">{EMAIL}</a></li></ul></div>
      <div><h2>Classes</h2><ul><li>Mon 6:00–7:00 pm</li><li>Tue–Thu 5:30–6:30 pm</li><li>Sat 9:00–10:00 am</li><li>Fri &amp; Sun rest days</li></ul></div>
      <div><h2>Site</h2><ul><li><a href="{p}timetable.html">Timetable</a></li><li><a href="{p}memberships-pricing.html">Memberships &amp; pricing</a></li><li><a href="{p}index.html#since-1986">About Upacut</a></li><li><a href="{p}index.html#find-us">Contact</a></li><li><a href="https://www.instagram.com/upacutboxing/" rel="noopener" target="_blank">Instagram</a></li><li><a href="https://teamupacut.com/privacy-policy">Privacy policy</a></li></ul></div>
    </div>
    <div class="foot__mark" aria-hidden="true">UPACUT</div>
    <div class="foot__legal"><span>© <span data-year>2026</span> Upacut Boxing &amp; Fitness</span><span>Bookings powered by Vibefam</span></div>
    {tm}
  </div>
</footer>
<div class="dock" role="region" aria-label="Quick booking">
  <div class="dock__next">Next class<b data-next-when>Tuesday 5:30 pm</b></div>
  <a class="call" href="{TEL}" data-ga="call_click" data-loc="dock" aria-label="Call Upacut"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg></a>
  <a class="btn" href="{p}timetable.html#book" data-ga="book_click" data-loc="dock">Book {ARR}</a>
</div>
<script src="app.js" defer></script>
<script src="https://bookings.vibefam.com/widget-embed.js" defer></script>
</body>
</html>
'''
def pic(name, w, h, alt, cls="", eager=False, sizes="100vw"):
    lz='fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<picture><source type="image/webp" srcset="assets/{name}-800.webp 800w, assets/{name}.webp {w}w" sizes="{sizes}"><img src="assets/{name}.jpg" srcset="assets/{name}-800.jpg 800w, assets/{name}.jpg {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {lz}{(" class="+chr(34)+cls+chr(34)) if cls else ""}></picture>'

# ================= INDEX =================
idx = head("Boxing Gym Keilor East | Upacut Boxing &amp; Fitness · Since 1986",
 "Coached group boxing in Keilor East for every level. 60-minute classes Mon–Thu evenings and Saturday 9 am. Walk in for $20, free parking. Book online.",
 "/", faq_ld()) + nav() + f'''
<main id="main">
<section class="hero" aria-labelledby="hero-h">
  <div class="hero__media">{pic("hero-ring",1308,1202,"Inside Upacut: the boxing ring under the bulldog crest, with red Upacut heavy bags lining both walls",eager=True)}</div>
  <div class="wrap hero__inner">
    <p class="kicker"><i aria-hidden="true"></i>Upacut Boxing &amp; Fitness · Since 1986</p>
    <h1 id="hero-h" class="mega"><span class="ln">Boxing.</span> <span class="ln"><span class="w">Keilor</span> <span class="w">East<span class="dot">.</span></span></span></h1>
    <div class="hero__row">
      <div class="hero__copy">
        <p>Coached group boxing for every level. Sixty minutes, five days a week, one room under the bulldog. Walk in for $20.</p>
        <div class="hero__ctas">
          <a class="btn" href="timetable.html#book" data-ga="book_click" data-loc="hero">Book a class {ARR}</a>
          <a class="btn btn--ghost" href="#memberships">Memberships</a>
        </div>
      </div>
      <a class="bell" href="{VF_C}" data-ga="book_click" data-loc="hero-bell" aria-label="Book the next class">
        <span class="bell__label"><span>Next class · Group Boxing</span><span>All levels</span></span>
        <span class="bell__when" data-next-when>Tuesday 5:30 pm</span>
        <span class="bell__clock"><span data-next-clock>00:00:00</span><small data-next-clock-label>until the bell</small></span>
        <span class="bell__go">Book this class {ARR}</span>
      </a>
    </div>
  </div>
</section>

<div class="ticker" aria-hidden="true"><div class="ticker__track">''' + "".join(f"<span>{t}</span>" for t in ["Group boxing","All levels","60 minutes","Walk-in $20","Free parking","Keilor East","Niddrie","Airport West","Essendon","Avondale Heights","Est. 1986"]*2) + f'''</div></div>

<section class="sec sec--bone" id="first-class" aria-labelledby="r1-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="label"><span class="r">R1</span> — First class</p><h2 class="h2" id="r1-h">Never boxed?<br>Good. Start here.</h2></div>
      <div class="sec-head__side"><p class="lede">Your whole first visit, start to finish. No experience, no fitness test, no sales pitch.</p></div>
    </div>
    <div class="steps">
      <div class="step rise"><span class="n">01</span><div><h3>Book</h3><p>Pick a class on the timetable and book in Vibefam. Plans change? Cancel up to 1 hour before.</p></div></div>
      <div class="step rise"><span class="n">02</span><div><h3>Park</h3><p>Free parking at the front and rear of Unit 7/22 Disney Ave, Keilor East. Arrive 10 minutes early.</p></div></div>
      <div class="step rise"><span class="n">03</span><div><h3>Glove up</h3><p>Wear comfortable training gear, bring water. No gloves? Borrow a pair from us.</p></div></div>
      <div class="step rise"><span class="n">04</span><div><h3>Box</h3><p>Sixty minutes, coached from the first bell to the last. Every level trains in the same room.</p></div></div>
    </div>
    <div class="steps-cta"><a class="btn" href="timetable.html#book" data-ga="book_click" data-loc="r1">Book your first class {ARR}</a><span class="label muted">Walk-in $20 · pay in Vibefam</span></div>
  </div>
</section>

<section class="sec sec--black on-dark" id="the-class" aria-labelledby="r2-h">
  <div class="wrap split">
    <div class="split__media"><figure>{pic("bag-work",1200,1247,"Members throwing combinations on the red Upacut heavy bags during a group class",sizes="(max-width:1080px) 100vw, 50vw")}</figure></div>
    <div>
      <p class="label"><span class="r">R2</span> — The class</p>
      <h2 class="h2" id="r2-h" style="margin-top:24px">One room.<br>Every level.</h2>
      <p class="lede" style="margin-top:32px;color:#e2dfd8">Beginners and regulars share the same floor, the same bags and the same coaching. You work at your level; the coach keeps everyone moving.</p>
      <table class="spec">
        <tr><th scope="row">Class</th><td>Group Boxing</td></tr>
        <tr><th scope="row">Length</th><td>60 minutes, coached</td></tr>
        <tr><th scope="row">Level</th><td>All levels — no experience needed</td></tr>
        <tr><th scope="row">Days</th><td>Mon · Tue · Wed · Thu · Sat</td></tr>
        <tr><th scope="row">Inside</th><td>Full-size ring, rows of heavy bags, pads, weighted equipment, strength and conditioning, cardio</td></tr>
        <tr><th scope="row">Cost</th><td>$20 walk-in, or from $31.99/week</td></tr>
        <tr><th scope="row">Parking</th><td>Free, front and rear</td></tr>
      </table>
      <div style="margin-top:40px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#timetable" data-ga="book_click" data-loc="r2">See this week {ARR}</a></div>
    </div>
  </div>
</section>

<section class="sec sec--white" id="timetable" aria-labelledby="r3-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="label"><span class="r">R3</span> — Timetable</p><h2 class="h2" id="r3-h">This week<br>at Upacut.</h2></div>
      <div class="sec-head__side"><p class="lede">Five classes a week. The red marker is the next one on.</p><a class="textlink" href="#book">Jump to live booking</a></div>
    </div>
    {timetable()}
    {embed("classes")}
  </div>
</section>

{app_section("home")}

<section class="sec sec--red" id="memberships" aria-labelledby="r4-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="label" style="color:#fff"><span style="color:#000">R4</span> — Memberships</p><h2 class="h2" id="r4-h">Two questions.<br>One price.</h2></div>
      <div class="sec-head__side"><p class="lede">Answer two questions and see your weekly price. Every plan books through the same app.</p></div>
    </div>
    {chooser()}
    {price_table()}
    <div style="margin-top:64px">{embed("packages",h=820,hm=1000)}</div>
  </div>
</section>

<section class="sec sec--black on-dark" id="since-1986" aria-labelledby="r5-h">
  <div class="wrap">
    <p class="label"><span class="r">R5</span> — The bulldog</p>
    <div class="dog">
      <div class="dog__year" aria-hidden="true">19</div>
      <div class="dog__crest">
        <svg class="dog__ring" viewBox="0 0 500 500" aria-hidden="true"><defs><path id="ring" d="M250,250 m-228,0 a228,228 0 1,1 456,0 a228,228 0 1,1 -456,0"/></defs><text><textPath href="#ring" textLength="1420">Upacut boxing &amp; fitness · Keilor East · Est. 1986 · Group boxing ·</textPath></text></svg>
        <img src="assets/crest.png" width="512" height="512" alt="The Upacut bulldog crest: a bulldog in red gloves, Est. 86" loading="lazy">
      </div>
      <div class="dog__year dog__year--r" aria-hidden="true">86</div>
    </div>
    <h2 class="h2" id="r5-h" style="text-align:center;margin-top:48px">Since 1986.</h2>
    <div class="years"><span>1986</span><span class="years__bar" aria-hidden="true"></span><span><span data-years>40</span> years</span></div>
  </div>
</section>

<section class="sec sec--black on-dark" style="padding-top:0" aria-label="Photos from Upacut">
  <div class="wrap">
    <div class="gallery">
      <figure class="g1">{pic("crew",1206,857,"A big group of Upacut members together on the gym floor after a session",sizes="(max-width:640px) 100vw, 60vw")}</figure>
      <figure class="g2">{pic("class-ring",1200,776,"A coach holding pads for members beside the ring",sizes="(max-width:640px) 50vw, 40vw")}</figure>
      <figure class="g3">{pic("red-bags",1200,1600,"A row of red Upacut heavy bags, each printed with the bulldog crest",sizes="(max-width:640px) 50vw, 40vw")}</figure>
      <figure class="g4">{pic("hero-ring",1308,1202,"The Upacut ring and crest wall",sizes="(max-width:640px) 50vw, 33vw")}</figure>
      <figure class="g5">{pic("bag-work",1200,1247,"A member in gloves working the heavy bag",sizes="25vw")}</figure>
    </div>
  </div>
</section>

<section class="sec sec--bone" id="reviews" aria-labelledby="r6-h" data-reviews data-key="{PLACES_KEY}" data-place="{PLACE_ID}">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="label"><span class="r">R6</span> — Reviews</p><h2 class="h2" id="r6-h">Ask the<br>regulars.</h2></div>
      <div class="sec-head__side rating"><span class="big" data-rv-rating>4.9</span><div><div class="stars" aria-hidden="true">★★★★★</div><p class="label muted" style="margin-top:8px">Google · <span data-rv-count>13</span> reviews</p><a class="textlink" href="{MAPS}" data-rv-maps target="_blank" rel="noopener" style="display:inline-block;margin-top:14px">Read them on Google</a></div></div>
    </div>
    <div class="quotes" data-rv-list aria-live="polite">
{reviews_html()}
    </div>
    <p class="rv-attr" data-rv-attr hidden>Reviews from <span translate="no">Google Maps</span></p>
  </div>
</section>

<section class="sec sec--white" id="find-us" aria-labelledby="r7-h">
  <div class="wrap find">
    <div>
      <p class="label"><span class="r">R7</span> — Find us</p>
      <h2 class="sr-only" id="r7-h">Find Upacut in Keilor East</h2>
      <address class="addr">Unit 7/22<br>Disney Ave,<br>Keilor East</address>
      <p class="lede">A few minutes from Niddrie, Airport West, Essendon and Avondale Heights.</p>
      <ul class="facts">
        <li><span>Parking</span><span>Free, front and rear</span></li>
        <li><span>Phone</span><span><a href="{TEL}" data-ga="call_click" data-loc="find">{PHONE}</a></span></li>
        <li><span>Email</span><span><a href="mailto:{EMAIL}" data-ga="email_click" data-loc="find">{EMAIL}</a></span></li>
        <li><span>Instagram</span><span><a href="https://www.instagram.com/upacutboxing/" target="_blank" rel="noopener">@upacutboxing</a></span></li>
      </ul>
      <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="timetable.html#book" data-ga="book_click" data-loc="find">Book a class {ARR}</a><a class="btn btn--ghost" href="{MAPS}" target="_blank" rel="noopener">Directions</a></div>
    </div>
    <div class="map"><iframe title="Map to Upacut Boxing &amp; Fitness, Unit 7/22 Disney Ave, Keilor East" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Upacut+Boxing+and+Fitness,+Unit+7%2F22+Disney+Ave,+Keilor+East+VIC+3033&amp;z=16&amp;output=embed"></iframe></div>
  </div>
</section>

<section class="sec sec--bone" id="faq" aria-labelledby="r8-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="label"><span class="r">R8</span> — Questions</p><h2 class="h2" id="r8-h">Before you<br>walk in.</h2></div>
      <div class="sec-head__side"><p class="lede">Still unsure? Call <a href="{TEL}" data-ga="call_click" data-loc="faq">{PHONE}</a> or just book. The coach will look after you.</p></div>
    </div>
    <div class="faq">{faq_html()}</div>
  </div>
</section>
</main>
''' + footer()
open("index.html","w").write(idx)

# ================= TIMETABLE =================
tt = head("Boxing Classes Keilor East | Timetable &amp; Booking | Upacut",
 "Upacut's weekly Group Boxing timetable: Mon 6 pm, Tue–Thu 5:30 pm, Sat 9 am. 60-minute coached classes for all levels in Keilor East. Book and cancel online.",
 "/timetable") + nav() + f'''
<main id="main">
<section class="sec sec--black on-dark" style="padding-top:180px;padding-bottom:80px">
  <div class="wrap">
    <p class="label"><span class="r">Timetable</span> — Group Boxing · all levels · 60 min</p>
    <h1 class="h2" style="margin-top:24px;font-size:clamp(64px,11vw,190px)">Boxing classes<br>in Keilor East.</h1>
    <div class="hero__row" style="margin-top:48px">
      <p class="lede" style="color:#e2dfd8">Book below in Vibefam. Cancel up to 1 hour before. Walk-in $20, memberships from $31.99 a week.</p>
      <a class="bell" href="{VF_C}" data-ga="book_click" data-loc="tt-bell" aria-label="Book the next class">
        <span class="bell__label"><span>Next class · Group Boxing</span><span>All levels</span></span>
        <span class="bell__when" data-next-when>Tuesday 5:30 pm</span>
        <span class="bell__clock"><span data-next-clock>00:00:00</span><small data-next-clock-label>until the bell</small></span>
        <span class="bell__go">Book this class {ARR}</span>
      </a>
    </div>
  </div>
</section>
<section class="sec sec--white" style="padding-top:80px">
  <div class="wrap">
    {embed("classes",h=1000,hm=1150)}
    <h2 class="h3" style="margin:96px 0 24px">The regular week</h2>
    {timetable()}
  </div>
</section>
{app_section("timetable")}
</main>
''' + footer()
open("timetable.html","w").write(tt)

# ================= MEMBERSHIPS =================
mp = head("Boxing Memberships &amp; Prices Keilor East | Upacut",
 "Upacut membership prices: 2× a week from $31.99/week, unlimited from $41.99/week, or walk in for $20. Coached group boxing in Keilor East. Buy online.",
 "/memberships-pricing") + nav() + f'''
<main id="main">
<section class="sec sec--red" style="padding-top:180px">
  <div class="wrap">
    <p class="label" style="color:#fff">Memberships &amp; pricing</p>
    <h1 class="h2" style="margin:24px 0 72px;font-size:clamp(64px,11vw,190px)">Boxing memberships<br>in Keilor East.</h1>
    {chooser()}
    {price_table()}
    <div style="margin-top:64px">{embed("packages",h=900,hm=1100)}</div>
  </div>
</section>
{app_section("memberships")}
</main>
''' + footer()
open("memberships-pricing.html","w").write(mp)
print("built")
