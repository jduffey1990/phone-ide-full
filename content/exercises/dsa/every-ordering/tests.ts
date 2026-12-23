// Order-free form: each ordering written as JSON, then the whole list sorted.
const _normalize = (lists: unknown[][]) => lists.map((p) => JSON.stringify(p)).sort();

test("six orderings of three items", () => {
  expect(_normalize(orderings([1, 2, 3]))).toEqual(
    _normalize([[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
  );
});

test("two items go both ways round", () => {
  expect(_normalize(orderings(["a", "b"]))).toEqual(_normalize([["a", "b"], ["b", "a"]]));
});

test("the empty list has one ordering", () => {
  expect(orderings([])).toEqual([[]]);
});

test("six items give 720 orderings", () => {
  expect(orderings(["a", "b", "c", "d", "e", "f"])).toHaveLength(720);
});

test("no ordering appears twice", () => {
  const result = orderings(["a", "b", "c", "d", "e", "f"]);
  expect(new Set(_normalize(result)).size).toBe(720);
});

test("every ordering uses every item once", () => {
  const sorted = orderings([3, 1, 2]).map((p) => [...p].sort());
  expect(sorted).toEqual([[1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3]]);
});
