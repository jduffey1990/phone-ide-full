test("one change per id, latest value, first-changed order", () => {
  expect(
    coalesce([
      { id: "a", value: "1" },
      { id: "b", value: "1" },
      { id: "a", value: "2" },
    ]),
  ).toEqual([
    { id: "a", value: "2" },
    { id: "b", value: "1" },
  ]);
});

test("numeric ids keep the order they arrived in", () => {
  const out = coalesce([
    { id: "10", value: "x" },
    { id: "2", value: "y" },
    { id: "10", value: "z" },
  ]);
  expect(out.map((c) => c.id)).toEqual(["10", "2"]);
});

test("three edits to one id leave only the last", () => {
  expect(
    coalesce([
      { id: "a", value: "1" },
      { id: "a", value: "2" },
      { id: "b", value: "9" },
      { id: "a", value: "3" },
    ]),
  ).toEqual([
    { id: "a", value: "3" },
    { id: "b", value: "9" },
  ]);
});

test("no changes, nothing to send", () => {
  expect(coalesce([])).toEqual([]);
});
