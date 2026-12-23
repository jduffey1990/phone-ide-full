function makeState() {
  return {
    user: { name: "ann" },
    lists: {
      home: [
        { id: 1, text: "dishes", done: false },
        { id: 2, text: "laundry", done: false },
      ],
      work: [{ id: 3, text: "deploy", done: false }],
    },
  }
}

test("the todo is done in the new state", () => {
  const next = markDone(makeState(), "home", 2)
  expect(next.lists.home[1]).toEqual({ id: 2, text: "laundry", done: true })
})

test("the old state is unchanged", () => {
  const state = makeState()
  markDone(state, "home", 2)
  expect(state.lists.home[1].done).toBe(false)
})

test("the changed path is new objects", () => {
  const state = makeState()
  const next = markDone(state, "home", 2)
  expect(next === state || next.lists === state.lists || next.lists.home === state.lists.home).toBe(false)
})

test("the user is the same object", () => {
  const state = makeState()
  expect(markDone(state, "home", 2).user).toBe(state.user)
})

test("the other list is the same array", () => {
  const state = makeState()
  expect(markDone(state, "home", 2).lists.work).toBe(state.lists.work)
})

test("the other todo in the same list is the same object", () => {
  const state = makeState()
  expect(markDone(state, "home", 2).lists.home[0]).toBe(state.lists.home[0])
})
