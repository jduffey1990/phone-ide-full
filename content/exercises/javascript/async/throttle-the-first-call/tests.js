function fakeClock() {
  const clock = { time: 0 }
  clock.now = () => clock.time
  return clock
}

test("the first call runs, even at time 0", () => {
  const clock = fakeClock()
  const calls = []
  throttle((x) => calls.push(x), 100, clock.now)("a")
  expect(calls).toEqual(["a"])
})

test("calls inside the window are dropped", () => {
  const clock = fakeClock()
  const calls = []
  const onScroll = throttle((x) => calls.push(x), 100, clock.now)
  onScroll(1)
  clock.time = 50
  onScroll(2)
  clock.time = 99
  onScroll(3)
  expect(calls).toEqual([1])
})

test("a call once the window has passed runs", () => {
  const clock = fakeClock()
  const calls = []
  const onScroll = throttle((x) => calls.push(x), 100, clock.now)
  onScroll(1)
  clock.time = 100
  onScroll(2)
  clock.time = 150
  onScroll(3)
  expect(calls).toEqual([1, 2])
})
