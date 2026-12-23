test("a later, shorter window beats the first one found", () => {
  expect(minWindow("ADOBECODEBANC", "ABC")).toBe("BANC");
});

test("the characters of t can appear in any order", () => {
  expect(minWindow("aaabaaddae", "aed")).toBe("dae");
});

test("extra characters inside the window are fine", () => {
  expect(minWindow("aabbcc", "abc")).toBe("abbc");
});

test("surplus copies on the left are dropped", () => {
  expect(minWindow("aaab", "ab")).toBe("ab");
});

test("a character twice in t is needed twice", () => {
  expect(minWindow("abca", "aa")).toBe("abca");
});

test("too few copies of a repeated character means no window", () => {
  expect(minWindow("a", "aa")).toBe("");
});

test("a character that s does not have means no window", () => {
  expect(minWindow("abc", "z")).toBe("");
});

test("t longer than s means no window", () => {
  expect(minWindow("ab", "abc")).toBe("");
});

test("the whole string can be the answer", () => {
  expect(minWindow("abc", "cba")).toBe("abc");
});

test("a one-character t finds that character", () => {
  expect(minWindow("xyz", "y")).toBe("y");
});

test("upper and lower case are different characters", () => {
  expect(minWindow("aAbB", "AB")).toBe("AbB");
});

test("40,001 characters, the only window is the last three", () => {
  expect(minWindow("ab".repeat(20000) + "c", "abc")).toBe("abc");
});
