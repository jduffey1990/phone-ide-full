enum Level {
  Low,
  Mid,
  High,
}

export function levelNames(): string[] {
  return Object.values(Level).filter((v): v is string => typeof v === "string")
}
