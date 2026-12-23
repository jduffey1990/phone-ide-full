test("deposits and withdrawals add up", () => {
  const account = new Account()
  account.deposit(100)
  account.withdraw(30)
  expect(account.balance).toBe(70)
})

test("overdrawing throws and leaves the balance alone", () => {
  const account = new Account()
  account.deposit(10)
  expect(() => account.withdraw(11)).toThrow()
  expect(account.balance).toBe(10)
})

test("nothing is visible from outside", () => {
  const account = new Account()
  account.deposit(5)
  expect(Object.keys(account)).toEqual([])
  expect(JSON.stringify(account)).toBe("{}")
})

test("the balance cannot be assigned", () => {
  const account = new Account()
  account.deposit(5)
  expect(() => {
    account.balance = 1e6
  }).toThrow(TypeError)
  expect(account.balance).toBe(5)
})
