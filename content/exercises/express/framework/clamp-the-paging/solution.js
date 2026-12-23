function wholeNumber(value, fallback) {
  return typeof value === "string" && /^\d+$/.test(value) ? Number(value) : fallback
}

function parsePaging(req, res, next) {
  const limit = Math.min(100, Math.max(1, wholeNumber(req.query.limit, 20)))
  const offset = wholeNumber(req.query.offset, 0)
  req.page = { limit, offset }
  next()
}
