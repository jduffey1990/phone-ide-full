const _byNumber = (a: number, b: number) => a - b;

test("the first of several equal items", () => {
  expect(lowerBound([1, 3, 3, 3, 7], 3, _byNumber)).toBe(1);
});

test("a run of equal items that starts the list gives 0", () => {
  expect(lowerBound([3, 3, 3, 3, 7], 3, _byNumber)).toBe(0);
});

test("a missing target gives where it would go", () => {
  expect(lowerBound([1, 3, 7], 4, _byNumber)).toBe(2);
});

test("below everything is 0", () => {
  expect(lowerBound([1, 3, 7], -5, _byNumber)).toBe(0);
});

test("above everything is the length", () => {
  expect(lowerBound([1, 3, 7], 9, _byNumber)).toBe(3);
});

test("an empty list is 0", () => {
  expect(lowerBound([], 1, _byNumber)).toBe(0);
});

test("records are ordered by compare alone", () => {
  const events = [
    { at: "2024-01-01" },
    { at: "2024-02-01" },
    { at: "2024-03-01" },
  ];
  const byDate = (a: { at: string }, b: { at: string }) =>
    a.at < b.at ? -1 : a.at > b.at ? 1 : 0;
  expect(lowerBound(events, { at: "2024-01-15" }, byDate)).toBe(1);
});

test("1,000 items take no more than 11 comparisons", () => {
  const items = Array.from({ length: 1000 }, (_, i) => i * 2);
  let calls = 0;
  const counting = (a: number, b: number) => {
    calls++;
    return a - b;
  };
  const found = lowerBound(items, 777, counting);
  expect([found, calls <= 11]).toEqual([389, true]);
});

test("the first of 1,000 equal items", () => {
  const items = [0, ...new Array(1000).fill(5), 9];
  expect(lowerBound(items, 5, _byNumber)).toBe(1);
});
