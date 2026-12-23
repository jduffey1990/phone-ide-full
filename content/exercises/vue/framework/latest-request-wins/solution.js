function createSearch(search, show) {
  let latest = 0
  return async function run(query) {
    const id = ++latest
    const results = await search(query)
    if (id === latest) show(results)
  }
}
