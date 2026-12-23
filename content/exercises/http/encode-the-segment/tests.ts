test("a plain id is unchanged", () => {
  expect(userUrl("7")).toBe("https://jsonplaceholder.typicode.com/users/7");
});

test("a slash is encoded, so it cannot add a path level", () => {
  expect(userUrl("a/b")).toBe("https://jsonplaceholder.typicode.com/users/a%2Fb");
});

test("../ cannot climb out of /users", () => {
  expect(userUrl("../posts")).toBe("https://jsonplaceholder.typicode.com/users/..%2Fposts");
});

test("a space in a path is %20, not +", () => {
  expect(userUrl("a b")).toBe("https://jsonplaceholder.typicode.com/users/a%20b");
});

test("? and # are encoded instead of starting a query or fragment", () => {
  expect(userUrl("x?admin=1#y")).toBe("https://jsonplaceholder.typicode.com/users/x%3Fadmin%3D1%23y");
});

test("non-ASCII text is UTF-8, percent-encoded", () => {
  expect(userUrl("zo\u00eb")).toBe("https://jsonplaceholder.typicode.com/users/zo%C3%AB");
});
