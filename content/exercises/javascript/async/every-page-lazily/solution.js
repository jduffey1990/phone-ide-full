async function* allItems(fetchPage) {
  let cursor = null
  do {
    const page = await fetchPage(cursor)
    yield* page.items
    cursor = page.next
  } while (cursor != null)
}
