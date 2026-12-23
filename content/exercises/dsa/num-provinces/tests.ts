test("two connected cities and one on its own are two provinces", () => {
  expect(
    findProvinces([
      [1, 1, 0],
      [1, 1, 0],
      [0, 0, 1],
    ]),
  ).toBe(2);
});

test("cities connected only to themselves are one province each", () => {
  expect(
    findProvinces([
      [1, 0, 0],
      [0, 1, 0],
      [0, 0, 1],
    ]),
  ).toBe(3);
});

test("cities all connected to each other are one province", () => {
  expect(
    findProvinces([
      [1, 1, 1],
      [1, 1, 1],
      [1, 1, 1],
    ]),
  ).toBe(1);
});

test("one city is one province", () => {
  expect(findProvinces([[1]])).toBe(1);
});

test("cities joined only through a middle city share a province", () => {
  const matrix = [
    [1, 1, 0, 0],
    [1, 1, 1, 0],
    [0, 1, 1, 0],
    [0, 0, 0, 1],
  ];
  expect(findProvinces(matrix)).toBe(2);
});

test("connected cities need not be next to each other in the numbering", () => {
  const matrix = [
    [1, 0, 0, 1],
    [0, 1, 1, 0],
    [0, 1, 1, 0],
    [1, 0, 0, 1],
  ];
  expect(findProvinces(matrix)).toBe(2);
});

test("a chain 0-3-1 pulls in a city the scan has not reached yet", () => {
  const matrix = [
    [1, 0, 0, 1],
    [0, 1, 0, 1],
    [0, 0, 1, 0],
    [1, 1, 0, 1],
  ];
  expect(findProvinces(matrix)).toBe(2);
});

test("a chain of five cities is one province", () => {
  const matrix = [
    [1, 1, 0, 0, 0],
    [1, 1, 1, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 1, 1, 1],
    [0, 0, 0, 1, 1],
  ];
  expect(findProvinces(matrix)).toBe(1);
});
