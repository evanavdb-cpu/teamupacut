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

  // --- membership chooser ---
  const PRICES = {
    "2x|12": { p: "31.99", name: "2× a week · 12 months" },
    "2x|6": { p: "36.99", name: "2× a week · 6 months" },
    "unl|12": { p: "41.99", name: "Unlimited · 12 months" },
    "unl|6": { p: "46.99", name: "Unlimited · 6 months" },
  };
  const state = { freq: "2x", term: "12" };
  const ch = document.querySelector("[data-chooser]");
  if (ch) {
    const render = () => {
      const k = `${state.freq}|${state.term}`, v = PRICES[k];
      const [dollars, cents] = v.p.split(".");
      ch.querySelector("[data-price-d]").textContent = dollars;
      ch.querySelector("[data-price-c]").textContent = "." + cents;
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

  // --- GA4 events (gtag is only present when PUBLIC_GA4_ID is set in production) ---
  document.addEventListener("click", e => {
    const a = e.target.closest("[data-ga]"); if (!a || typeof window.gtag !== "function") return;
    window.gtag("event", a.dataset.ga, { link_url: a.href || "", location: a.dataset.loc || "" });
  });
})();
