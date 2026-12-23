test('a repeating pattern: "abc" is the longest', () => {
  expect(lengthOfLongestSubstring("abcabcbb")).toBe(3);
});

test("one letter repeated gives 1", () => {
  expect(lengthOfLongestSubstring("bbbbb")).toBe(1);
});

test('the answer sits in the middle: "wke" in "pwwkew"', () => {
  expect(lengthOfLongestSubstring("pwwkew")).toBe(3);
});

test("no repeats at all: the whole string", () => {
  expect(lengthOfLongestSubstring("abcdef")).toBe(6);
});

test('a repeat left behind the window does not pull the left edge back: "abba"', () => {
  expect(lengthOfLongestSubstring("abba")).toBe(2);
});

test('the left edge moves just past the repeat, not to the current character: "dvdf"', () => {
  expect(lengthOfLongestSubstring("dvdf")).toBe(3);
});

test("a character first seen at index 0 still counts as seen", () => {
  expect(lengthOfLongestSubstring("abca")).toBe(3);
});

test('the window grows again after a jump: "mzuxt" in "tmmzuxt"', () => {
  expect(lengthOfLongestSubstring("tmmzuxt")).toBe(5);
});

test("spaces and symbols are characters too", () => {
  expect(lengthOfLongestSubstring("a b!c")).toBe(5);
});

test("a single character is length 1", () => {
  expect(lengthOfLongestSubstring(" ")).toBe(1);
});

test("an empty string is length 0", () => {
  expect(lengthOfLongestSubstring("")).toBe(0);
});

test("52,000 characters: the alphabet 2,000 times", () => {
  const s = "abcdefghijklmnopqrstuvwxyz".repeat(2000);
  expect(lengthOfLongestSubstring(s)).toBe(26);
});
