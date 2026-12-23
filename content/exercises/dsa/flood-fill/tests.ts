test("repaints the whole region connected to the start", () => {
  const image = [
    [1, 1, 1],
    [1, 1, 0],
    [1, 0, 1],
  ];
  expect(floodFill(image, 1, 1, 2)).toEqual([
    [2, 2, 2],
    [2, 2, 0],
    [2, 0, 1],
  ]);
});

test("a new color equal to the old one returns the image unchanged", () => {
  const image = [
    [0, 0, 0],
    [0, 0, 0],
  ];
  expect(floodFill(image, 0, 0, 0)).toEqual([
    [0, 0, 0],
    [0, 0, 0],
  ]);
});

test("a region that already has the new color is left alone", () => {
  const image = [
    [0, 0, 0],
    [0, 1, 1],
  ];
  expect(floodFill(image, 1, 1, 1)).toEqual([
    [0, 0, 0],
    [0, 1, 1],
  ]);
});

test("a one-pixel image is repainted", () => {
  expect(floodFill([[5]], 0, 0, 9)).toEqual([[9]]);
});

test("a pixel touching only at a corner keeps its color", () => {
  expect(
    floodFill(
      [
        [1, 0],
        [0, 1],
      ],
      0,
      0,
      2,
    ),
  ).toEqual([
    [2, 0],
    [0, 1],
  ]);
});

test("the same color on the far side of a wall is not reached", () => {
  expect(floodFill([[1, 0, 1]], 0, 0, 2)).toEqual([[2, 0, 1]]);
});

test("only the starting pixel's color is repainted, whatever the neighbors hold", () => {
  const image = [
    [3, 1, 4],
    [1, 1, 1],
    [5, 1, 2],
  ];
  expect(floodFill(image, 1, 1, 2)).toEqual([
    [3, 2, 4],
    [2, 2, 2],
    [5, 2, 2],
  ]);
});

test("a fill from the last row and column stays inside the grid", () => {
  const image = [
    [0, 0, 0, 0],
    [0, 1, 1, 1],
  ];
  expect(floodFill(image, 1, 3, 7)).toEqual([
    [0, 0, 0, 0],
    [0, 7, 7, 7],
  ]);
});
