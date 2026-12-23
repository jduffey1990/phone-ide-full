const SAFE_ID = /^[A-Za-z0-9-]{1,64}$/

function requestId(makeId) {
  return (req, res, next) => {
    const incoming = req.headers["x-request-id"]
    req.id = typeof incoming === "string" && SAFE_ID.test(incoming) ? incoming : makeId()
    res.set("X-Request-Id", req.id)
    next()
  }
}
