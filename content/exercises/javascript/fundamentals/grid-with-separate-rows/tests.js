test("the right shape", () => {
  expect(grid(2, 3)).toEqual([
    [0, 0, 0],
    [0, 0, 0],
  ])
})

test("changing one cell changes only its row", () => {
  const g = grid(2, 3)
  g[0][0] = 1
  expect(g).toEqual([
    [1, 0, 0],
    [0, 0, 0],
  ])
})
