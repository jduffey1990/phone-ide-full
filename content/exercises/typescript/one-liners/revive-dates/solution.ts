export function reviveDates(text: string): unknown {
  return JSON.parse(text, (key, val) => (key === "at" ? new Date(val) : val));
}
