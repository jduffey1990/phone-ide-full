test("2 comes before 10", () => {
  expect(naturalOrder(["file10.txt", "file2.txt"])).toEqual(["file2.txt", "file10.txt"])
})

test("capital letters do not jump the queue", () => {
  expect(naturalOrder(["b.txt", "A.txt", "c.txt"])).toEqual(["A.txt", "b.txt", "c.txt"])
})

test("the full example", () => {
  expect(naturalOrder(["file10.txt", "file2.txt", "File1.txt"])).toEqual(["File1.txt", "file2.txt", "file10.txt"])
})

test("the input does not change", () => {
  const names = ["b", "a"]
  naturalOrder(names)
  expect(names).toEqual(["b", "a"])
})
