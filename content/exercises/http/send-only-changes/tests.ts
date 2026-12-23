test("only the changed field is sent", () => {
  expect(patchBody({ title: "a", body: "b" }, { title: "new", body: "b" })).toEqual({ title: "new" });
});

test("nothing changed, nothing to send", () => {
  expect(patchBody({ title: "a" }, { title: "a" })).toEqual({});
});

test("changing to 0, empty string, or false is still a change", () => {
  const before = { views: 5, note: "hi", done: true };
  const after = { views: 0, note: "", done: false };
  expect(patchBody(before, after)).toEqual({ views: 0, note: "", done: false });
});

test("clearing a field to null is sent as null", () => {
  expect(patchBody({ due: "2025-01-01" }, { due: null })).toEqual({ due: null });
});

test("a field that only exists in after is sent", () => {
  expect(patchBody({ title: "a" }, { title: "a", due: "2025-01-01" })).toEqual({ due: "2025-01-01" });
});

test("a new field is sent even when its value is null", () => {
  expect(patchBody({ title: "a" }, { title: "a", due: null })).toEqual({ due: null });
});
