function requireRole(role) {
  return (req, res, next) => {
    if (!req.user) {
      res.status(401).json({ error: "unauthorized" })
      return
    }
    if (!req.user.roles.includes(role)) {
      res.status(403).json({ error: "forbidden" })
      return
    }
    next()
  }
}
