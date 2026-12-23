function loadParam(find) {
  return async (req, res, next, id) => {
    let item
    try {
      item = await find(id)
    } catch (err) {
      next(err)
      return
    }
    if (item == null) {
      res.status(404).json({ error: "Not Found" })
      return
    }
    req.item = item
    next()
  }
}
