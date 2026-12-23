function once(init) {
  let pending = null
  return () =>
    (pending ??= init().catch((err) => {
      pending = null
      throw err
    }))
}
