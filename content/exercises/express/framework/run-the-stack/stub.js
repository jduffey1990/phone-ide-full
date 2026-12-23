function runStack(stack, req, res) {
  for (const layer of stack) layer(req, res, () => {})
}
