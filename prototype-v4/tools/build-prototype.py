import json, re
ARR='<svg class="arr" viewBox="0 0 18 12" aria-hidden="true"><path d="M0 6h16M11 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>'
VF_C="https://bookings.vibefam.com/upacutboxingandfitness/classes#widget"
VF_P="https://bookings.vibefam.com/upacutboxingandfitness/packages"
# Pack and membership buttons stay on our site and scroll to this embed.
# Vibefam's packages widget has no public query to pre-select a pack (share
# links are dashboard checkout URLs, not an embed parameter), so every pack
# lands on the same embed. VF_P is only the fallback inside that embed.
BUY="memberships-pricing.html#buy"
def buy_href(on_pricing=False):
    return "#buy" if on_pricing else BUY
VF_ALLOW='allow="payment; fullscreen; clipboard-read; clipboard-write" allowfullscreen'
MAPS="https://www.google.com/maps/place/Upacut+Boxing+and+Fitness/@-37.7328453,144.8556985,17z/data=!3m2!1e3!4b1!4m6!3m5!1s0x6ad65eb96937ffd9:0x31bdd211ae617eb5!8m2!3d-37.7328453!4d144.8556985!16s%2Fg%2F11dfhxqcgb"
TEL="tel:+61430306707"
PHONE="0430 306 707"
EMAIL="info@teamupacut.com"
IG="https://www.instagram.com/upacutboxing/"
APP_IOS="https://apps.apple.com/au/app/upacut/id6796833859"
APP_ANDROID="https://play.google.com/store/apps/details?id=com.vibefam.upacutboxingfitness"
# Enquiry form (Web3Forms). Emails land in the inbox that created the key — use
# info@teamupacut.com. Set SHOW_ENQUIRY_FORM = False and re-run to remove the form.
# Public client-side key (Web3Forms). Submissions email info@teamupacut.com.
SHOW_ENQUIRY_FORM=True
WEB3FORMS_ACCESS_KEY="14b19169-dd53-41c1-96cd-29e6eb431a2b"
WEB3FORMS_ENDPOINT="https://api.web3forms.com/submit"
# Class packs sold in Vibefam (packages page). The introduction pack is the
# primary call to action for new people. Edit prices here only.
PACKS=[
 {"id":"intro","name":"Introduction pack","price":"50","classes":"3 classes","valid":"Valid 1 year","note":"The way in for new people. Use them any time in the next year.","cta":"Get the intro pack","primary":True,"loc":"pack-intro"},
 {"id":"ten","name":"10 Class Pass","price":"180","classes":"10 classes","valid":"Valid 3 months","note":"One class on us, versus paying casual.","cta":"Get the 10 class pass","primary":False,"loc":"pack-ten"},
 {"id":"casual","name":"Casual Class","price":"20","classes":"1 class","valid":"Valid 1 week","note":"One class, when you want it.","cta":"Buy a casual class","primary":False,"loc":"pack-casual"},
]
INTRO,TEN,CASUAL=PACKS
# Roomier buttons keep the price. The dock is too narrow, so it says Intro pack.
INTRO_CTA=f"Intro pack ${INTRO['price']}"
INTRO_CTA_SHORT="Intro pack"
# Recurring memberships, weekly prices. Not yet confirmed by the owner — change
# them here only, then re-run. 12-month prices are lower weekly than 6-month
# prices; the site says "save more on a longer plan", never "contract".
MEMBERSHIPS={
 "2x":{"label":"2× weekly","classes":"2 classes weekly","12":"31.99","6":"36.99"},
 "unl":{"label":"Unlimited","classes":"Every class on the timetable","12":"41.99","6":"46.99"},
}
FROM_WEEK=MEMBERSHIPS["2x"]["12"]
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
def cost_answer():
    m2,mu=MEMBERSHIPS["2x"],MEMBERSHIPS["unl"]
    return (f"A casual class is ${CASUAL['price']} (valid 1 week). The introduction pack is 3 classes for ${INTRO['price']} (valid 1 year). "
            f"A 10 class pass is ${TEN['price']} (valid 3 months): one class on us, versus paying casual. "
            f"Memberships are ${m2['12']} weekly for {m2['label']} on 12 months, or ${mu['12']} weekly for unlimited on 12 months. Save more on a longer plan.")
