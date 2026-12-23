function idempotency(store) {
  return (req, res, next) => {
    const key = req.headers["idempotency-key"]
    if (req.method !== "POST" || !key) return next()

    const saved = store.get(key)
    if (saved) {
      res.status(saved.status).json(saved.body)
      return
    }

    const json = res.json.bind(res)
    res.json = (body) => {
      if (res.statusCode < 500) store.set(key, { status: res.statusCode, body })
      return json(body)
    }
    next()
  }
}
