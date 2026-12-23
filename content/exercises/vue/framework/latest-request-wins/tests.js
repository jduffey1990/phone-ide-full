// A fake search whose answers the test releases by hand, in any order.
function manualSearch() {
  const calls = []
  const search = (query) => new Promise((resolve) => calls.push({ query, resolve }))
  return { search, calls }
}

test("a lone search shows its results", async () => {
  const { search, calls } = manualSearch()
  const shown = []
  const run = createSearch(search, (r) => shown.push(r))
  const done = run("vue")
  calls[0].resolve(["vue"])
  await done
  expect(shown).toEqual([["vue"]])
})

test("a slow older answer does not replace a newer one", async () => {
  const { search, calls } = manualSearch()
  const shown = []
  const run = createSearch(search, (r) => shown.push(r))
  const first = run("v")
  const second = run("vue")
  calls[1].resolve(["vue"])
  await second
  calls[0].resolve(["v", "vite", "vue"])
  await first
  expect(shown).toEqual([["vue"]])
})

test("an older answer that arrives first is not shown either", async () => {
  const { search, calls } = manualSearch()
  const shown = []
  const run = createSearch(search, (r) => shown.push(r))
  const first = run("v")
  const second = run("vue")
  calls[0].resolve(["v", "vite", "vue"])
  await first
  calls[1].resolve(["vue"])
  await second
  expect(shown).toEqual([["vue"]])
})

test("each search after the last answer still shows", async () => {
  const { search, calls } = manualSearch()
  const shown = []
  const run = createSearch(search, (r) => shown.push(r))
  const first = run("v")
  calls[0].resolve(["v"])
  await first
  const second = run("vu")
  calls[1].resolve(["vu"])
  await second
  expect(shown).toEqual([["v"], ["vu"]])
})
