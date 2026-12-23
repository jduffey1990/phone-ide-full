test("each value is answered from where it sits in the second list", () => {
  expect(nextGreaterElement([4, 1, 2], [1, 3, 4, 2])).toEqual([-1, 3, -1]);
});

test("the answer is the first greater value, not the largest", () => {
  expect(nextGreaterElement([2], [2, 3, 5])).toEqual([3]);
});

test("smaller values in between are skipped", () => {
  expect(nextGreaterElement([5], [5, 1, 2, 6])).toEqual([6]);
});

test("nothing greater to the right gives -1", () => {
  expect(nextGreaterElement([2, 4], [1, 2, 3, 4])).toEqual([3, -1]);
});

test("a greater value on the left does not count", () => {
  expect(nextGreaterElement([1], [9, 1])).toEqual([-1]);
});

test("one late value answers a whole falling run", () => {
  expect(nextGreaterElement([1, 3, 5, 2, 4], [6, 5, 4, 3, 2, 1, 7])).toEqual([
    7, 7, 7, 7, 7,
  ]);
});

test("answers follow the order of the first list", () => {
  expect(nextGreaterElement([3, 1], [1, 2, 3, 4])).toEqual([4, 2]);
});

test("a next greater value of 0 is a real answer", () => {
  expect(nextGreaterElement([-5], [-5, 0])).toEqual([0]);
});

test("a list of one value has nothing greater", () => {
  expect(nextGreaterElement([1], [1])).toEqual([-1]);
});
