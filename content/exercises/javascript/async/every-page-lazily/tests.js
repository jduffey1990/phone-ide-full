// Three fake pages, chained by cursor; records which cursors were fetched.
function fakePages() {
  const pages = {
    start: { items: [1, 2], next: "p2" },
    p2: { items: [3, 4], next: "p3" },
    p3: { items: [5], next: null },
  }
  const fetched = []
  const fetchPage = async (cursor) => {
    fetched.push(cursor)
    return pages[cursor ?? "start"]
  }
  return { fetched, fetchPage }
}

test("every item from every page, in order", async () => {
  const { fetchPage } = fakePages()
  const items = []
  for await (const item of allItems(fetchPage)) items.push(item)
  expect(items).toEqual([1, 2, 3, 4, 5])
})

test("follows the cursors and stops at the last page", async () => {
  const { fetched, fetchPage } = fakePages()
  for await (const item of allItems(fetchPage)) {
  }
  expect(fetched).toEqual([null, "p2", "p3"])
})

test("stopping early fetches only the pages it needed", async () => {
  const { fetched, fetchPage } = fakePages()
  for await (const item of allItems(fetchPage)) {
    if (item === 2) break
  }
  expect(fetched).toEqual([null])
})

test("a single empty page", async () => {
  const items = []
  for await (const item of allItems(async () => ({ items: [], next: null }))) items.push(item)
  expect(items).toEqual([])
})