FAQ=[
 ("Do I need boxing experience?","No. Every level is welcome, from beginners to fighters. Beginners train in the same room as everyone else. Your coach shows you what to do from the first bell."),
 ("What does it cost?",cost_answer()),
 ("Do I need a membership?","No. Buy a casual class, the 3-class introduction pack, or a 10 class pass, and use it within the time on the pack. Train every week? Memberships save more on a longer plan."),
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
_hi=max(float(m[t]) for m in MEMBERSHIPS.values() for t in ("12","6"))
GYM={"@context":"https://schema.org","@type":"ExerciseGym","@id":"https://teamupacut.com/#gym","name":"Upacut Boxing & Fitness","url":"https://teamupacut.com/","logo":"https://teamupacut.com/assets/crest.png","image":"https://teamupacut.com/assets/og-image.jpg","telephone":"+61 430 306 707","email":EMAIL,"foundingDate":"1986","priceRange":f"${CASUAL['price']}–${_hi:.2f} weekly",
 "address":{"@type":"PostalAddress","streetAddress":"Unit 7/22 Disney Ave","addressLocality":"Keilor East","addressRegion":"VIC","postalCode":"3033","addressCountry":"AU"},
 "geo":{"@type":"GeoCoordinates","latitude":-37.7328453,"longitude":144.8556985},
 "areaServed":["Keilor East","Niddrie","Airport West","Essendon","Avondale Heights"],
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":"Monday","opens":"18:00","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Tuesday","Wednesday","Thursday"],"opens":"17:30","closes":"18:30"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"10:00"}],
 "sameAs":[IG,MAPS]}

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
  <div class="embed__bar"><span class="label"><i aria-hidden="true"></i>Class packs &amp; memberships · secure checkout in Vibefam</span><a class="textlink" href="{VF_P}" target="_blank" rel="noopener" data-ga="vibefam_fallback" data-loc="packages-bar">Open full screen</a></div>
  <div class="embed__frame" style="--h:{h}px;--hm:{hm}px"><span class="loading">Loading memberships…</span>
    <iframe src="{VF_P}#widget" title="Buy an Upacut class pack or membership (Vibefam)" loading="lazy" {VF_ALLOW}></iframe></div>
  <div class="embed__foot"><span>Packages not showing? <a href="{VF_P}" target="_blank" rel="noopener" data-ga="vibefam_fallback" data-loc="packages-foot">Open packs and memberships in Vibefam →</a></span><span>Class bookings cancel up to 1 hour before.</span></div>
</div>'''

TT=[(1,"Mon","6:00–7:00 pm"),(2,"Tue","5:30–6:30 pm"),(3,"Wed","5:30–6:30 pm"),(4,"Thu","5:30–6:30 pm"),(5,"Fri",None),(6,"Sat","9:00–10:00 am"),(0,"Sun",None)]
def timetable():
    rows=[]
    for d,name,t in TT:
        if t: rows.append(f'<li data-day="{d}"><span class="day">{name}</span><span class="time">{t}</span><span class="what"><b>Group Boxing</b><span>All levels · 60 min · coached</span></span><span class="tag">Next up</span><a class="btn btn--sm btn--ghost tt-btn" href="#book" data-ga="book_click" data-loc="tt-{name}" aria-label="Book {name} {t} Group Boxing">Book</a></li>')
        else: rows.append(f'<li class="rest" data-rest="{d}"><span class="day">{name}</span><span class="time">—</span><span class="what"><b>Rest day</b><span>No classes</span></span><span class="tag"></span><span></span></li>')
    return '<ol class="tt" aria-label="Weekly class timetable">'+"".join(rows)+'</ol>'

def membership_json():
    data={}
    for key,m in MEMBERSHIPS.items():
        for term in ("12","6"):
            data[f"{key}|{term}"]={"p":m[term],"name":f"{m['label']} · {term} months","classes":m["classes"],"term":f"{term} months"}
    return json.dumps(data,ensure_ascii=False)
def packs_html(on_pricing=False):
    href=buy_href(on_pricing)
    cards=[]
    for p in PACKS:
        cls="pack pack--primary" if p["primary"] else "pack"
        kicker=("Start here · "+p["valid"]) if p["primary"] else p["valid"]
        btn="btn" if p["primary"] else "btn btn--black"
        ident=' id="intro"' if p["id"]=="intro" else ""
        cards.append(f'<article class="{cls}"{ident}><p class="k">{kicker}</p><h3>{p["name"]}</h3><p class="pack__price"><span>$</span>{p["price"]}</p><p><strong>{p["classes"]}.</strong> {p["note"]}</p><a class="{btn}" href="{href}" data-ga="book_click" data-loc="{p["loc"]}">{p["cta"]} {ARR}</a></article>')
    return '<div class="packs" id="packs">'+"".join(cards)+"</div>"
def chooser(on_pricing=False):
    dollars,cents=MEMBERSHIPS["2x"]["12"].split(".")
    return f'''<div class="chooser" data-chooser>
  <script type="application/json" id="membership-data">{membership_json()}</script>
  <div>
    <div class="q"><span class="label" id="q1">01 — How often?</span>
      <div class="seg" role="group" aria-labelledby="q1">
        <button type="button" data-set="freq:2x" aria-pressed="true">{MEMBERSHIPS["2x"]["label"]}<small>Two classes, every week</small></button>
        <button type="button" data-set="freq:unl" aria-pressed="false">Unlimited<small>Every class on the timetable</small></button>
      </div></div>
    <div class="q"><span class="label" id="q2">02 — How long?</span>
      <div class="seg" role="group" aria-labelledby="q2">
        <button type="button" data-set="term:12" aria-pressed="true">12 months<small>Save more on a longer plan</small></button>
        <button type="button" data-set="term:6" aria-pressed="false">6 months<small>A shorter plan</small></button>
      </div></div>
  </div>
  <div class="result" aria-live="polite">
    <img class="crest-wm" src="assets/crest-256.png" width="256" height="256" alt="" loading="lazy">
    <div><span class="label">03 — Your membership</span>
      <div class="result__name" data-plan-name style="margin-top:14px">{MEMBERSHIPS["2x"]["label"]} · 12 months</div></div>
    <div class="result__price"><sup>$</sup><span data-price-d>{dollars}</span><span data-price-c>.{cents}</span><em>weekly</em></div>
    <ul>
      <li><span>Classes</span><span data-plan-classes>{MEMBERSHIPS["2x"]["classes"]}</span></li>
      <li><span>Plan</span><span data-plan-term>12 months</span></li>
      <li><span>Price</span><span>Save more on a longer plan</span></li>
      <li><span>Pay</span><span>Checkout in Vibefam</span></li>
    </ul>
    <a class="btn" href="{buy_href(on_pricing)}" data-ga="book_click" data-loc="chooser">Get this membership {ARR}</a>
  </div>
</div>'''
def price_table():
    rows="".join(f'<tr><th scope="row">{m["label"]}</th><td>${m["12"]}</td><td>${m["6"]}</td></tr>' for m in MEMBERSHIPS.values())
    return f'''<table class="prices">
  <caption class="label" style="color:#fff">Memberships, weekly. Save more on a longer plan.</caption>
  <thead><tr><th scope="col">Plan</th><th scope="col">12 months</th><th scope="col">6 months</th></tr></thead>
  <tbody>{rows}</tbody>
</table>'''
def pricing_block(on_pricing=False):
    ask='<p class="ask">Questions about a plan? <a href="index.html#enquire">Send an enquiry</a>.</p>' if SHOW_ENQUIRY_FORM else ""
    return f'''{packs_html(on_pricing)}
    <div class="member-head"><h3 class="h3">Memberships</h3><p>Train every week? Save more on a longer plan. The figure is the weekly price.</p></div>
    {chooser(on_pricing)}
    {price_table()}
    {ask}'''
def enquiry_block():
    if not SHOW_ENQUIRY_FORM: return ""
    # One block. Delete by setting SHOW_ENQUIRY_FORM = False and re-running.
    return f'''<!-- Enquiry form: set SHOW_ENQUIRY_FORM = False in tools/build-prototype.py to remove it. -->
<div class="enquire" id="enquire">
  <div class="enquire__aside">
    <h2 id="enquire-h">Send an enquiry.</h2>
    <p>Name, email, enquiry type and message are required. Phone is optional. Or reach us directly.</p>
    <ul class="enquire__contacts">
      <li><span>Phone</span><a href="{TEL}" data-ga="call_click" data-loc="enquire">{PHONE}</a></li>
      <li><span>Email</span><a href="mailto:{EMAIL}" data-ga="email_click" data-loc="enquire">{EMAIL}</a></li>
      <li><span>Instagram</span><a href="{IG}" target="_blank" rel="noopener">@upacutboxing</a></li>
    </ul>
  </div>
  <form class="enquiry" data-enquiry action="{WEB3FORMS_ENDPOINT}" method="POST" aria-labelledby="enquire-h">
    <input type="hidden" name="access_key" value="{WEB3FORMS_ACCESS_KEY}">
    <input type="hidden" name="subject" value="New website enquiry - Upacut">
    <input type="hidden" name="from_name" value="Upacut website">
    <div class="enquiry__hp"><label for="enquiry-bot">Leave this blank</label><input id="enquiry-bot" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true"></div>
    <div class="field"><label for="enquiry-name">Name</label><input id="enquiry-name" name="name" type="text" autocomplete="name" required minlength="2" maxlength="80" data-invalid="Enter your name." aria-describedby="enquiry-name-err"><p class="field__error" id="enquiry-name-err"></p></div>
    <div class="field"><label for="enquiry-email">Email</label><input id="enquiry-email" name="email" type="email" autocomplete="email" required maxlength="120" data-invalid="Enter a valid email address." aria-describedby="enquiry-email-err"><p class="field__error" id="enquiry-email-err"></p></div>
    <div class="field"><label for="enquiry-phone">Phone <span class="opt">(optional)</span></label><input id="enquiry-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" maxlength="24" data-invalid="Check the phone number." aria-describedby="enquiry-phone-err"><p class="field__error" id="enquiry-phone-err"></p></div>
    <div class="field"><label for="enquiry-type">Enquiry type</label><select id="enquiry-type" name="enquiry_type" required data-invalid="Choose an enquiry type." aria-describedby="enquiry-type-err"><option value="">Choose one</option><option>General</option><option>Membership</option><option>Sponsorship/partnership</option></select><p class="field__error" id="enquiry-type-err"></p></div>
    <div class="field"><label for="enquiry-message">Message</label><textarea id="enquiry-message" name="message" required minlength="2" maxlength="4000" rows="5" data-invalid="Enter a message." aria-describedby="enquiry-message-err"></textarea><p class="field__error" id="enquiry-message-err"></p></div>
    <div class="enquiry__status" data-enquiry-status role="alert" aria-live="assertive" tabindex="-1" hidden></div>
    <button class="btn" type="submit">Send enquiry {ARR}</button>
    <p class="enquiry__note">We use this only to reply. <a href="privacy-policy.html">Privacy policy</a>.</p>
  </form>
</div>'''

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
    return f'<h2>Download our app</h2><div class="foot__badges">{badges}</div>'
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
def footer(prefix="", on_pricing=False):
    p=prefix
    contact=f"{p}index.html#enquire" if SHOW_ENQUIRY_FORM else f"{p}index.html#find-us"
    buy=buy_href(on_pricing)
    tm=""
    if APP_IOS or APP_ANDROID:
        tm='<p class="foot__tm">Apple and the Apple logo are trademarks of Apple Inc., registered in the U.S. and other countries. App Store is a service mark of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC.</p>'
    return f'''<section class="final" aria-labelledby="final-h">
  <div class="wrap">
    <span class="label" style="color:#fff">The next bell</span>
    <h2 class="mega" id="final-h" style="margin-top:18px">See you <b data-next-day>Tuesday, 5:30 pm</b></h2>
    <div class="final__row">
      <p>One-hour classes, every level welcome. New here? Three classes for ${INTRO['price']}, valid for a year.</p>
      <div class="final__actions"><a class="btn btn--black" href="{buy}" data-ga="book_click" data-loc="final-intro">{INTRO_CTA} {ARR}</a><a class="textlink" href="{p}timetable.html#book" data-ga="book_click" data-loc="final">Book a class</a></div>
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
      <div><h2>Site</h2><ul><li><a href="{p}timetable.html">Timetable</a></li><li><a href="{p}memberships-pricing.html">Memberships &amp; pricing</a></li><li><a href="{p}index.html#since-1986">About Upacut</a></li><li><a href="{contact}">Contact</a></li><li><a href="{IG}" rel="noopener" target="_blank">Instagram</a></li><li><a href="{p}privacy-policy.html">Privacy policy</a></li></ul></div>
    </div>
    <div class="foot__mark" aria-hidden="true">UPACUT</div>
    <div class="foot__legal"><span>© <span data-year>2026</span> Upacut Boxing &amp; Fitness</span><span>Bookings powered by Vibefam</span></div>
    {tm}
  </div>
</footer>
<div class="dock" role="region" aria-label="Quick booking">
  <div class="dock__next">Next class<b data-next-when>Tuesday 5:30 pm</b></div>
  <a class="call" href="{TEL}" data-ga="call_click" data-loc="dock" aria-label="Call Upacut"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg></a>
  <a class="btn" href="{buy}" data-ga="book_click" data-loc="dock">{INTRO_CTA_SHORT} {ARR}</a>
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
 f"One-hour group boxing in Keilor East for every level, since 1986. New here? 3 classes for ${INTRO['price']}. Casual class ${CASUAL['price']}. Free parking. Book online.",
 "/", faq_ld()) + nav() + f'''
<main id="main">
<section class="hero" aria-labelledby="hero-h">
  <div class="hero__media">{pic("hero-ring",1308,1202,"Inside Upacut: the boxing ring under the bulldog crest, with red Upacut heavy bags lining both walls",eager=True)}</div>
  <div class="wrap hero__inner">
    <p class="kicker"><i aria-hidden="true"></i>Upacut Boxing &amp; Fitness · Since 1986</p>
    <h1 id="hero-h" class="mega"><span class="ln">Boxing.</span> <span class="ln"><span class="w">Keilor</span> <span class="w">East<span class="dot">.</span></span></span></h1>
    <div class="hero__row">
      <div class="hero__copy">
        <p>One-hour classes for every level, from beginners to fighters. A welcoming room, <span data-years>40</span> years strong.</p>
        <div class="hero__ctas">
          <a class="btn" href="{BUY}" data-ga="book_click" data-loc="hero-intro">{INTRO_CTA} {ARR}</a>
          <a class="btn btn--ghost" href="timetable.html#book" data-ga="book_click" data-loc="hero">Book a class</a>
        </div>
      </div>
      <a class="bell" href="#book" data-ga="book_click" data-loc="hero-bell" aria-label="Book the next class">
        <span class="bell__label"><span>Next class · Group Boxing</span><span>All levels</span></span>
        <span class="bell__when" data-next-when>Tuesday 5:30 pm</span>
        <span class="bell__clock"><span data-next-clock>00:00:00</span><small data-next-clock-label>until the bell</small></span>
        <span class="bell__go">Book this class {ARR}</span>
      </a>
    </div>
  </div>
</section>

<div class="ticker" aria-hidden="true"><div class="ticker__track">''' + "".join(f"<span>{t}</span>" for t in ["Group boxing","Every level","60 minutes",INTRO_CTA,f"Casual ${CASUAL['price']}","Welcoming room","Since 1986","Keilor East","Niddrie","Airport West","Essendon","Avondale Heights"]*2) + f'''</div></div>

<section class="sec sec--bone" id="first-class" aria-labelledby="r1-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="label"><span class="r">R1</span> — First class</p><h2 class="h2" id="r1-h">Never boxed?<br>Good. Start here.</h2></div>
      <div class="sec-head__side"><p class="lede">Every level is welcome, from beginners to fighters. Your first class is a full hour, same as everyone else's, in a room that wants you there.</p></div>
    </div>
    <div class="steps">
      <div class="step rise"><span class="n">01</span><div><h3>Book</h3><p>Pick a class on the timetable and book in Vibefam. Plans change? Cancel up to 1 hour before.</p></div></div>
      <div class="step rise"><span class="n">02</span><div><h3>Park</h3><p>Free parking at the front and rear of Unit 7/22 Disney Ave, Keilor East. Arrive 10 minutes early.</p></div></div>
      <div class="step rise"><span class="n">03</span><div><h3>Glove up</h3><p>Wear comfortable training gear, bring water. No gloves? Borrow a pair from us.</p></div></div>
      <div class="step rise"><span class="n">04</span><div><h3>Box</h3><p>Sixty minutes, coached from the first bell to the last. Every level trains in the same room.</p></div></div>
    </div>
    <div class="steps-cta"><a class="btn" href="{BUY}" data-ga="book_click" data-loc="r1-intro">{INTRO_CTA} {ARR}</a><span class="label muted">or a casual class for ${CASUAL['price']}</span></div>
  </div>
</section>

<section class="sec sec--black on-dark" id="the-class" aria-labelledby="r2-h">
  <div class="wrap split">
    <div class="split__media"><figure>{pic("bag-work",1200,1247,"Members throwing combinations on the red Upacut heavy bags during a group class",sizes="(max-width:1080px) 100vw, 50vw")}</figure></div>
    <div>
      <p class="label"><span class="r">R2</span> — The class</p>
      <h2 class="h2" id="r2-h" style="margin-top:24px">One room.<br>Every level.</h2>
      <p class="lede" style="margin-top:32px;color:#e2dfd8">Beginners and fighters share the same floor, the same bags and the same hour of coaching. Every class is a full hour. You work at your level.</p>
      <table class="spec">
        <tr><th scope="row">Class</th><td>Group Boxing</td></tr>
        <tr><th scope="row">Length</th><td>60 minutes, coached</td></tr>
        <tr><th scope="row">Level</th><td>All levels — no experience needed</td></tr>
        <tr><th scope="row">Days</th><td>Mon · Tue · Wed · Thu · Sat</td></tr>
        <tr><th scope="row">Inside</th><td>Full-size ring, rows of heavy bags, pads, weighted equipment, strength and conditioning, cardio</td></tr>
        <tr><th scope="row">Cost</th><td>Casual ${CASUAL['price']} · 3 classes ${INTRO['price']} · 10 classes ${TEN['price']} · memberships from ${FROM_WEEK} weekly</td></tr>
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
      <div class="sec-head__side"><p class="lede">Five classes weekly. The red marker is the next one on.</p><a class="textlink" href="#book">Jump to live booking</a></div>
    </div>
    {timetable()}
    {embed("classes")}
  </div>
</section>

{app_section("home")}

<section class="sec sec--red" id="memberships" aria-labelledby="r4-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="label" style="color:#fff"><span style="color:#000">R4</span> — Packs</p><h2 class="h2" id="r4-h">Three for ${INTRO['price']}.</h2></div>
      <div class="sec-head__side"><p class="lede">The introduction pack is 3 one-hour classes, valid for a year. Casual is ${CASUAL['price']}. Ten classes is ${TEN['price']}.</p></div>
    </div>
    {pricing_block()}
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
    <p class="lede" style="text-align:center;margin:28px auto 0">A strong community, in the one room. Every level welcome.</p>
    <div class="years"><span>1986</span><span class="years__bar" aria-hidden="true"></span><span><span data-years>40</span> years strong</span></div>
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
        <li><span>Instagram</span><span><a href="{IG}" target="_blank" rel="noopener">@upacutboxing</a></span></li>
      </ul>
      <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="{BUY}" data-ga="book_click" data-loc="find-intro">{INTRO_CTA} {ARR}</a><a class="btn btn--ghost" href="{MAPS}" target="_blank" rel="noopener">Directions</a></div>
    </div>
    <div class="map"><iframe title="Map to Upacut Boxing &amp; Fitness, Unit 7/22 Disney Ave, Keilor East" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Upacut+Boxing+and+Fitness,+Unit+7%2F22+Disney+Ave,+Keilor+East+VIC+3033&amp;z=16&amp;output=embed"></iframe></div>
  </div>
  <div class="wrap">{enquiry_block()}</div>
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
      <p class="lede" style="color:#e2dfd8">Book below in Vibefam. Cancel up to 1 hour before. New here? <a href="{BUY}" data-ga="book_click" data-loc="tt-intro">3 classes for ${INTRO['price']}</a>. A casual class is ${CASUAL['price']}.</p>
      <a class="bell" href="#book" data-ga="book_click" data-loc="tt-bell" aria-label="Book the next class">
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
mp = head("Class Packs &amp; Memberships Keilor East | Upacut",
 f"New to Upacut? 3 classes for ${INTRO['price']}, valid 1 year. Casual class ${CASUAL['price']}. 10 classes ${TEN['price']}. Memberships from ${FROM_WEEK} weekly in Keilor East.",
 "/memberships-pricing") + nav() + f'''
