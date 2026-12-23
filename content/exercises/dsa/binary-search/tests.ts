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

const _EVENS = Array.from({ length: 100000 }, (_, i) => i * 2);

test("a target in the middle of the list", () => {
  expect(binarySearch([-1, 0, 3, 5, 9, 12], 9)).toBe(4);
});

test("a value that falls between two elements is -1", () => {
  expect(binarySearch([-1, 0, 3, 5, 9, 12], 2)).toBe(-1);
});

test("the first element", () => {
  expect(binarySearch([-1, 0, 3, 5, 9, 12], -1)).toBe(0);
});

test("the last element", () => {
  expect(binarySearch([-1, 0, 3, 5, 9, 12], 12)).toBe(5);
});

test("a target smaller than everything is -1", () => {
  expect(binarySearch([1, 3], 0)).toBe(-1);
});

test("a target larger than everything is -1", () => {
  expect(binarySearch([1, 3], 4)).toBe(-1);
});

test("the second of two elements", () => {
  expect(binarySearch([1, 3], 3)).toBe(1);
});

test("a range of one element is still checked", () => {
  expect(binarySearch([5], 5)).toBe(0);
});

test("one element that is not the target", () => {
  expect(binarySearch([5], 6)).toBe(-1);
});

test("an empty list holds nothing", () => {
  expect(binarySearch([], 1)).toBe(-1);
});

test("the last of 100,000 numbers", () => {
  expect(binarySearch(_EVENS, 199998)).toBe(99999);
});

test("finds one of 100,000 numbers by looking at no more than 60", () => {
  const { nums, counter } = _counted(_EVENS);
  expect([binarySearch(nums, 123456), counter.reads <= 60]).toEqual([
    61728,
    true,
  ]);
});

test("gives up on a missing number after looking at no more than 60", () => {
  const { nums, counter } = _counted(_EVENS);
  expect([binarySearch(nums, 7), counter.reads <= 60]).toEqual([-1, true]);
});
