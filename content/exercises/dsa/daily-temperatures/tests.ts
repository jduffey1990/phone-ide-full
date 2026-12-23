test("waits of different lengths in one list", () => {
  expect(dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73])).toEqual([
    1, 1, 4, 2, 1, 1, 0, 0,
  ]);
});

test("rising every day: each wait is 1, the last is 0", () => {
  expect(dailyTemperatures([30, 40, 50, 60])).toEqual([1, 1, 1, 0]);
});

test("falling every day: nobody finds a warmer day", () => {
  expect(dailyTemperatures([90, 80, 70, 60])).toEqual([0, 0, 0, 0]);
});

test("a day at the same temperature does not count as warmer", () => {
  expect(dailyTemperatures([70, 70, 71])).toEqual([2, 1, 0]);
});

test("a single day", () => {
  expect(dailyTemperatures([73])).toEqual([0]);
});