<main id="main">
<section class="sec sec--red" style="padding-top:180px">
  <div class="wrap">
    <p class="label" style="color:#fff">Class packs and memberships</p>
    <h1 class="h2" style="margin:24px 0 28px;font-size:clamp(56px,8vw,140px)">Three for ${INTRO['price']}<br>in Keilor East.</h1>
    <p class="lede" style="margin-bottom:48px">The introduction pack is the way in: 3 one-hour classes, valid for a year.</p>
    {pricing_block(on_pricing=True)}
    <div style="margin-top:64px">{embed("packages",h=900,hm=1100)}</div>
  </div>
</section>
{app_section("memberships")}
</main>
''' + footer(on_pricing=True)
open("memberships-pricing.html","w").write(mp)

# ================= PRIVACY =================
# The legal entity is named only in this page. Do not add it to the footer or other pages.
pp = head("Privacy Policy | Upacut Boxing &amp; Fitness",
 "How Upacut Boxing &amp; Fitness handles personal information on this website, the enquiry form, Vibefam bookings, Google Maps and analytics.",
 "/privacy-policy") + nav() + f'''
<main id="main" class="legal">
  <div class="wrap">
    <p class="label"><span class="r">Privacy</span> — Upacut Boxing &amp; Fitness</p>
    <h1 class="h2" style="margin-top:18px">Privacy policy.</h1>
    <p class="lede" style="margin-top:20px">Last updated 13 December 2026.</p>
    <div class="prose">
      <h2>Who this policy is from</h2>
      <p>This website is operated by <strong>Van Der Byl Group Pty Ltd (ACN 698 012 654, ABN 48 698 012 654)</strong>, trading as Upacut Boxing &amp; Fitness. In this policy, “we”, “us” and “our” mean that company.</p>
      <p>We handle personal information under the Privacy Act 1988 (Cth) and the Australian Privacy Principles. This policy covers this website (teamupacut.com), the enquiry form on it, class bookings and purchases made through Vibefam (including the member app), Google Maps on the Find us section, analytics if we switch them on, and our gym at Unit 7/22 Disney Ave, Keilor East.</p>
      <h2>What we collect</h2>
      <p><strong>Enquiry form.</strong> If you write to us here, we collect your name, email address, enquiry type (general, membership, or sponsorship/partnership), your message, and your phone number if you choose to give one.</p>
      <p><strong>Bookings, packs and memberships.</strong> When you book a class or buy a pack or membership, Vibefam collects what it needs to run your account, typically your name, email, phone number and booking history. Card and bank details are handled by Vibefam’s payment processors. This website does not store your card number.</p>
      <p><strong>At the gym and in the app.</strong> We may hold details you give us so we can train you safely, such as an emergency contact and answers on a pre-exercise questionnaire (injuries or other health information you choose to share). Health information is sensitive information under the Privacy Act. We only collect it when it is reasonably necessary for a safe class. The enquiry form on this website does not ask for health information.</p>
      <p><strong>Technical information.</strong> Loading a page can create ordinary server logs, such as an IP address and the page requested. If Google Analytics is switched on, Google Analytics 4 may collect pages viewed, a client identifier and approximate location. The map on Find us is a Google Maps embed: your browser contacts Google when that map loads. If a Google Places key is configured, reviews are requested in your browser and are not stored on our website.</p>
      <h2>How we collect it</h2>
      <p>We collect it from you when you use the enquiry form, book or buy in Vibefam, email or call us, speak to us at the gym, or fill in a form we ask you to complete. We also receive it from someone else when they are entitled to give it, for example a parent or guardian for a child under 14, another family member writing on your behalf, or a practitioner sending a clearance you asked them to send.</p>
      <h2>How we use it</h2>
      <p>We use personal information to reply to enquiries, book you into classes, manage packs and memberships, take payment and send receipts, keep training reasonably safe, tell you about class changes, and, where the law allows or you have asked, tell you about the timetable and the gym. You can opt out of marketing at any time. We also use it to look after this website, including which pages are used when analytics is on, and to meet legal duties and handle incidents or complaints. We do not sell personal information.</p>
      <h2>Who we share it with</h2>
      <ul>
        <li><a href="https://web3forms.com/privacy" target="_blank" rel="noopener">Web3Forms</a>, which receives the enquiry form and emails it to {EMAIL}. We do not keep a separate database of form submissions on this website.</li>
        <li>Vibefam, our booking and member platform, which stores profiles, bookings, attendance and payment records for us.</li>
        <li>Payment processors used by Vibefam, when you pay.</li>
        <li>Google, when you load Google Maps, and when Google Analytics or Google Places is enabled. See <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google’s Privacy Policy</a> and <a href="https://policies.google.com/terms" target="_blank" rel="noopener">Google’s Terms of Service</a>.</li>
        <li>The email provider that delivers our mail.</li>
        <li>Professional advisers, where we need them.</li>
        <li>Emergency services, if something happens at the gym.</li>
        <li>A regulator, court or law-enforcement agency, if the law requires it.</li>
        <li>A buyer of the business, if the gym is sold, under confidentiality arrangements.</li>
      </ul>
      <p>Some of these providers store or process information outside Australia, including in the United States and the European Union. We take reasonable steps so that overseas recipients handle it in line with the Australian Privacy Principles.</p>
      <h2>Security and how long we keep it</h2>
      <p>We take reasonable steps to protect personal information from misuse, loss and unauthorised access. No website or email is perfectly secure. If you think something has gone wrong, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      <p>We keep information for as long as we need it for the reason we collected it, and for a further period where the law, our accounts or the running of the gym require it. Health information collected at the gym is generally kept for seven years after your last visit. When we no longer need information, we delete it or de-identify it. A copy of an enquiry is emailed to us, and we keep that email while we need it to handle the enquiry and our records.</p>
      <h2>Your choices</h2>
      <p>You can ask for access to the personal information we hold about you, and ask us to correct it if it is wrong, out of date or incomplete. You can opt out of marketing by the unsubscribe link or by emailing us. You can ask us to delete information, unless we still need it for a legal duty. Email <a href="mailto:{EMAIL}">{EMAIL}</a>. We aim to respond within 30 days.</p>
      <h2>Children and young people</h2>
      <p>Upacut is designed for and welcomes people of all ages, including those under 18. For anyone under 18, we require the consent of a parent or guardian. For a child under 14, a parent or guardian must provide that child’s personal information on the child’s behalf. We do not knowingly collect personal information directly from anyone under 14 through this website. If you believe we have, email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will delete it.</p>
      <h2>Complaints</h2>
      <p>If you think we have mishandled your information, email <a href="mailto:{EMAIL}">{EMAIL}</a>. We will acknowledge the complaint and aim to resolve it within 30 days. If you are not satisfied, you can contact the Office of the Australian Information Commissioner at <a href="https://www.oaic.gov.au" target="_blank" rel="noopener">oaic.gov.au</a>, on 1300 363 992, or by post to GPO Box 5288, Sydney NSW 2001.</p>
      <h2>Contact</h2>
      <p><strong>Van Der Byl Group Pty Ltd (ACN 698 012 654, ABN 48 698 012 654)</strong><br>Trading as Upacut Boxing &amp; Fitness<br>Unit 7/22 Disney Ave, Keilor East VIC 3033<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Phone: <a href="{TEL}">{PHONE}</a></p>
      <h2>Changes</h2>
      <p>We may update this policy. The current version is this page. If a change is significant for members, we will take reasonable steps to say so, such as by email or a note at the gym.</p>
    </div>
  </div>
</main>
''' + footer()
open("privacy-policy.html","w").write(pp)

pages=["index.html","timetable.html","memberships-pricing.html","privacy-policy.html"]
banned=["lock-in","lock in","no contract","free trial","personal training","fighter membership","sfyris","[confirm","commitment","kids class"]
for fn in pages:
    text=open(fn,encoding="utf-8").read().lower()
    for b in banned:
        if b in text:
            raise SystemExit(f"banned phrase {b!r} in {fn}")
    if fn!="privacy-policy.html" and ("Van Der Byl" in open(fn,encoding="utf-8").read() or "698 012 654" in open(fn,encoding="utf-8").read()):
        raise SystemExit(f"entity leaked into {fn}")
priv=open("privacy-policy.html",encoding="utf-8").read()
if "ACN 698 012 654" not in priv or "ABN 48 698 012 654" not in priv:
    raise SystemExit("privacy policy missing ACN/ABN labels")
if 'href="http' in open("index.html",encoding="utf-8").read().split("<head>",1)[-1].split("</head>",1)[0]:
    pass
print("built", "form-on" if SHOW_ENQUIRY_FORM else "form-off", "key-placeholder" if WEB3FORMS_ACCESS_KEY=="YOUR_ACCESS_KEY" else "key-set")
