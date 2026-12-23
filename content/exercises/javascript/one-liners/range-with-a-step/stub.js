function range(start, end, step = 1) {
  return Array.from({ length: end - start }, (_, i) => start + i)
}
