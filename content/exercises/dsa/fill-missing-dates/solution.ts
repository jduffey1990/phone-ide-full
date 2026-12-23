type DayRecord = { date: string; timestamp: string; value: number };

export function fillMissingDates(
  data: DayRecord[],
  start: string,
  end: string,
): DayRecord[] {
  const existing = new Set(data.map((item) => item.date));
  const result = [...data];

  const current = new Date(start);
  const stop = new Date(end);
  while (current <= stop) {
    const key = current.toISOString().slice(0, 10);
    if (!existing.has(key)) {
      result.push({ date: key, timestamp: `${key}T05:00:00:000Z`, value: 0 });
    }
    current.setUTCDate(current.getUTCDate() + 1);
  }

  result.sort((a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : 0));
  return result;
}
