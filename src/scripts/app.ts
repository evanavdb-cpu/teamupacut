/* Upacut v4 — client behaviour (ported from prototype-v4/app.js) */
import { CLASSES, DAYS, SHORT } from '../data/timetable';

const VF_CLASSES = 'https://bookings.vibefam.com/upacutboxingandfitness/classes#widget';
const TZ = 'Australia/Melbourne';

function melNow() {
  const p = Object.fromEntries(
    new Intl.DateTimeFormat('en-AU', {
      timeZone: TZ,
      weekday: 'short',
      hour: 'numeric',
      minute: 'numeric',
      second: 'numeric',
      hourCycle: 'h23',
    })
      .formatToParts(new Date())
      .map((x) => [x.type, x.value]),
  );
  const d = SHORT.indexOf(p.weekday as (typeof SHORT)[number]);
  return { d, sec: ((d * 24 + +p.hour) * 60 + +p.minute) * 60 + +p.second };
}

const fmtTime = ([h, m]: [number, number]) =>
  `${((h + 11) % 12) + 1}:${String(m).padStart(2, '0')} ${h < 12 ? 'am' : 'pm'}`;

function nextClass() {
  const now = melNow();
  const WEEK = 7 * 86400;
  let best: { c: (typeof CLASSES)[number]; live: boolean; left: number; today: boolean; tomorrow?: boolean } | null =
    null;
  for (const c of CLASSES) {
    const start = ((c.d * 24 + c.s[0]) * 60 + c.s[1]) * 60;
    const end = ((c.d * 24 + c.e[0]) * 60 + c.e[1]) * 60;
    if (now.sec >= start && now.sec < end) return { c, live: true, left: end - now.sec, today: true };
    let delta = start - now.sec;
    if (delta <= 0) delta += WEEK;
    if (!best || delta < best.left) best = { c, live: false, left: delta, today: c.d === now.d };
  }
  if (!best) throw new Error('No classes configured');
  best.tomorrow = best.c.d === (now.d + 1) % 7;
  return best;
}

const dayWord = (n: ReturnType<typeof nextClass>) =>
  n.today ? 'Today' : n.tomorrow ? 'Tomorrow' : DAYS[n.c.d];
const pad = (v: number) => String(v).padStart(2, '0');

function clock(sec: number) {
  const d = Math.floor(sec / 86400);
  const h = Math.floor((sec % 86400) / 3600);
  const m = Math.floor((sec % 3600) / 60);
  const s = sec % 60;
  return d ? `${d}d ${pad(h)}:${pad(m)}` : `${pad(h)}:${pad(m)}:${pad(s)}`;
}

function paint() {
  const n = nextClass();
  const when = `${dayWord(n)} ${fmtTime(n.c.s)}`;
  document.querySelectorAll('[data-next-when]').forEach((el) => {
    el.textContent = n.live ? 'On now' : when;
  });
  document.querySelectorAll('[data-next-day]').forEach((el) => {
    el.textContent = n.live
      ? 'right now'
      : `${dayWord(n).toLowerCase() === 'today' ? 'today' : dayWord(n)}, ${fmtTime(n.c.s)}`;
  });
  document.querySelectorAll('[data-next-clock]').forEach((el) => {
    el.textContent = clock(n.left);
  });
  document.querySelectorAll('[data-next-clock-label]').forEach((el) => {
    el.textContent = n.live ? 'until the final bell' : 'until the bell';
  });
  const now = melNow();
  document.querySelectorAll('.tt li[data-day]').forEach((li) => {
    const d = +(li as HTMLElement).dataset.day!;
    li.classList.toggle('is-today', d === now.d);
    li.classList.toggle('is-next', d === n.c.d);
    const tag = li.querySelector('.tag');
    if (tag) tag.textContent = n.live && d === n.c.d ? 'On now' : 'Next up';
  });
}

paint();
setInterval(paint, 1000);

