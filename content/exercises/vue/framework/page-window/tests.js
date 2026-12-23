test("a full middle page", () => {
  expect(pageInfo({ total: 23, pageSize: 10, page: 2 })).toEqual({
    page: 2, pageCount: 3, from: 11, to: 20, hasPrev: true, hasNext: true,
  })
})

test("the last page is partly full", () => {
  expect(pageInfo({ total: 23, pageSize: 10, page: 3 })).toEqual({
    page: 3, pageCount: 3, from: 21, to: 23, hasPrev: true, hasNext: false,
  })
})

test("a total that divides evenly has no empty extra page", () => {
  expect(pageInfo({ total: 20, pageSize: 10, page: 2 }).pageCount).toBe(2)
})

test("a page past the end becomes the last page", () => {
  expect(pageInfo({ total: 12, pageSize: 10, page: 5 })).toEqual({
    page: 2, pageCount: 2, from: 11, to: 12, hasPrev: true, hasNext: false,
  })
})

test("page 0 becomes page 1", () => {
  expect(pageInfo({ total: 12, pageSize: 10, page: 0 }).page).toBe(1)
})

test("no items at all", () => {
  expect(pageInfo({ total: 0, pageSize: 10, page: 1 })).toEqual({
    page: 1, pageCount: 1, from: 0, to: 0, hasPrev: false, hasNext: false,
  })
})
