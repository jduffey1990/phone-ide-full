test("a URL without a query gets one", () => {
  expect(withParams("https://api.test/posts", { page: 2 })).toBe("https://api.test/posts?page=2");
});

test("an existing query is extended with &, not a second ?", () => {
  expect(withParams("https://api.test/posts?q=tea", { page: 2 })).toBe("https://api.test/posts?q=tea&page=2");
});

test("a key already present takes the new value in its old place", () => {
  const url = "https://api.test/posts?page=1&q=tea";
  expect(withParams(url, { page: 2 })).toBe("https://api.test/posts?page=2&q=tea");
});

test("the #fragment stays at the end", () => {
  const url = "https://api.test/posts?q=tea#top";
  expect(withParams(url, { page: 2 })).toBe("https://api.test/posts?q=tea&page=2#top");
});

test("encoded values in the old query survive", () => {
  const url = "https://api.test/search?q=tea+%26+cake";
  expect(withParams(url, { page: 2 })).toBe("https://api.test/search?q=tea+%26+cake&page=2");
});

test("a blank value like debug= is kept", () => {
  const url = "https://api.test/posts?debug=&q=1";
  expect(withParams(url, { page: 2 })).toBe("https://api.test/posts?debug=&q=1&page=2");
});
