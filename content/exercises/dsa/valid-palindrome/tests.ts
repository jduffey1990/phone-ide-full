test("a sentence with spaces, punctuation and capitals is a palindrome", () => {
  expect(isPalindrome("A man, a plan, a canal: Panama")).toBe(true);
});

test("a sentence that does not mirror is not a palindrome", () => {
  expect(isPalindrome("race a car")).toBe(false);
});

test("a plain word that does not mirror is not a palindrome", () => {
  expect(isPalindrome("abc")).toBe(false);
});

test("an empty string is a palindrome", () => {
  expect(isPalindrome("")).toBe(true);
});

test("a string that is only a space is a palindrome", () => {
  expect(isPalindrome(" ")).toBe(true);
});

test("a string of only punctuation is a palindrome", () => {
  expect(isPalindrome(".,")).toBe(true);
});

test("a single letter is a palindrome", () => {
  expect(isPalindrome("a")).toBe(true);
});

test("case is ignored: Madam", () => {
  expect(isPalindrome("Madam")).toBe(true);
});

test("a digit and a letter do not match: 0P", () => {
  expect(isPalindrome("0P")).toBe(false);
});

test("digits count and a space between them does not: 123 21", () => {
  expect(isPalindrome("123 21")).toBe(true);
});

test("the underscore is neither a letter nor a digit: ab_a", () => {
  expect(isPalindrome("ab_a")).toBe(true);
});

test("quotes are skipped: No 'x' in Nixon", () => {
  expect(isPalindrome("No 'x' in Nixon")).toBe(true);
});

test("200,000 characters with one off-center mismatch finish in time", () => {
  const s = "a".repeat(100000) + "b" + "a".repeat(99999);
  expect(isPalindrome(s)).toBe(false);
});
