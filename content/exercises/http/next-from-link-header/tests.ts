test("next listed first", () => {
  const header = '<https://x.test/i?page=2>; rel="next", <https://x.test/i?page=9>; rel="last"';
  expect(nextLink(header)).toBe("https://x.test/i?page=2");
});

test("next listed after prev", () => {
  const header =
    '<https://x.test/i?page=1>; rel="prev", <https://x.test/i?page=3>; rel="next", ' +
    '<https://x.test/i?page=9>; rel="last"';
  expect(nextLink(header)).toBe("https://x.test/i?page=3");
});

test("the last page has no next", () => {
  const header = '<https://x.test/i?page=1>; rel="first", <https://x.test/i?page=8>; rel="prev"';
  expect(nextLink(header)).toBe(null);
});

test("a null header means no next", () => {
  expect(nextLink(null)).toBe(null);
});

test("an empty header means no next", () => {
  expect(nextLink("")).toBe(null);
});

test("a comma inside a URL does not split it", () => {
  const header = '<https://x.test/i?labels=bug,ui&page=2>; rel="next", <https://x.test/i?labels=bug,ui&page=4>; rel="last"';
  expect(nextLink(header)).toBe("https://x.test/i?labels=bug,ui&page=2");
});

test('rel="next last" on the second-to-last page still counts as next', () => {
  const header = '<https://x.test/i?page=1>; rel="prev", <https://x.test/i?page=3>; rel="next last"';
  expect(nextLink(header)).toBe("https://x.test/i?page=3");
});
