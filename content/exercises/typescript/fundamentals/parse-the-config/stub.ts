type Config = { host: string; port: number; debug: boolean }

export function parseConfig(input: unknown): Config {
  return input as Config
}
