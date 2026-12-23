test("the same letters in another order are an anagram", () => {
  expect(isAnagram("anagram", "nagaram")).toBe(true);
});

test("one different letter is not an anagram", () => {
  expect(isAnagram("rat", "car")).toBe(false);
});

test("same letters with different counts are not an anagram: aacc and ccac", () => {
  expect(isAnagram("aacc", "ccac")).toBe(false);
});

test("an extra letter in the second string is not an anagram", () => {
  expect(isAnagram("a", "ab")).toBe(false);
});

test("a missing letter in the second string is not an anagram", () => {
  expect(isAnagram("ab", "a")).toBe(false);
});

test("two empty strings are anagrams", () => {
  expect(isAnagram("", "")).toBe(true);
});

test("a word is an anagram of itself", () => {
  expect(isAnagram("listen", "listen")).toBe(true);
});

test("uppercase and lowercase are different characters", () => {
  expect(isAnagram("Ab", "ab")).toBe(false);
});
