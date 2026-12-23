test("two islands of the same size report that size", () => {
  expect(
    maxAreaOfIsland([
      [1, 1, 0, 0],
      [1, 0, 0, 1],
      [0, 0, 1, 1],
    ]),
  ).toBe(3);
});

test("a plus shape counts every arm, not one path through it", () => {
  expect(
    maxAreaOfIsland([
      [0, 1, 0],
      [1, 1, 1],
      [0, 1, 0],
    ]),
  ).toBe(5);
});

test("one land cell has area 1", () => {
  expect(
    maxAreaOfIsland([
      [0, 0, 0],
      [0, 1, 0],
      [0, 0, 0],
    ]),
  ).toBe(1);
});

test("a grid of water has area 0", () => {
  expect(
    maxAreaOfIsland([
      [0, 0],
      [0, 0],
    ]),
  ).toBe(0);
});

test("a grid of land is one island covering every cell", () => {
  expect(
    maxAreaOfIsland([
      [1, 1, 1],
      [1, 1, 1],
    ]),
  ).toBe(6);
});

test("cells touching only at a corner are not added together", () => {
  expect(
    maxAreaOfIsland([
      [1, 0],
      [0, 1],
    ]),
  ).toBe(1);
});

test("the largest island can be the last one scanned", () => {
  expect(
    maxAreaOfIsland([
      [1, 0, 1, 1],
      [0, 0, 0, 0],
      [1, 1, 1, 1],
    ]),
  ).toBe(4);
});

test("a smaller island scanned later does not replace the best", () => {
  expect(
    maxAreaOfIsland([
      [1, 1, 1, 0],
      [0, 0, 0, 0],
      [1, 0, 1, 1],
    ]),
  ).toBe(3);
});

test("a ring is counted once all the way around", () => {
  expect(
    maxAreaOfIsland([
      [1, 1, 1],
      [1, 0, 1],
      [1, 1, 1],
    ]),
  ).toBe(8);
});
