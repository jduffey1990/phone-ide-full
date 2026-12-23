const people = [
  { first: "Grace", last: "Lovelace" },
  { first: "Ada", last: "Lovelace" },
  { first: "Ada", last: "Byron" },
]

test("last name, then first name", () => {
  expect(sortBy(people, ["last", "first"]).map((p) => `${p.first} ${p.last}`)).toEqual([
    "Ada Byron",
    "Ada Lovelace",
    "Grace Lovelace",
  ])
})

test("first name, then last name", () => {
  expect(sortBy(people, ["first", "last"]).map((p) => `${p.first} ${p.last}`)).toEqual([
    "Ada Byron",
    "Ada Lovelace",
    "Grace Lovelace",
  ])
})

test("numbers sort as numbers", () => {
  const rows = [{ n: 10 }, { n: 9 }]
  expect(sortBy(rows, ["n"])).toEqual([{ n: 9 }, { n: 10 }])
})

test("the input is left alone", () => {
  const before = people.map((p) => p.first)
  sortBy(people, ["first"])
  expect(people.map((p) => p.first)).toEqual(before)
})
