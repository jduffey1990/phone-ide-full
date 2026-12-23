function* take(n, iterable) {
  if (n <= 0) return
  for (const value of iterable) {
    yield value
    if (--n === 0) return
  }
}
