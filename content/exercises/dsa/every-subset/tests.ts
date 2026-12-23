// Order-free form: each subset sorted and written as JSON, then the whole list sorted.
const _normalize = (sets: unknown[][]) => sets.map((s) => JSON.stringify([...s].sort())).sort();

test("all eight subsets of three items", () => {
  expect(_normalize(subsets([1, 2, 3]))).toEqual(
    _normalize([[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]),
  );
});

test("one item is either out or in", () => {
  expect(_normalize(subsets([5]))).toEqual(_normalize([[], [5]]));
});

test("the empty list has exactly one subset, itself", () => {
  expect(subsets([])).toEqual([[]]);
});

test("ten items give 1,024 subsets", () => {
  expect(subsets([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])).toHaveLength(1024);
});

test("no subset appears twice", () => {
  const result = subsets([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);
  expect(new Set(_normalize(result)).size).toBe(1024);
});

test("changing one returned subset does not change another", () => {
  const result = subsets(["a", "b"]);
  result[0].push("x");
  expect(result.filter((s) => s.includes("x"))).toHaveLength(1);
});
