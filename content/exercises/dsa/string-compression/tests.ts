test("each run becomes its character and its length", () => {
  expect(compress("aabcccccaaa")).toEqual("a2b1c5a3");
});

test("the last run is written even though nothing follows it", () => {
  expect(compress("aaaab")).toEqual("a4b1");
});

test("a long run at the very end is counted in full", () => {
  expect(compress("a" + "b".repeat(32))).toEqual("a1b32");
});

test("no repeats would double the length, so the original comes back", () => {
  expect(compress("abc")).toEqual("abc");
});

test("a result of the same length is not shorter: aabb stays aabb", () => {
  expect(compress("aabb")).toEqual("aabb");
});

test("two of one character stays as it is, a2 saves nothing", () => {
  expect(compress("aa")).toEqual("aa");
});

test("three of one character is the shortest string worth compressing", () => {
  expect(compress("aaa")).toEqual("a3");
});

test("two runs of three", () => {
  expect(compress("aaabbb")).toEqual("a3b3");
});

test("a run of 12 is written with both digits", () => {
  expect(compress("a".repeat(12))).toEqual("a12");
});

test("upper and lower case are different characters", () => {
  expect(compress("AAAaaa")).toEqual("A3a3");
});

test("a single character is returned as it is", () => {
  expect(compress("a")).toEqual("a");
});

test("an empty string gives an empty string", () => {
  expect(compress("")).toEqual("");
});

test("100,000 of one character", () => {
  expect(compress("x".repeat(100000))).toEqual("x100000");
});
