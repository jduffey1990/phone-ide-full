// Runs snippet for real and waits until every microtask has run.
async function actualOrder() {
  const seen = []
  snippet((message) => seen.push(message))
  await new Promise((resolve) => setTimeout(resolve, 0))
  return seen
}

test("all five lines are predicted", () => {
  expect([...predicted].sort()).toEqual(["A", "B", "step after await", "step start", "then"])
})

test("your prediction matches what actually ran", async () => {
  expect(predicted).toEqual(await actualOrder())
})
