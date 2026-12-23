test("going over capacity drops the oldest", () => {
  const c = new LruCache<string, number>(2);
  c.set("a", 1);
  c.set("b", 2);
  c.set("c", 3);
  expect([c.get("a"), c.get("b"), c.get("c")]).toEqual([undefined, 2, 3]);
});

test("a get makes an entry recent again", () => {
  const c = new LruCache<string, number>(2);
  c.set("a", 1);
  c.set("b", 2);
  c.get("a");
  c.set("c", 3);
  expect([c.get("a"), c.get("b")]).toEqual([1, undefined]);
});

test("setting an existing key updates it and does not evict anyone", () => {
  const c = new LruCache<string, number>(2);
  c.set("a", 1);
  c.set("b", 2);
  c.set("a", 10);
  expect([c.size, c.get("a"), c.get("b")]).toEqual([2, 10, 2]);
});

test("re-setting a key makes it recent", () => {
  const c = new LruCache<string, number>(2);
  c.set("a", 1);
  c.set("b", 2);
  c.set("a", 10);
  c.set("c", 3);
  expect([c.get("a"), c.get("b")]).toEqual([10, undefined]);
});

test("a stored 0 still counts as a use", () => {
  const c = new LruCache<string, number>(2);
  c.set("zero", 0);
  c.set("b", 2);
  expect(c.get("zero")).toBe(0);
  c.set("c", 3);
  expect([c.get("zero"), c.get("b")]).toEqual([0, undefined]);
});
