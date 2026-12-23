const ada = { id: 3, name: "Ada" }
const linus = { id: 4, name: "Linus" }
const feed = [
  { id: 9, title: "Refs", author: ada },
  { id: 7, title: "Slots", author: linus },
  { id: 8, title: "Keys", author: ada },
]

test("posts point at their author by id", () => {
  expect(normalize(feed).posts[9]).toEqual({ id: 9, title: "Refs", authorId: 3 })
})

test("an author shared by two posts is stored once", () => {
  expect(normalize(feed).authors).toEqual({ 3: ada, 4: linus })
})

test("the post order is kept", () => {
  expect(normalize(feed).postIds).toEqual([9, 7, 8])
})

test("the input is not changed", () => {
  normalize(feed)
  expect(feed[0].author).toBe(ada)
})

test("an empty feed", () => {
  expect(normalize([])).toEqual({ postIds: [], posts: {}, authors: {} })
})
