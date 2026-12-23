function requireRole(role) {
  return (req, res, next) => {
    if (!req.user?.roles.includes(role)) {
      res.status(403).json({ error: "forbidden" })
      return
    }
    next()
  }
}
