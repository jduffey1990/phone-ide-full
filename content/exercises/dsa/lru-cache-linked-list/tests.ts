test("evictions follow the order of use across gets and puts", () => {
  const cache = new LRUCache(2);
  cache.put(1, 1);
  cache.put(2, 2);
  expect(cache.get(1)).toBe(1);
  cache.put(3, 3);
  expect(cache.get(2)).toBe(-1);
  cache.put(4, 4);
  expect(cache.get(1)).toBe(-1);
  expect(cache.get(3)).toBe(3);
  expect(cache.get(4)).toBe(4);
});

test("a missing key is -1", () => {
  const cache = new LRUCache(1);
  expect(cache.get(9)).toBe(-1);
});

test("updating a key refreshes it and keeps the size", () => {
  const cache = new LRUCache(2);
  cache.put(1, 1);
  cache.put(2, 2);
  cache.put(1, 10);
  cache.put(3, 3);
  expect(cache.get(2)).toBe(-1);
  expect(cache.get(1)).toBe(10);
  expect(cache.get(3)).toBe(3);
});

test("a get protects a key from eviction", () => {
  const cache = new LRUCache(2);
  cache.put(1, 1);
  cache.put(2, 2);
  cache.get(1);
  cache.put(3, 3);
  expect(cache.get(1)).toBe(1);
  expect(cache.get(2)).toBe(-1);
});

test("capacity one keeps only the newest", () => {
  const cache = new LRUCache(1);
  cache.put(1, 1);
  cache.put(2, 2);
  expect(cache.get(1)).toBe(-1);
  expect(cache.get(2)).toBe(2);
});

test("each put over capacity evicts exactly one key, the least recent", () => {
  const cache = new LRUCache(3);
  cache.put(1, 1);
  cache.put(2, 2);
  cache.put(3, 3);
  cache.put(4, 4);
  expect(cache.get(1)).toBe(-1);
  cache.put(5, 5);
  expect(cache.get(2)).toBe(-1);
  expect(cache.get(3)).toBe(3);
});

test("a stored value of 0 is a hit, not a miss", () => {
  const cache = new LRUCache(2);
  cache.put(7, 0);
  expect(cache.get(7)).toBe(0);
});
