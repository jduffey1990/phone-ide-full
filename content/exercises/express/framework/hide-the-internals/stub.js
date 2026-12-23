function errorResponse(err, requestId) {
  const status = err.status ?? 500
  return { status, body: { error: { status, message: err.message, stack: err.stack } } }
}
