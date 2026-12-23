function runStack(stack, req, res) {
  let index = 0
  function next() {
    const layer = stack[index++]
    if (layer) layer(req, res, next)
    else res.status(404).json({ error: "Not Found" })
  }
  next()
}
