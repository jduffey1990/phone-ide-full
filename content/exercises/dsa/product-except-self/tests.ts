// Adding 0 turns -0 into 0, so the two compare equal.
const _products = (nums: number[]) => {
  const result = productExceptSelf(nums);
  return Array.isArray(result) ? result.map((v: number) => v + 0) : result;
};

test("each position is the product of the other three", () => {
  expect(_products([1, 2, 3, 4])).toEqual([24, 12, 8, 6]);
});

test("with two numbers, each gets the other", () => {
  expect(_products([2, 3])).toEqual([3, 2]);
});

test("one zero: only its own position is non-zero", () => {
  expect(_products([-1, 1, 0, -3, 3])).toEqual([0, 0, 9, 0, 0]);
});

test("a zero at the front leaves the product of the rest there", () => {
  expect(_products([0, 4, 5])).toEqual([20, 0, 0]);
});

test("two zeros make every position 0", () => {
  expect(_products([0, 0])).toEqual([0, 0]);
});

test("signs follow the numbers left in the product", () => {
  expect(_products([-2, -3, 4])).toEqual([-12, -8, 6]);
});

test("equal values are still separate positions", () => {
  expect(_products([2, 2, 2])).toEqual([4, 4, 4]);
});

test("a single element leaves an empty product, which is 1", () => {
  expect(_products([5])).toEqual([1]);
});

test("100,000 numbers", () => {
  const ones = new Array(100000).fill(1);
  expect(_products(ones)).toEqual(ones);
});
