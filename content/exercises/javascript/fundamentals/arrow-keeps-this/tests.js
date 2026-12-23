test("each run of the callback counts once", () => {
  const ticker = new Ticker()
  ticker.start((tick) => {
    tick()
    tick()
  })
  expect(ticker.count).toBe(2)
})

test("still counts on the ticker when the scheduler calls it with some other this", () => {
  const ticker = new Ticker()
  const other = { count: 100 }
  ticker.start((tick) => tick.call(other))
  expect([ticker.count, other.count]).toEqual([1, 100])
})
