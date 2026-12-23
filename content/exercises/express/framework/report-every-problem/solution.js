function validateBody(schema) {
  return (req, res, next) => {
    const body = req.body ?? {}
    const details = []
    for (const [field, type] of Object.entries(schema)) {
      const value = body[field]
      if (value == null) details.push({ field, problem: "missing" })
      else if (typeof value !== type) details.push({ field, problem: `expected ${type}` })
    }
    if (details.length > 0) {
      res.status(400).json({ error: "invalid body", details })
      return
    }
    next()
  }
}
