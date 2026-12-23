test("deposits add up", () => {
  const a = new Account()
  a.deposit(5)
  a.deposit(7)
  expect(a.total).toBe(12)
})

test("there is no balance property to read", () => {
  const a = new Account()
  a.deposit(5)
  expect((a as any).balance).toBe(undefined)
})

test("keys and JSON show nothing", () => {
  const a = new Account()
  a.deposit(5)
  expect(Object.keys(a)).toEqual([])
  expect(JSON.stringify(a)).toBe("{}")
})

test("assigning from outside does not change the total", () => {
  const a = new Account()
  a.deposit(5)
  ;(a as any).balance = 1000000
  expect(a.total).toBe(5)
})
