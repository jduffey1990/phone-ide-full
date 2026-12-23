// Callback-style fakes.
function readConfig(name, callback) {
  setTimeout(() => (name === "missing" ? callback(new Error("no such config")) : callback(null, { name })), 0)
}

function countItems(list, callback) {
  callback(null, list.length)
}

test("resolves with the callback's value", async () => {
  expect(await promisify(readConfig)("app")).toEqual({ name: "app" })
})

test("rejects with the callback's error", async () => {
  await expect(promisify(readConfig)("missing")).rejects.toThrow("no such config")
})

test("a falsy value is still a success", async () => {
  expect(await promisify(countItems)([])).toBe(0)
})

test("returns a promise", () => {
  const result = promisify(countItems)([1])
  expect(result instanceof Promise).toBe(true)
})
