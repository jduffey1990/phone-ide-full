function loadParam(find) {
  return async (req, res, next, id) => {
    try {
      req.item = await find(id)
      next()
    } catch {
      res.status(404).json({ error: "Not Found" })
    }
  }
}
