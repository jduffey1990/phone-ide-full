function requireJson(req, res, next) {
  const type = req.headers["content-type"] ?? ""
  if (!type.startsWith("application/json")) {
    res.status(415).json({ error: "Content-Type must be application/json" })
    return
  }
  next()
}
