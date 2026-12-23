function _good(): Record<string, unknown> {
  return {
    id: 1,
    name: "Leanne Graham",
    username: "Bret",
    email: "Sincere@april.biz",
    address: { street: "Kulas Light", city: "Gwenborough" },
  };
}

test("a good user becomes the app's user, extra fields dropped", () => {
  expect(parseUser(_good())).toEqual({ id: 1, name: "Leanne Graham", email: "Sincere@april.biz", city: "Gwenborough" });
});

test("a missing field is an error that names it", () => {
  const raw = _good();
  delete raw.email;
  expect(() => parseUser(raw)).toThrow("email");
});

test("a missing nested field names its path", () => {
  const raw = _good();
  raw.address = { street: "Kulas Light" };
  expect(() => parseUser(raw)).toThrow("address.city");
});

test("a null address is an error naming address, not a crash", () => {
  const raw = _good();
  raw.address = null;
  expect(() => parseUser(raw)).toThrow("address");
});

test("a null name is rejected", () => {
  const raw = _good();
  raw.name = null;
  expect(() => parseUser(raw)).toThrow("name");
});

test("an id sent as text is rejected", () => {
  const raw = _good();
  raw.id = "1";
  expect(() => parseUser(raw)).toThrow("id");
});

test("a boolean is not an id", () => {
  const raw = _good();
  raw.id = true;
  expect(() => parseUser(raw)).toThrow("id");
});
