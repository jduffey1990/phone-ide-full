function requestId(makeId) {
  return (req, res, next) => {
    req.id = req.headers["x-request-id"] ?? makeId()
    next()
  }
}
