export type FaqItem = {
  q: string;
  a: string;
  /** If true, answer contains a placeholder — omit from FAQPage JSON-LD */
  hasPlaceholder?: boolean;
};

export const FAQ_ITEMS: FaqItem[] = [
  {
    q: 'Do I need boxing experience?',
    a: 'No. Group Boxing is coached for all levels, and beginners train in the same room as everyone else. Your coach shows you what to do from the first bell.',
  },
  {
    q: 'What does it cost?',
    a: 'A walk-in class is $20. Memberships start at $31.99 a week (2× a week, 12 months). Unlimited is $41.99 a week on 12 months or $46.99 on 6 months.',
  },
  {
    q: 'When are classes?',
    a: 'Monday 6:00–7:00 pm, Tuesday to Thursday 5:30–6:30 pm, and Saturday 9:00–10:00 am. Every class runs for 60 minutes. Friday and Sunday are rest days.',
  },
  {
    q: 'Can I cancel a booking?',
    a: 'Yes. Cancel in Vibefam up to 1 hour before your class starts.',
  },
  {
    q: 'Where do I park?',
    a: "Free parking at the front and rear of Unit 7/22 Disney Ave, Keilor East. We're a few minutes from Niddrie, Airport West, Essendon and Avondale Heights.",
  },
  {
    q: 'What should I bring?',
    a: 'Comfortable training gear and a water bottle. Gloves and wraps: [CONFIRM whether first-timers can borrow or buy them on the day].',
    hasPlaceholder: true,
  },
];

/** Contact-page subset */
export const FAQ_CONTACT: FaqItem[] = FAQ_ITEMS.filter((item) =>
  ['When are classes?', 'Where do I park?', 'Can I cancel a booking?', 'What does it cost?'].includes(item.q),
);
