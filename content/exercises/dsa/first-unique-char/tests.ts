test("the first character is the unique one", () => {
  expect(firstUniqChar("notebook")).toBe(0);
});

test("the unique character sits after some repeated ones", () => {
  expect(firstUniqChar("level")).toBe(2);
});

test("every character repeats", () => {
  expect(firstUniqChar("aabb")).toBe(-1);
});

test("an empty string has no unique character", () => {
  expect(firstUniqChar("")).toBe(-1);
});

test("a single character is unique", () => {
  expect(firstUniqChar("z")).toBe(0);
});

test("the unique character is the last one", () => {
  expect(firstUniqChar("aabbc")).toBe(4);
});

test("a character whose repeat comes later is not unique: abcabcd", () => {
  expect(firstUniqChar("abcabcd")).toBe(6);
});

test("with several unique characters the earliest index wins", () => {
  expect(firstUniqChar("xaybx")).toBe(1);
});

test("a character seen three times is not unique", () => {
  expect(firstUniqChar("dddccdbba")).toBe(8);
});

test("100,001 characters with the unique one last", () => {
  expect(firstUniqChar("ab".repeat(50000) + "c")).toBe(100000);
});
