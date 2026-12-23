// A fake search that records the query and signal of every call.
function recordingSearch() {
  const calls = []
  const search = (query, signal) => {
    calls.push({ query, signal })
    return `results for ${query}`
  }
  return { calls, search }
}

test("passes the query through and returns the result", () => {
  const { search } = recordingSearch()
  expect(latestOnly(search)("ca")).toBe("results for ca")
})

test("each search gets a signal", () => {
  const { calls, search } = recordingSearch()
  latestOnly(search)("c")
  expect(calls[0].signal instanceof AbortSignal).toBe(true)
})

test("a new search aborts the previous one", () => {
  const { calls, search } = recordingSearch()
  const find = latestOnly(search)
  find("c")
  find("ca")
  expect([calls[0].signal.aborted, calls[1].signal.aborted]).toEqual([true, false])
})

test("each search has its own signal", () => {
  const { calls, search } = recordingSearch()
  const find = latestOnly(search)
  find("c")
  find("ca")
  find("cat")
  expect(calls.map((c) => c.signal.aborted)).toEqual([true, true, false])
})
