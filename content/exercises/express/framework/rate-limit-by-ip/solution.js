function rateLimit({ limit, windowMs, now = Date.now }) {
  const windows = new Map()
  return (req, res, next) => {
    const t = now()
    let w = windows.get(req.ip)
    if (!w || t >= w.start + windowMs) {
      w = { start: t, count: 0 }
      windows.set(req.ip, w)
    }
    w.count++
    if (w.count > limit) {
      res.set("Retry-After", Math.ceil((w.start + windowMs - t) / 1000))
      res.status(429).json({ error: "too many requests" })
      return
    }
    next()
  }
}