// --- nav: solid on scroll + progress bar ---
const nav = document.querySelector('.nav');
const onScroll = () => {
  const y = scrollY;
  const max = document.documentElement.scrollHeight - innerHeight;
  nav && nav.classList.toggle('is-solid', y > 40);
  nav && (nav as HTMLElement).style.setProperty('--p', max > 0 ? (y / max).toFixed(4) : '0');
};
addEventListener('scroll', onScroll, { passive: true });
onScroll();

// --- mobile menu ---
const mb = document.querySelector('.menu-btn');
mb &&
  mb.addEventListener('click', () => {
    const open = nav!.classList.toggle('is-open');
    mb.setAttribute('aria-expanded', String(open));
    mb.textContent = open ? 'Close' : 'Menu';
    document.body.style.overflow = open ? 'hidden' : '';
  });
document.querySelectorAll('.nav ul a').forEach((a) =>
  a.addEventListener('click', () => {
    if (nav?.classList.contains('is-open')) (mb as HTMLButtonElement).click();
  }),
);

// --- membership chooser ---
const PRICES: Record<string, { p: string; name: string }> = {
  '2x|12': { p: '31.99', name: '2× a week · 12 months' },
  '2x|6': { p: '36.99', name: '2× a week · 6 months' },
  'unl|12': { p: '41.99', name: 'Unlimited · 12 months' },
  'unl|6': { p: '46.99', name: 'Unlimited · 6 months' },
};
const state = { freq: '2x', term: '12' };
const ch = document.querySelector('[data-chooser]');
if (ch) {
  const render = () => {
    const k = `${state.freq}|${state.term}`;
    const v = PRICES[k];
    const [dollars, cents] = v.p.split('.');
    ch.querySelector('[data-price-d]')!.textContent = dollars;
    ch.querySelector('[data-price-c]')!.textContent = '.' + cents;
    ch.querySelector('[data-plan-name]')!.textContent = v.name;
    ch.querySelector('[data-plan-classes]')!.textContent =
      state.freq === '2x' ? '2 classes a week' : 'Every class on the timetable';
    ch.querySelector('[data-plan-term]')!.textContent = state.term === '12' ? '12 months' : '6 months';
    ch.querySelectorAll('[data-set]').forEach((b) => {
      const [key, val] = (b as HTMLElement).dataset.set!.split(':');
      b.setAttribute('aria-pressed', String(state[key as keyof typeof state] === val));
    });
  };
  ch.querySelectorAll('[data-set]').forEach((b) =>
    b.addEventListener('click', () => {
      const [k, v] = (b as HTMLElement).dataset.set!.split(':');
      state[k as keyof typeof state] = v;
      render();
    }),
  );
  render();
}

// --- 1986 → today bar ---
document.querySelectorAll('[data-years]').forEach((el) => {
  const y = new Date().getFullYear();
  el.textContent = String(y - 1986);
});
document.querySelectorAll('[data-year]').forEach((el) => {
  el.textContent = String(new Date().getFullYear());
});

// --- Vibefam embeds: IntersectionObserver lazy src + hide loader on load ---
const loadEmbed = (frame: HTMLElement) => {
  const iframe = frame.querySelector('iframe');
  if (!iframe) return;
  const src = iframe.dataset.src;
  if (src && !iframe.getAttribute('src')) iframe.setAttribute('src', src);
  iframe.addEventListener(
    'load',
    () => {
      const l = frame.querySelector('.loading');
      l && l.remove();
    },
    { once: true },
  );
};

document.querySelectorAll('.embed__frame').forEach((frame) => {
  const el = frame as HTMLElement;
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            loadEmbed(el);
            io.disconnect();
          }
        }
      },
      { rootMargin: '600px' },
    );
    io.observe(el);
  } else {
    loadEmbed(el);
  }
});

// --- GA4 events ---
document.addEventListener('click', (e) => {
  const a = (e.target as Element | null)?.closest?.('[data-ga]') as HTMLElement | null;
  if (!a || typeof (window as unknown as { gtag?: Function }).gtag !== 'function') return;
  (window as unknown as { gtag: Function }).gtag('event', a.dataset.ga, {
    link_url: (a as HTMLAnchorElement).href || '',
    location: a.dataset.loc || '',
  });
});

void VF_CLASSES;
