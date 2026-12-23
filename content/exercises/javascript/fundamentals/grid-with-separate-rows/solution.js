function grid(rows, cols) {
  return Array.from({ length: rows }, () => new Array(cols).fill(0))
}
