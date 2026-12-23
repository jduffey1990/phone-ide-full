test("ids go up across tickets", () => {
  Ticket.reset()
  expect([new Ticket().id, new Ticket().id, new Ticket().id]).toEqual([1, 2, 3])
})

test("reset starts over at 1", () => {
  Ticket.reset()
  new Ticket()
  new Ticket()
  Ticket.reset()
  expect(new Ticket().id).toBe(1)
})

test("the counter is not stored on each ticket", () => {
  Ticket.reset()
  expect(Object.keys(new Ticket())).toEqual(["id"])
})
