export function nameOf(data: unknown): string | null {
  return typeof data === "object" && data !== null && "name" in data && typeof data.name === "string" ? data.name : null;
}
