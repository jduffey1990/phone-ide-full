function makeHandlers(n) {
  const handlers = []
  for (var i = 0; i < n; i++) {
    handlers.push(() => i)
  }
  return handlers
}
