function parsePaging(req, res, next) {
  const limit = parseInt(req.query.limit) || 20
  const offset = parseInt(req.query.offset) || 0
  req.page = { limit, offset }
  next()
}
