export const SITE = {
  name: 'Upacut Boxing & Fitness',
  legalName: 'Sfyris Enterprises Pty Ltd',
  url: 'https://teamupacut.com',
  founded: 1986,
  founder: 'John Sfyris',
  founderNickname: 'Johnny',
  address: {
    street: 'Unit 7/22 Disney Ave',
    locality: 'Keilor East',
    region: 'VIC',
    postalCode: '3033',
    country: 'AU',
  },
  geo: { lat: -37.7328453, lng: 144.8556985 },
  areaServed: ['Keilor East', 'Niddrie', 'Airport West', 'Essendon', 'Avondale Heights'],
  // Placeholders until confirmed — keep .ph markup in the UI
  phoneDisplay: '[OFFICIAL PHONE]',
  phoneTel: 'tel:+61400000000',
  emailDisplay: '[OFFICIAL EMAIL]',
  emailMailto: 'mailto:[OFFICIAL EMAIL]',
  instagram: 'https://www.instagram.com/upacutboxing/',
  facebook: null as string | null, // hide until supplied
  mapsUrl:
    'https://www.google.com/maps/place/Upacut+Boxing+and+Fitness/@-37.7328453,144.8556985,17z/data=!3m2!1e3!4b1!4m6!3m5!1s0x6ad65eb96937ffd9:0x31bdd211ae617eb5!8m2!3d-37.7328453!4d144.8556985!16s%2Fg%2F11dfhxqcgb',
  mapsEmbed:
    'https://www.google.com/maps?q=Upacut+Boxing+and+Fitness,+Unit+7%2F22+Disney+Ave,+Keilor+East+VIC+3033&z=16&output=embed',
  priceRange: '$20–$46.99/week',
  ogImage: 'https://teamupacut.com/og-image.jpg',
  logo: 'https://teamupacut.com/crest.png',
  reviews: {
    rating: 4.9,
    count: 12,
    verified: false, // [VERIFY at launch]
    cards: [] as { text: string; author: string }[],
  },
  johnnyQuote: null as string | null,
} as const;

export const VF = {
  classes: 'https://bookings.vibefam.com/upacutboxingandfitness/classes#widget',
  packages: 'https://bookings.vibefam.com/upacutboxingandfitness/packages',
} as const;

export const PRICES = {
  '2x|12': { p: '31.99', name: '2× a week · 12 months' },
  '2x|6': { p: '36.99', name: '2× a week · 6 months' },
  'unl|12': { p: '41.99', name: 'Unlimited · 12 months' },
  'unl|6': { p: '46.99', name: 'Unlimited · 6 months' },
  walkin: '20',
} as const;
