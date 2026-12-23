function _make(...words: string[]) {
  const t = new Trie();
  for (const w of words) t.add(w);
  return t;
}

test("every word under the prefix, in alphabetical order", () => {
  const t = _make("car", "cart", "care", "cat", "dog");
  expect(t.startingWith("car")).toEqual(["car", "care", "cart"]);
});

test("a shorter prefix reaches more words", () => {
  const t = _make("car", "cart", "care", "cat", "dog");
  expect(t.startingWith("ca")).toEqual(["car", "care", "cart", "cat"]);
});

test("a stored word that is also a prefix of another is listed", () => {
  expect(_make("cart", "car").startingWith("car")).toEqual(["car", "cart"]);
});

test("a prefix of a stored word is not itself a stored word", () => {
  expect(_make("cart").startingWith("car")).toEqual(["cart"]);
});

test("a whole word as the prefix finds itself", () => {
  expect(_make("cart").startingWith("cart")).toEqual(["cart"]);
});

test("no word under the prefix gives an empty list", () => {
  expect(_make("car").startingWith("dog")).toEqual([]);
});

test("a prefix longer than any word gives an empty list", () => {
  expect(_make("car").startingWith("cars")).toEqual([]);
});

test("the empty prefix lists every word", () => {
  expect(_make("b", "a", "ab").startingWith("")).toEqual(["a", "ab", "b"]);
});

test("a word added twice is listed once", () => {
  expect(_make("cat", "car", "cat").startingWith("cat")).toEqual(["cat"]);
});
