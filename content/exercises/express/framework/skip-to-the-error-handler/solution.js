function runStack(stack, req, res) {
  let index = 0
  function next(err) {
    const layer = stack[index++]
    if (!layer) {
      if (err) res.status(500).json({ error: "Internal Server Error" })
      else res.status(404).json({ error: "Not Found" })
      return
    }
    const handlesErrors = layer.length === 4
    if (err && handlesErrors) layer(err, req, res, next)
    else if (!err && !handlesErrors) layer(req, res, next)
    else next(err)
  }
  next()
}
