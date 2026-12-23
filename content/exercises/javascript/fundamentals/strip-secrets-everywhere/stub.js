function toWire(value) {
  const { password, token, ...rest } = value
  return JSON.stringify(rest)
}
