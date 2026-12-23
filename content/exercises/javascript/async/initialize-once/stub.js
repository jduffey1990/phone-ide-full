function once(init) {
  let value
  return async () => {
    if (value === undefined) value = await init()
    return value
  }
}
