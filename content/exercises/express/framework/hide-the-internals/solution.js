function errorResponse(err, requestId) {
  const raw = err?.status ?? err?.statusCode
  const status = Number.isInteger(raw) && raw >= 400 && raw <= 599 ? raw : 500
  if (status < 500) return { status, body: { error: { status, message: err.message } } }
  return { status, body: { error: { status, message: "Internal Server Error", requestId } } }
}
