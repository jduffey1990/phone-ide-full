function errorHandler(err, req, res) {
  const status = err.status ?? 500
  const message = status < 500 ? err.message : "Internal Server Error"
  res.status(status).json({ error: { status, message } })
}
