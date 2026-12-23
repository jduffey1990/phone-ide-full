function createSearch(search, show) {
  return async function run(query) {
    const results = await search(query)
    show(results)
  }
}
