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

test("a target in the list gives its own index", () => {
  expect(searchInsert([1, 3, 5, 6], 5)).toBe(2);
});

test("a missing target goes in front of the first larger value", () => {
  expect(searchInsert([1, 3, 5, 6], 2)).toBe(1);
});

test("a target larger than everything goes one past the end", () => {
  expect(searchInsert([1, 3, 5, 6], 7)).toBe(4);
});

test("a target smaller than everything goes at index 0", () => {
  expect(searchInsert([1, 3, 5, 6], 0)).toBe(0);
});

test("the last element gives the last index, not the length", () => {
  expect(searchInsert([1, 3, 5, 6], 6)).toBe(3);
});

test("a list of one element that is the target", () => {
  expect(searchInsert([1], 1)).toBe(0);
});

test("a list of one element smaller than the target", () => {
  expect(searchInsert([1], 2)).toBe(1);
});

test("anything goes at index 0 of an empty list", () => {
  expect(searchInsert([], 4)).toBe(0);
});

test("a missing number among 100,000", () => {
  expect(searchInsert(_EVENS, 77777)).toBe(38889);
});

test("places a number among 100,000 by looking at no more than 60", () => {
  const { nums, counter } = _counted(_EVENS);
  expect([searchInsert(nums, 123457), counter.reads <= 60]).toEqual([
    61729,
    true,
  ]);
});
