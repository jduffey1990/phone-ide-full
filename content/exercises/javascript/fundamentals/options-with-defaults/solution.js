function connect({ host = "localhost", port = 5432 } = {}) {
  return `${host}:${port}`
}
