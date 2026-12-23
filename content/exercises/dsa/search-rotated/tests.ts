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

test("a target after the drop", () => {
  expect(search([4, 5, 6, 7, 0, 1, 2], 0)).toBe(4);
});

test("a target before the drop", () => {
  expect(search([4, 5, 6, 7, 0, 1, 2], 5)).toBe(1);
});

test("a value that is not in the list is -1", () => {
  expect(search([4, 5, 6, 7, 0, 1, 2], 3)).toBe(-1);
});

test("the first element, which is the largest end of the drop", () => {
  expect(search([5, 1, 3], 5)).toBe(0);
});

test("the last element", () => {
  expect(search([4, 5, 6, 7, 0, 1, 2], 2)).toBe(6);
});

test("the drop sits in the left half", () => {
  expect(search([6, 7, 0, 1, 2, 4, 5], 7)).toBe(1);
});

test("a list that is not rotated", () => {
  expect(search([1, 2, 3, 4, 5], 3)).toBe(2);
});

test("two elements, rotated, target second", () => {
  expect(search([3, 1], 1)).toBe(1);
});

test("a single element that is the target", () => {
  expect(search([1], 1)).toBe(0);
});

test("a single element that is not the target", () => {
  expect(search([1], 0)).toBe(-1);
});

test("an empty list holds nothing", () => {
  expect(search([], 5)).toBe(-1);
});

test("finds one of 100,000 numbers by looking at no more than 120", () => {
  const { nums, counter } = _counted(_rotated(100000, 33333));
  expect([search(nums, 12345), counter.reads <= 120]).toEqual([79012, true]);
});

test("gives up on a missing number after looking at no more than 120", () => {
  const { nums, counter } = _counted(_rotated(100000, 33333));
  expect([search(nums, -1), counter.reads <= 120]).toEqual([-1, true]);
});
