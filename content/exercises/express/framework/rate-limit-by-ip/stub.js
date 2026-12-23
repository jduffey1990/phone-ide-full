function rateLimit({ limit, windowMs, now = Date.now }) {
  return (req, res, next) => {
    next()
  }
}
