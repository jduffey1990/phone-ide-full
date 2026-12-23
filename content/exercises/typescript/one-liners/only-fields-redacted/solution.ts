export function onlyFields(value: Record<string, unknown>, fields: string[]): string {
  return JSON.stringify(value, fields);
}

export function redacted(value: unknown): string {
  return JSON.stringify(value, (key, val) => (key === "password" ? undefined : val));
}
