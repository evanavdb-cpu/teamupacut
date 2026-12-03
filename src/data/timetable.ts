/** Regular Group Boxing timetable in Australia/Melbourne time. day: 0=Sun … 6=Sat */
export type ClassSlot = {
  d: number;
  s: [number, number];
  e: [number, number];
  label: string;
  timeLabel: string;
  rest?: false;
};

export type RestDay = {
  d: number;
  rest: true;
  label: string;
};

export type DayRow = ClassSlot | RestDay;

export const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'] as const;
export const SHORT = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'] as const;

export const CLASSES: ClassSlot[] = [
  { d: 1, s: [18, 0], e: [19, 0], label: 'Mon', timeLabel: '6:00–7:00 pm' },
  { d: 2, s: [17, 30], e: [18, 30], label: 'Tue', timeLabel: '5:30–6:30 pm' },
  { d: 3, s: [17, 30], e: [18, 30], label: 'Wed', timeLabel: '5:30–6:30 pm' },
  { d: 4, s: [17, 30], e: [18, 30], label: 'Thu', timeLabel: '5:30–6:30 pm' },
  { d: 6, s: [9, 0], e: [10, 0], label: 'Sat', timeLabel: '9:00–10:00 am' },
];

export const WEEK: DayRow[] = [
  CLASSES[0],
  CLASSES[1],
  CLASSES[2],
  CLASSES[3],
  { d: 5, rest: true, label: 'Fri' },
  CLASSES[4],
  { d: 0, rest: true, label: 'Sun' },
];

export const openingHoursSpecification = [
  { '@type': 'OpeningHoursSpecification', dayOfWeek: 'Monday', opens: '18:00', closes: '19:00' },
  {
    '@type': 'OpeningHoursSpecification',
    dayOfWeek: ['Tuesday', 'Wednesday', 'Thursday'],
    opens: '17:30',
    closes: '18:30',
  },
  { '@type': 'OpeningHoursSpecification', dayOfWeek: 'Saturday', opens: '09:00', closes: '10:00' },
];

export const classTimesFooter = [
  'Mon 6:00–7:00 pm',
  'Tue–Thu 5:30–6:30 pm',
  'Sat 9:00–10:00 am',
  'Fri & Sun rest days',
];
