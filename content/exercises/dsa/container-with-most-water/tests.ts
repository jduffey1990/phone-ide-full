test("the best pair is neither the widest nor the two tallest", () => {
  expect(maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7])).toBe(49);
});

test("two walls are the only container", () => {
  expect(maxArea([1, 1])).toBe(1);
});

test("the shorter wall sets the water level", () => {
  expect(maxArea([3, 100])).toBe(3);
});

test("rising heights: 2 and 5 hold more than 4 and 5", () => {
  expect(maxArea([1, 2, 3, 4, 5])).toBe(6);
});

test("falling heights mirror the rising case", () => {
  expect(maxArea([5, 4, 3, 2, 1])).toBe(6);
});

test("two tall neighbors beat a wide pair of short walls", () => {
  expect(maxArea([1, 2, 50, 50, 2, 1])).toBe(50);
});

test("a wide pair of short walls beats two tall neighbors", () => {
  expect(maxArea([5, 1, 9, 9, 1, 5])).toBe(25);
});

test("a wall of height 0 holds nothing", () => {
  expect(maxArea([0, 2])).toBe(0);
});

test("equal walls: the widest pair wins", () => {
  expect(maxArea([4, 4, 4, 4])).toBe(12);
});

test("100,000 walls finish in time", () => {
  expect(maxArea(new Array(100000).fill(1))).toBe(99999);
});
