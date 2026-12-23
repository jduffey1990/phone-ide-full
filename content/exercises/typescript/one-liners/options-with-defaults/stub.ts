type Options = { host?: string; port?: number }

export function address(opts: Options) {
  const host = opts.host || "localhost"
  const port = opts.port || 5432
  return `${host}:${port}`
}
