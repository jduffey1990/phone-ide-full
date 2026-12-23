function makeDoc() {
  return {
    title: "Notes",
    author: { name: "Ada" },
    tags: ["draft"],
    createdAt: new Date(Date.UTC(2024, 0, 15)),
  }
}

test("editing a nested object leaves the original alone", () => {
  const doc = makeDoc()
  draftOf(doc).author.name = "Grace"
  expect(doc.author.name).toBe("Ada")
})

test("editing a nested array leaves the original alone", () => {
  const doc = makeDoc()
  draftOf(doc).tags.push("final")
  expect(doc.tags).toEqual(["draft"])
})

test("createdAt is still a Date, at the same moment", () => {
  const draft = draftOf(makeDoc())
  expect(draft.createdAt instanceof Date).toBe(true)
  expect(draft.createdAt.getTime()).toBe(Date.UTC(2024, 0, 15))
})

test("the copy has the same content", () => {
  expect(draftOf(makeDoc())).toEqual(makeDoc())
})
