function bearerAuth(tokens) {
  return (req, res, next) => {
    const token = req.headers.authorization.split(" ")[1]
    req.user = tokens.get(token)
    next()
  }
}
