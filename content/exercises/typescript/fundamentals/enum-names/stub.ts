enum Level {
  Low,
  Mid,
  High,
}

export function levelNames(): string[] {
  return Object.keys(Level)
}
