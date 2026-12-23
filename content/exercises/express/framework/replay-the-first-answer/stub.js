function idempotency(store) {
  return (req, res, next) => {
    next()
  }
}
