const _numbers = Array.from({ length: 2000 }, (_, i) => String(i));
const _long = _numbers.join(" ");
const _longReversed = [..._numbers].reverse().join(" ");

test("words come back last to first", () => {
  expect(reverseWords("the sky is blue")).toEqual("blue is sky the");
});

test("leading and trailing spaces are dropped", () => {
  expect(reverseWords("  hello world  ")).toEqual("world hello");
});

test("a run of spaces between words becomes one space", () => {
  expect(reverseWords("a good   example")).toEqual("example good a");
});

test("spaces on both ends and in the middle at once", () => {
  expect(reverseWords("  x  y ")).toEqual("y x");
});

test("a single word is returned as it is", () => {
  expect(reverseWords("a")).toEqual("a");
});

test("an empty string gives an empty string", () => {
  expect(reverseWords("")).toEqual("");
});

test("a string of only spaces gives an empty string", () => {
  expect(reverseWords("     ")).toEqual("");
});

test("2,000 words", () => {
  expect(reverseWords(_long)).toEqual(_longReversed);
});
