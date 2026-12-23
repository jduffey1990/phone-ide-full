function makeState() {
  return { savedAt: new Date("2024-03-10T12:00:00Z"), tags: new Set(["draft"]), draft: { title: "hi" } }
}

test("the date is still a Date with the same time", () => {
  const copy = snapshot(makeState())
  expect(copy.savedAt instanceof Date).toBe(true)
  expect(copy.savedAt.toISOString()).toBe("2024-03-10T12:00:00.000Z")
})

test("the tags are still a Set with the same members", () => {
  const copy = snapshot(makeState())
  expect(copy.tags instanceof Set).toBe(true)
  expect(copy.tags.has("draft")).toBe(true)
})

test("editing the copy's nested draft leaves the original alone", () => {
  const state = makeState()
  const copy = snapshot(state)
  copy.draft.title = "changed"
  expect(state.draft.title).toBe("hi")
})

test("adding a tag to the copy leaves the original alone", () => {
  const state = makeState()
  snapshot(state).tags.add("new")
  expect([...state.tags]).toEqual(["draft"])
})
