// A fake loader: ids in `bad` reject; id n takes n trips through the microtask queue.
function loader(bad) {
  return async (id) => {
    for (let i = 0; i < id; i++) await null
    if (bad.includes(id)) throw new Error(`could not load ${id}`)
    return `item ${id}`
  }
}

test("one failure does not lose the others", async () => {
  expect(await loadAll([1, 2, 3], loader([2]))).toEqual({ loaded: ["item 1", "item 3"], failed: [2] })
})

test("a slow success after a fast failure still counts", async () => {
  expect(await loadAll([5, 1], loader([1]))).toEqual({ loaded: ["item 5"], failed: [1] })
})

test("everything loads", async () => {
  expect(await loadAll([2, 1], loader([]))).toEqual({ loaded: ["item 2", "item 1"], failed: [] })
})

test("everything fails", async () => {
  expect(await loadAll([1, 2], loader([1, 2]))).toEqual({ loaded: [], failed: [1, 2] })
})
