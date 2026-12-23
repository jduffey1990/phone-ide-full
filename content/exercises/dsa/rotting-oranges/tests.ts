test("rot from one corner takes as long as the farthest orange is away", () => {
  expect(
    orangesRotting([
      [2, 1, 1],
      [1, 1, 0],
      [0, 1, 1],
    ]),
  ).toBe(4);
});

test("a fresh orange cut off by empty cells makes the answer -1", () => {
  expect(
    orangesRotting([
      [2, 1, 1],
      [0, 1, 1],
      [1, 0, 1],
    ]),
  ).toBe(-1);
});

test("with no fresh oranges the answer is 0 minutes", () => {
  expect(orangesRotting([[0, 2]])).toBe(0);
});

test("a grid with no oranges at all takes 0 minutes", () => {
  expect(orangesRotting([[0]])).toBe(0);
});

test("a fresh orange with nothing rotten in the grid never rots", () => {
  expect(orangesRotting([[1]])).toBe(-1);
});

test("the count stops the minute the last orange rots", () => {
  expect(orangesRotting([[2, 1]])).toBe(1);
});

test("two rotten oranges spread in the same minutes, not one after the other", () => {
  expect(orangesRotting([[2, 1, 1, 1, 2]])).toBe(2);
});

test("each orange rots when the nearest rotten one reaches it", () => {
  expect(
    orangesRotting([
      [2, 1, 1],
      [1, 1, 1],
      [1, 1, 2],
    ]),
  ).toBe(2);
});

test("rot does not cross a corner", () => {
  expect(
    orangesRotting([
      [2, 0],
      [0, 1],
    ]),
  ).toBe(-1);
});

test("rot goes the long way around empty cells", () => {
  expect(
    orangesRotting([
      [2, 0, 1],
      [1, 0, 1],
      [1, 1, 1],
    ]),
  ).toBe(6);
});
