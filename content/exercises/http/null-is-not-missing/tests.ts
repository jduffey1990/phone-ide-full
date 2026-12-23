function _user(extra: Record<string, unknown> = {}) {
  return { name: "Ada", email: "ada@example.com", ...extra };
}

test("a user with a company shows the company's name", () => {
  const card = userCard(_user({ company: { name: "Initech", catchPhrase: "x", bs: "y" } }));
  expect(card).toEqual({ name: "Ada", email: "ada@example.com", company: "Initech" });
});

test('company: null shows "none" instead of crashing', () => {
  expect(userCard(_user({ company: null })).company).toBe("none");
});

test('no company key at all also shows "none"', () => {
  expect(userCard(_user()).company).toBe("none");
});

test("the other fields still come through when there is no company", () => {
  expect(userCard(_user({ company: null }))).toEqual({ name: "Ada", email: "ada@example.com", company: "none" });
});
