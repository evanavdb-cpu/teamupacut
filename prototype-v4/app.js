/* Upacut v4 — tiny, dependency-free behaviour layer */
(() => {
  const VF_CLASSES = "https://bookings.vibefam.com/upacutboxingandfitness/classes#widget";
  const TZ = "Australia/Melbourne";
  // Regular timetable (Melbourne time). day: 0=Sun … 6=Sat
  const CLASSES = [
    { d: 1, s: [18, 0], e: [19, 0] },
    { d: 2, s: [17, 30], e: [18, 30] },
    { d: 3, s: [17, 30], e: [18, 30] },
    { d: 4, s: [17, 30], e: [18, 30] },
    { d: 6, s: [9, 0], e: [10, 0] },
  ];
  const DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  const SHORT = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

  // --- Melbourne "now" as minutes into the week ---
  function melNow() {
    const p = Object.fromEntries(new Intl.DateTimeFormat("en-AU", { timeZone: TZ, weekday: "short", hour: "numeric", minute: "numeric", second: "numeric", hourCycle: "h23" })
      .formatToParts(new Date()).map(x => [x.type, x.value]));
    const d = SHORT.indexOf(p.weekday);
    return { d, sec: ((d * 24 + +p.hour) * 60 + +p.minute) * 60 + +p.second };
  }
  const fmtTime = ([h, m]) => `${((h + 11) % 12) + 1}:${String(m).padStart(2, "0")} ${h < 12 ? "am" : "pm"}`;
  function nextClass() {
    const now = melNow(), WEEK = 7 * 86400;
    let best = null;
    for (const c of CLASSES) {
      const start = ((c.d * 24 + c.s[0]) * 60 + c.s[1]) * 60, end = ((c.d * 24 + c.e[0]) * 60 + c.e[1]) * 60;
      if (now.sec >= start && now.sec < end) return { c, live: true, left: end - now.sec, today: true };
      let delta = start - now.sec; if (delta <= 0) delta += WEEK;
      if (!best || delta < best.left) best = { c, live: false, left: delta, today: c.d === now.d };
    }
    best.tomorrow = best.c.d === (now.d + 1) % 7;
    return best;
  }
  const dayWord = n => n.today ? "Today" : n.tomorrow ? "Tomorrow" : DAYS[n.c.d];
  const pad = v => String(v).padStart(2, "0");
  function clock(sec) {
    const d = Math.floor(sec / 86400), h = Math.floor(sec % 86400 / 3600), m = Math.floor(sec % 3600 / 60), s = sec % 60;
    return d ? `${d}d ${pad(h)}:${pad(m)}` : `${pad(h)}:${pad(m)}:${pad(s)}`;
  }
  function paint() {
    const n = nextClass(), when = `${dayWord(n)} ${fmtTime(n.c.s)}`;
    document.querySelectorAll("[data-next-when]").forEach(el => el.textContent = n.live ? "On now" : when);
    document.querySelectorAll("[data-next-day]").forEach(el => el.textContent = n.live ? "right now" : `${dayWord(n).toLowerCase() === "today" ? "today" : dayWord(n)}, ${fmtTime(n.c.s)}`);
    document.querySelectorAll("[data-next-clock]").forEach(el => el.textContent = n.live ? clock(n.left) : clock(n.left));
    document.querySelectorAll("[data-next-clock-label]").forEach(el => el.textContent = n.live ? "until the final bell" : "until the bell");
    const now = melNow();
    document.querySelectorAll(".tt li[data-day]").forEach(li => {
      const d = +li.dataset.day;
      li.classList.toggle("is-today", d === now.d);
      li.classList.toggle("is-next", d === n.c.d);
      const tag = li.querySelector(".tag"); if (tag) tag.textContent = n.live && d === n.c.d ? "On now" : "Next up";
    });
  }
  paint(); setInterval(paint, 1000);

  // --- nav: solid on scroll + progress bar ---
  const nav = document.querySelector(".nav");
  const onScroll = () => {
    const y = scrollY, max = document.documentElement.scrollHeight - innerHeight;
    nav && nav.classList.toggle("is-solid", y > 40);
    nav && nav.style.setProperty("--p", max > 0 ? (y / max).toFixed(4) : 0);
  };
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  // --- mobile menu ---
  const mb = document.querySelector(".menu-btn");
  mb && mb.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    mb.setAttribute("aria-expanded", open); mb.textContent = open ? "Close" : "Menu";
    document.body.style.overflow = open ? "hidden" : "";
  });
  document.querySelectorAll(".nav ul a").forEach(a => a.addEventListener("click", () => { if (nav.classList.contains("is-open")) mb.click(); }));

  // --- membership chooser (prices are generated into #membership-data) ---
  let PRICES = null;
  const priceData = document.getElementById("membership-data");
  if (priceData) { try { PRICES = JSON.parse(priceData.textContent); } catch (e) { PRICES = null; } }
  const state = { freq: "2x", term: "12" };
  const ch = document.querySelector("[data-chooser]");
  if (ch && PRICES) {
    const render = () => {
      const k = `${state.freq}|${state.term}`, v = PRICES[k];
      const bits = String(v.p).split(".");
      ch.querySelector("[data-price-d]").textContent = bits[0];
      ch.querySelector("[data-price-c]").textContent = bits[1] ? "." + bits[1] : "";
      ch.querySelector("[data-plan-name]").textContent = v.name;
      ch.querySelector("[data-plan-classes]").textContent = state.freq === "2x" ? "2 classes a week" : "Every class on the timetable";
      ch.querySelector("[data-plan-term]").textContent = state.term === "12" ? "12 months" : "6 months";
      ch.querySelectorAll("[data-set]").forEach(b => { const [key, val] = b.dataset.set.split(":"); b.setAttribute("aria-pressed", state[key] === val); });
    };
    ch.querySelectorAll("[data-set]").forEach(b => b.addEventListener("click", () => { const [k, v] = b.dataset.set.split(":"); state[k] = v; render(); }));
    render();
  }

  // --- 1986 → today bar ---
  document.querySelectorAll("[data-years]").forEach(el => {
    const y = new Date().getFullYear(); el.textContent = y - 1986;
  });

  // --- embeds: hide loader once iframe has loaded ---
  document.querySelectorAll(".embed__frame iframe").forEach(f => f.addEventListener("load", () => { const l = f.parentElement.querySelector(".loading"); l && l.remove(); }));

  // --- Google reviews: fetched live (Places API terms forbid storing them), top-rated first ---
  const rv = document.querySelector("[data-reviews]");
  if (rv && rv.dataset.key) {
    const load = async () => {
      try {
        await new Promise((ok, bad) => {
          window.__upacutMaps = ok;
          const s = document.createElement("script");
          s.src = `https://maps.googleapis.com/maps/api/js?key=${encodeURIComponent(rv.dataset.key)}&v=weekly&loading=async&callback=__upacutMaps`;
          s.async = true; s.onerror = bad; document.head.append(s);
        });
        const { Place } = await google.maps.importLibrary("places");
        let place;
        if (rv.dataset.place) place = new Place({ id: rv.dataset.place });
        else ({ places: [place] } = await Place.searchByText({ textQuery: "Upacut Boxing and Fitness, 7/22 Disney Ave, Keilor East VIC 3033", fields: ["id"] }));
        await place.fetchFields({ fields: ["rating", "userRatingCount", "reviews", "googleMapsURI"] });
        if (place.rating) rv.querySelector("[data-rv-rating]").textContent = place.rating.toFixed(1);
        if (place.userRatingCount) rv.querySelector("[data-rv-count]").textContent = place.userRatingCount;
        if (place.googleMapsURI) rv.querySelector("[data-rv-maps]").href = place.googleMapsURI;
        const top = (place.reviews || []).filter(r => r.text)
          .sort((a, b) => (b.rating - a.rating) || ((b.publishTime || 0) - (a.publishTime || 0))).slice(0, 4);
        if (!top.length) return;
        const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };
        const list = rv.querySelector("[data-rv-list]");
        list.replaceChildren(...top.map(r => {
          const fig = el("figure", "quote"), a = r.authorAttribution || {};
          fig.style.margin = "0";
          fig.append(el("div", "stars rv-stars", "★".repeat(Math.round(r.rating || 0))));
          fig.lastChild.setAttribute("aria-label", `${r.rating} out of 5 stars`);
          fig.append(el("blockquote", "rv-text", r.text));
          const by = el("footer", "rv-by");
          if (a.photoURI) { const img = el("img"); img.src = a.photoURI; img.alt = ""; img.width = img.height = 36; img.referrerPolicy = "no-referrer"; by.append(img); }
          const who = el("div");
          const name = el(a.uri ? "a" : "span", "rv-name", a.displayName || "Google user");
          if (a.uri) { name.href = a.uri; name.target = "_blank"; name.rel = "noopener"; }
          who.append(name, el("span", "label muted", r.relativePublishTimeDescription || ""));
          by.append(who);
          if (r.googleMapsURI) { const src = el("a", "rv-src label", "View on Google"); src.href = r.googleMapsURI; src.target = "_blank"; src.rel = "noopener"; by.append(src); }
          fig.append(by);
          return fig;
        }));
        rv.querySelector("[data-rv-attr]").hidden = false;
      } catch (err) { console.warn("Google reviews unavailable", err); }
    };
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); load(); } }, { rootMargin: "800px 0px" });
    io.observe(rv);
  }

  // --- enquiry form (remove with SHOW_ENQUIRY_FORM in tools/build-prototype.py) ---
  const enquiry = document.querySelector("[data-enquiry]");
  if (enquiry) {
    const status = enquiry.querySelector("[data-enquiry-status]");
    const keyInput = enquiry.querySelector("[name=access_key]");
    const PLACEHOLDER = "YOUR_ACCESS_KEY";
    const setStatus = (kind, msg) => {
      status.hidden = false;
      status.dataset.state = kind;
      status.textContent = msg;
      status.focus();
    };
    const fieldError = (el, msg) => {
      const err = document.getElementById(el.getAttribute("aria-describedby"));
      if (err) err.textContent = msg || "";
      el.setAttribute("aria-invalid", msg ? "true" : "false");
    };
    enquiry.querySelectorAll("input, select, textarea").forEach(el => {
      if (!el.dataset.invalid) return;
      el.addEventListener("invalid", () => fieldError(el, el.dataset.invalid || el.validationMessage));
      el.addEventListener("input", () => { if (el.getAttribute("aria-invalid") === "true" && el.checkValidity()) fieldError(el, ""); });
    });
    enquiry.addEventListener("submit", async (e) => {
      const bot = enquiry.querySelector("[name=botcheck]");
      if (bot && bot.checked) {
        e.preventDefault();
        enquiry.reset();
        setStatus("ok", "Sent. We'll reply by email.");
        return;
      }
      const phone = enquiry.querySelector("[name=phone]");
      const digits = phone.value.replace(/\D/g, "");
      if (phone.value.trim() && digits.length < 8) {
        e.preventDefault();
        fieldError(phone, phone.dataset.invalid);
        phone.focus();
        return;
      }
      fieldError(phone, "");
      if (!enquiry.checkValidity()) return;
      e.preventDefault();
      const key = (keyInput.value || "").trim();
      if (!key || key === PLACEHOLDER) {
        setStatus("err", "This form isn't switched on yet. Email info@teamupacut.com or call 0430 306 707.");
        return;
      }
      const btn = enquiry.querySelector("[type=submit]");
      const idle = btn.innerHTML;
      btn.disabled = true;
      btn.textContent = "Sending…";
      try {
        enquiry.querySelector("[name=from_name]").value = enquiry.querySelector("[name=name]").value.trim();
        enquiry.querySelector("[name=subject]").value = "Upacut website enquiry: " + enquiry.querySelector("[name=enquiry_type]").value;
        const res = await fetch(enquiry.action, { method: "POST", body: new FormData(enquiry), headers: { Accept: "application/json" } });
        const json = await res.json().catch(() => ({}));
        if (res.ok && json.success) {
          enquiry.reset();
          enquiry.querySelectorAll("[aria-invalid]").forEach(el => el.setAttribute("aria-invalid", "false"));
          setStatus("ok", "Sent. We'll reply to the email you gave us.");
          if (typeof window.gtag === "function") window.gtag("event", "enquiry_submit", { location: "enquire" });
        } else setStatus("err", "That didn't send. Email info@teamupacut.com or call 0430 306 707.");
      } catch (err) {
        setStatus("err", "That didn't send. Email info@teamupacut.com or call 0430 306 707.");
      } finally {
        btn.disabled = false;
        btn.innerHTML = idle;
      }
    });
  }

  // --- GA4 events (gtag is only present when PUBLIC_GA4_ID is set in production) ---
  document.addEventListener("click", e => {
    const a = e.target.closest("[data-ga]"); if (!a || typeof window.gtag !== "function") return;
    window.gtag("event", a.dataset.ga, { link_url: a.href || "", location: a.dataset.loc || "" });
  });
})();
