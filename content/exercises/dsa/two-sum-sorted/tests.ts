// 100,000 multiples of 3, with the two middle values nudged up by 1.
// Only those two add up to a target that is 2 more than a multiple of 3.
function _separatedPair(): [number[], number] {
  const numbers = Array.from({ length: 100000 }, (_, i) => 3 * i);
  numbers[49999] += 1;
  numbers[50000] += 1;
  return [numbers, numbers[49999] + numbers[50000]];
}

test("positions count from 1: the first two numbers are [1, 2]", () => {
  expect(twoSumSorted([2, 7, 11, 15], 9)).toEqual([1, 2]);
});

test("the pair is the two ends", () => {
  expect(twoSumSorted([2, 3, 4], 6)).toEqual([1, 3]);
});

test("both ends have to move in to reach the pair", () => {
  expect(twoSumSorted([1, 3, 4, 6, 20], 10)).toEqual([3, 4]);
});

test("the pair is the last two numbers", () => {
  expect(twoSumSorted([1, 2, 3, 40, 50], 90)).toEqual([4, 5]);
});

test("a negative number and zero", () => {
  expect(twoSumSorted([-1, 0], -1)).toEqual([1, 2]);
});

test("two equal neighbors are a pair", () => {
  expect(twoSumSorted([1, 2, 3, 4, 4, 9, 56, 90], 8)).toEqual([4, 5]);
});

test("a number is not its own partner: 4 + 4 is not allowed in [1, 4, 7]", () => {
  expect(twoSumSorted([1, 4, 7], 8)).toEqual([1, 3]);
});

test("100,000 numbers with the pair in the middle finish in time", () => {
  const [numbers, target] = _separatedPair();
  expect(twoSumSorted(numbers, target)).toEqual([50000, 50001]);
});
