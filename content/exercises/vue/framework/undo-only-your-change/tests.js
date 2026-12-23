// A fake server: each call waits until the test settles it.
function manualApi() {
  const calls = []
  const api = (id, liked) => new Promise((resolve, reject) => calls.push({ id, liked, resolve, reject }))
  return { api, calls }
}

function makePosts() {
  return { 1: { liked: false, likes: 10 }, 2: { liked: false, likes: 5 } }
}

test("the like shows before the server answers", async () => {
  const posts = makePosts()
  const { api, calls } = manualApi()
  const done = toggleLike(posts, 1, api)
  expect(posts[1]).toEqual({ liked: true, likes: 11 })
  calls[0].resolve()
  await done
})

test("the server is told the new value", async () => {
  const posts = makePosts()
  const { api, calls } = manualApi()
  const done = toggleLike(posts, 1, api)
  expect(calls[0].liked).toBe(true)
  calls[0].resolve()
  await done
})

test("a failure puts the post back and rejects", async () => {
  const posts = makePosts()
  const { api, calls } = manualApi()
  const done = toggleLike(posts, 1, api)
  calls[0].reject(new Error("offline"))
  await expect(done).rejects.toThrow("offline")
  expect(posts[1]).toEqual({ liked: false, likes: 10 })
})

test("a failure keeps changes made while it was in flight", async () => {
  const posts = makePosts()
  const { api, calls } = manualApi()
  const first = toggleLike(posts, 1, api)
  const second = toggleLike(posts, 2, api)
  calls[1].resolve()
  await second
  calls[0].reject(new Error("offline"))
  await expect(first).rejects.toThrow("offline")
  expect(posts).toEqual({ 1: { liked: false, likes: 10 }, 2: { liked: true, likes: 6 } })
})
