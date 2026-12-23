function bearerAuth(tokens) {
  return (req, res, next) => {
    const [scheme, token] = (req.headers.authorization ?? "").split(" ")
    const user = scheme.toLowerCase() === "bearer" ? tokens.get(token) : undefined
    if (!user) {
      res.set("WWW-Authenticate", "Bearer").status(401).json({ error: "unauthorized" })
      return
    }
    req.user = user
    next()
  }
}
