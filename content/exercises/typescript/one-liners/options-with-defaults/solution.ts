type Options = { host?: string; port?: number }

export function address({ host = "localhost", port = 5432 }: Options = {}) {
  return `${host}:${port}`
}
