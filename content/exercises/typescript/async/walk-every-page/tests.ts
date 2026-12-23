// Three pages: [1, 2, 3] -> [] -> [4, 5]. Records every cursor it was asked for.
function pages() {
  const book: Record<string, { items: number[]; next: string | null }> = {
    start: { items: [1, 2, 3], next: "p2" },
    p2: { items: [], next: "p3" },
    p3: { items: [4, 5], next: null },
  }
  const asked: (string | null)[] = []
  const fetchPage = async (cursor: string | null) => {
    asked.push(cursor)
    return book[cursor ?? "start"]
  }
  return { fetchPage, asked }
}

async function collect<T>(it: AsyncIterable<T>): Promise<T[]> {
  const out: T[] = []
  for await (const x of it) out.push(x)
  return out
}

test("every item from every page, in order", async () => {
  expect(await collect(allItems(pages().fetchPage))).toEqual([1, 2, 3, 4, 5])
})

test("the first page is asked for with null, then each next cursor", async () => {
  const { fetchPage, asked } = pages()
  await collect(allItems(fetchPage))
  expect(asked).toEqual([null, "p2", "p3"])
})

test("stopping early fetches only what was needed", async () => {
  const { fetchPage, asked } = pages()
  const got: number[] = []
  for await (const x of allItems(fetchPage)) {
    got.push(x)
    if (got.length === 2) break
  }
  expect(asked).toEqual([null])
})

test("a single last page works", async () => {
  const fetchPage = async () => ({ items: ["only"], next: null })
  expect(await collect(allItems(fetchPage))).toEqual(["only"])
})
