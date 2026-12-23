function total(prices) {
  return prices.reduce((cents, p) => cents + Math.round(p * 100), 0) / 100
}
