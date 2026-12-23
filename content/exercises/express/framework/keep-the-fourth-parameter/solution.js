function errorHandler(err, req, res, next) {
  if (res.headersSent) return next(err)
  const status = err.status ?? 500
  const message = status < 500 ? err.message : "Internal Server Error"
  res.status(status).json({ error: { status, message } })
}
