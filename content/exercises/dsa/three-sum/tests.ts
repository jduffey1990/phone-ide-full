const _anyOrder = (triplets: number[][]) =>
  Array.isArray(triplets)
    ? triplets
        .map((triplet) => [...triplet].sort((a, b) => a - b))
        .sort((a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2])
    : triplets;

test("two triplets, one of them using -1 twice", () => {
  const result = threeSum([-1, 0, 1, 2, -1, -4]);
  expect(_anyOrder(result)).toEqual([
    [-1, -1, 2],
    [-1, 0, 1],
  ]);
});

test("no three numbers add up to 0", () => {
  expect(_anyOrder(threeSum([0, 1, 1]))).toEqual([]);
});

test("an empty list has no triplets", () => {
  expect(_anyOrder(threeSum([]))).toEqual([]);
});

test("two numbers are not enough for a triplet", () => {
  expect(_anyOrder(threeSum([-1, 1]))).toEqual([]);
});

test("three zeros are a triplet", () => {
  expect(_anyOrder(threeSum([0, 0, 0]))).toEqual([[0, 0, 0]]);
});

test("four zeros still give one triplet", () => {
  expect(_anyOrder(threeSum([0, 0, 0, 0]))).toEqual([[0, 0, 0]]);
});

test("repeated values that form the same triplet are reported once", () => {
  expect(_anyOrder(threeSum([-2, 0, 0, 2, 2]))).toEqual([[-2, 0, 2]]);
});

test("a value that appears once is not used twice: [-2, 1] has no [-2, 1, 1]", () => {
  expect(_anyOrder(threeSum([-2, 1, 3]))).toEqual([]);
});

test("equal positive numbers never add up to 0", () => {
  expect(_anyOrder(threeSum([1, 1, 1]))).toEqual([]);
});

test("equal negative numbers never add up to 0", () => {
  expect(_anyOrder(threeSum([-1, -1, -1]))).toEqual([]);
});

test("values are ordered as numbers: -10, 1, 9", () => {
  expect(_anyOrder(threeSum([9, -10, 1, 100]))).toEqual([[-10, 1, 9]]);
});

test("one smallest number can start several triplets", () => {
  const result = threeSum([-4, -1, 0, 1, 2, 3, 4, 5]);
  expect(_anyOrder(result)).toEqual([
    [-4, -1, 5],
    [-4, 0, 4],
    [-4, 1, 3],
    [-1, 0, 1],
  ]);
});
