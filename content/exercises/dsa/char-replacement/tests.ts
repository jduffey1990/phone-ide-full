test('one replacement turns "AABA" into four of a kind', () => {
  expect(characterReplacement("AABABBA", 1)).toBe(4);
});

test('two replacements cover the whole of "ABAB"', () => {
  expect(characterReplacement("ABAB", 2)).toBe(4);
});

test("all different letters: one replacement makes a pair", () => {
  expect(characterReplacement("ABCDE", 1)).toBe(2);
});

test("the letter kept is the most common in the window, not the first", () => {
  expect(characterReplacement("ABBB", 1)).toBe(4);
});

test("replacements can join two runs of the same letter", () => {
  expect(characterReplacement("AABCAAA", 2)).toBe(7);
});

test("with k = 0 the answer is the longest existing run", () => {
  expect(characterReplacement("AABBBA", 0)).toBe(3);
});

test("an already uniform string needs no replacements", () => {
  expect(characterReplacement("AAAA", 0)).toBe(4);
});

test("the answer cannot be longer than the string", () => {
  expect(characterReplacement("AB", 5)).toBe(2);
});

test("an empty string is length 0", () => {
  expect(characterReplacement("", 2)).toBe(0);
});

test("40,000 alternating letters, one replacement", () => {
  expect(characterReplacement("AB".repeat(20000), 1)).toBe(3);
});
