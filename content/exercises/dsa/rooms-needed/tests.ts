test("two meetings inside a long one, not overlapping each other", () => {
  expect(roomsNeeded([[0, 30], [5, 10], [15, 20]])).toBe(2);
});

test("a meeting can start the moment another ends", () => {
  expect(roomsNeeded([[1, 5], [5, 10], [10, 15]])).toBe(1);
});

test("everything at once needs a room each", () => {
  expect(roomsNeeded([[1, 4], [2, 5], [3, 6]])).toBe(3);
});

test("input order does not matter", () => {
  expect(roomsNeeded([[7, 10], [2, 4], [1, 8], [3, 5]])).toBe(3);
});

test("a freed room is reused, but only once its meeting has ended", () => {
  expect(roomsNeeded([[1, 10], [2, 3], [3, 4], [4, 11], [10, 12]])).toBe(2);
});

test("times are ordered as numbers: 9 comes before 10 and 100", () => {
  expect(roomsNeeded([[100, 110], [10, 20], [9, 10]])).toBe(1);
});

test("no meetings, no rooms", () => {
  expect(roomsNeeded([])).toBe(0);
});
