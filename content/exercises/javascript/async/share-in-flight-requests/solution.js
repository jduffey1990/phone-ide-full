function dedupe(fetchFn) {
  const inFlight = new Map()
  return (key) => {
    if (!inFlight.has(key)) {
      inFlight.set(
        key,
        fetchFn(key).finally(() => inFlight.delete(key)),
      )
    }
    return inFlight.get(key)
  }
}
