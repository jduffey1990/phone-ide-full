function validateBody(schema) {
  return (req, res, next) => {
    const body = req.body ?? {}
    for (const [field, type] of Object.entries(schema)) {
      const value = body[field]
      if (value == null) {
        res.status(400).json({ error: "invalid body", details: [{ field, problem: "missing" }] })
        return
      }
      if (typeof value !== type) {
        res.status(400).json({ error: "invalid body", details: [{ field, problem: `expected ${type}` }] })
        return
      }
    }
    next()
  }
}
