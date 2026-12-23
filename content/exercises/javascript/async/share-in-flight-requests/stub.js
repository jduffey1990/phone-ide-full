function dedupe(fetchFn) {
  return (key) => fetchFn(key)
}
