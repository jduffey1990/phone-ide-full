// True when order holds every course once, each after its prerequisites.
function _valid(n: number, prereqs: number[][], order: number[]): boolean {
  if (!Array.isArray(order) || order.length !== n) return false;
  const position = new Map<number, number>();
  order.forEach((course, i) => position.set(course, i));
  for (let c = 0; c < n; c++) {
    if (!position.has(c)) return false;
  }
  return prereqs.every(
    ([course, needs]) => position.get(needs) < position.get(course),
  );
}

test("a diamond of prerequisites comes out in a valid order", () => {
  const prereqs = [
    [1, 0],
    [2, 0],
    [3, 1],
    [3, 2],
  ];
  expect(_valid(4, prereqs, courseOrder(4, prereqs))).toBe(true);
});

test("with no prerequisites every course appears once", () => {
  expect(_valid(3, [], courseOrder(3, []))).toBe(true);
});

test("the only valid order can run against the course numbers", () => {
  expect(
    courseOrder(3, [
      [0, 2],
      [2, 1],
    ]),
  ).toEqual([1, 2, 0]);
});

test("a course with two prerequisites waits for the later one", () => {
  const prereqs = [
    [3, 0],
    [3, 2],
    [2, 1],
    [1, 0],
  ];
  expect(courseOrder(4, prereqs)).toEqual([0, 1, 2, 3]);
});

test("a cycle has no valid order", () => {
  expect(
    courseOrder(3, [
      [0, 1],
      [1, 2],
      [2, 0],
    ]),
  ).toEqual([]);
});

test("a course that needs itself cannot be taken", () => {
  expect(courseOrder(2, [[1, 1]])).toEqual([]);
});

test("a cycle among some courses makes the whole plan impossible", () => {
  expect(
    courseOrder(5, [
      [1, 0],
      [3, 2],
      [2, 3],
    ]),
  ).toEqual([]);
});

test("a chain of 5,000 courses", () => {
  const n = 5000;
  const prereqs = Array.from({ length: n - 1 }, (_, i) => [i + 1, i]);
  expect(courseOrder(n, prereqs)).toEqual(
    Array.from({ length: n }, (_, i) => i),
  );
});
