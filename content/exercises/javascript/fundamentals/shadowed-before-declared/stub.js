const discount = 0.1

function finalPrice(price, isMember) {
  const base = price * (1 - discount)
  if (!isMember) return base
  const discount = 0.05
  return base * (1 - discount)
}
