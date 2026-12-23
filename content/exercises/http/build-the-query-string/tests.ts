const _BASE_URL = "https://api.test/search";

// The [key, value] pairs a server would read from the URL, plus the URL before the ?.
function _readBack(url: string) {
  if (typeof url !== "string") throw new Error(`expected a URL string, got ${url}`);
  const parsed = new URL(url);
  if (parsed.hash !== "") throw new Error(`part of the URL became a #fragment: ${url}`);
  return [url.split("?")[0], [...parsed.searchParams]];
}

test("each parameter becomes a key=value pair after the ?", () => {
  const url = buildUrl(_BASE_URL, { q: "boat", limit: 10 });
  expect(_readBack(url)).toEqual([_BASE_URL, [["q", "boat"], ["limit", "10"]]]);
});

test("a space and an & inside a value reach the server as part of that value", () => {
  const url = buildUrl(_BASE_URL, { q: "salt & pepper", limit: 10 });
  expect(_readBack(url)).toEqual([_BASE_URL, [["q", "salt & pepper"], ["limit", "10"]]]);
});

test("an = and a # inside a value do not start a new pair or a fragment", () => {
  const url = buildUrl(_BASE_URL, { q: "a=b #1" });
  expect(_readBack(url)).toEqual([_BASE_URL, [["q", "a=b #1"]]]);
});

test("a null value is left out", () => {
  const url = buildUrl(_BASE_URL, { q: "boat", sort: null });
  expect(_readBack(url)).toEqual([_BASE_URL, [["q", "boat"]]]);
});

test("0 is a real value and is sent", () => {
  expect(buildUrl(_BASE_URL, { page: 0 })).toBe(_BASE_URL + "?page=0");
});

test("an empty string is a real value and is sent", () => {
  expect(buildUrl(_BASE_URL, { q: "" })).toBe(_BASE_URL + "?q=");
});

test("when every value is null the base comes back with no ?", () => {
  expect(buildUrl(_BASE_URL, { sort: null })).toBe(_BASE_URL);
});

test("no parameters, no ?", () => {
  expect(buildUrl(_BASE_URL, {})).toBe(_BASE_URL);
});
