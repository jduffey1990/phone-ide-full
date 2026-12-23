// A fake fetch: values maps url to a JSON value, or to a status of 400 or more to answer with. Records calls.
function _fake(values: Record<string, unknown>) {
  const calls: string[] = [];
  const fetchFn = async (url: string) => {
    calls.push(url);
    const value = values[url];
    if (typeof value === "number" && value >= 400) return new Response("{}", { status: value });
    return new Response(JSON.stringify(value));
  };
  return { fetchFn, calls };
}

function _clock() {
  const clock = { now: 100, read: () => clock.now };
  return clock;
}

test("a second get inside the lifetime does not fetch again", async () => {
  const { fetchFn, calls } = _fake({ u: { id: 1 } });
  const clock = _clock();
  const cache = new TtlCache(fetchFn, 60, clock.read);
  await cache.get("u");
  clock.now += 59.9;
  expect(await cache.get("u")).toEqual({ id: 1 });
  expect(calls).toEqual(["u"]);
});

test("at exactly the lifetime the entry is stale and is fetched again", async () => {
  const { fetchFn, calls } = _fake({ u: { id: 1 } });
  const clock = _clock();
  const cache = new TtlCache(fetchFn, 60, clock.read);
  await cache.get("u");
  clock.now += 60;
  await cache.get("u");
  expect(calls).toEqual(["u", "u"]);
});

test("a refetched entry is fresh for a full lifetime again", async () => {
  const { fetchFn, calls } = _fake({ u: { id: 1 } });
  const clock = _clock();
  const cache = new TtlCache(fetchFn, 60, clock.read);
  await cache.get("u");
  clock.now += 60;
  await cache.get("u");
  clock.now += 59;
  await cache.get("u");
  expect(calls).toEqual(["u", "u"]);
});

test("different URLs are cached separately", async () => {
  const { fetchFn, calls } = _fake({ a: 1, b: 2 });
  const cache = new TtlCache(fetchFn, 60, _clock().read);
  expect([await cache.get("a"), await cache.get("b"), await cache.get("a")]).toEqual([1, 2, 1]);
  expect(calls).toEqual(["a", "b"]);
});

test("an empty list is a real answer and is cached", async () => {
  const { fetchFn, calls } = _fake({ list: [] });
  const cache = new TtlCache(fetchFn, 60, _clock().read);
  expect([await cache.get("list"), await cache.get("list")]).toEqual([[], []]);
  expect(calls).toEqual(["list"]);
});

test("a null body is a real answer and is cached", async () => {
  const { fetchFn, calls } = _fake({ none: null });
  const cache = new TtlCache(fetchFn, 60, _clock().read);
  expect([await cache.get("none"), await cache.get("none")]).toEqual([null, null]);
  expect(calls).toEqual(["none"]);
});

test("a failed fetch reaches the caller and is tried again next time", async () => {
  const { fetchFn, calls } = _fake({ u: 503 });
  const cache = new TtlCache(fetchFn, 60, _clock().read);
  await expect(cache.get("u")).rejects.toThrow("503");
  await expect(cache.get("u")).rejects.toThrow("503");
  expect(calls).toEqual(["u", "u"]);
});
