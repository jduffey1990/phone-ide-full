type Config = { host: string; port: number; debug: boolean }

export function parseConfig(input: unknown): Config {
  if (typeof input !== "object" || input === null) throw new Error("config must be an object")
  const { host, port, debug = false } = input as Record<string, unknown>
  if (typeof host !== "string" || host === "") throw new Error("host must be a non-empty string")
  if (typeof port !== "number" || !Number.isInteger(port)) throw new Error("port must be a whole number")
  if (typeof debug !== "boolean") throw new Error("debug must be a boolean")
  return { host, port, debug }
}
