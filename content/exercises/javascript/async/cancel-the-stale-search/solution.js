function latestOnly(search) {
  let controller = null
  return (query) => {
    controller?.abort()
    controller = new AbortController()
    return search(query, controller.signal)
  }
}
