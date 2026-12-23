// An array that counts how many of its elements were looked at.
function _counted(values: number[]) {
  const counter = { reads: 0 };
  const nums = new Proxy(values, {
    get(target, key, receiver) {
      if (typeof key === "string" && /^\d+$/.test(key)) counter.reads += 1;
      return Reflect.get(target, key, receiver);
    },
  });
  return { nums, counter };
}

// 0..n-1 with the first k elements moved to the back.
const _rotated = (n: number, k: number) =>
  Array.from({ length: n }, (_, i) => (i + k) % n);

test("the drop is to the right of the middle", () => {
  expect(findMin([3, 4, 5, 1, 2])).toBe(1);
});

test("the drop is to the left of the middle", () => {
  expect(findMin([6, 7, 0, 1, 2, 4, 5])).toBe(0);
});

test("a list that is not rotated starts with its minimum", () => {
  expect(findMin([11, 13, 15, 17])).toBe(11);
});

test("the minimum is the last element", () => {
  expect(findMin([2, 3, 4, 5, 1])).toBe(1);
});

test("only the first element was left in front of the minimum", () => {
  expect(findMin([5, 1, 2, 3, 4])).toBe(1);
});

test("two elements, rotated", () => {
  expect(findMin([2, 1])).toBe(1);
});

test("a single element is the minimum", () => {
  expect(findMin([1])).toBe(1);
});

test("negative values", () => {
  expect(findMin([-1, 0, 4, -9, -5])).toBe(-9);
});

test("finds the minimum of 100,000 numbers by looking at no more than 60", () => {
  const { nums, counter } = _counted(_rotated(100000, 33333));
  expect([findMin(nums), counter.reads <= 60]).toEqual([0, true]);
});
