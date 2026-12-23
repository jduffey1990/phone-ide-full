const _API = "https://jsonplaceholder.typicode.com";

// A fake fetch: routes maps a path to its JSON. Records every path asked for.
function _fake(routes: Record<string, unknown>) {
  const calls: string[] = [];
  const fetchFn = async (url: string) => {
    if (!url.startsWith(_API)) throw new Error(`unexpected URL ${url}`);
    const path = url.slice(_API.length);
    calls.push(path);
    if (!(path in routes)) throw new Error(`unexpected request for ${path}`);
    return new Response(JSON.stringify(routes[path]), { status: 200 });
  };
  return { fetchFn, calls };
}

function _album(size: number) {
  return Array.from({ length: size }, (_, i) => ({ id: i + 1, title: `photo ${i + 1}` }));
}

test("The titles are the first five, in order", async () => {
  const { fetchFn } = _fake({ "/photos?albumId=3": _album(50) });
  const [, titles] = await albumPreview(fetchFn, 3);
  expect(titles).toEqual(["photo 1", "photo 2", "photo 3", "photo 4", "photo 5"]);
});

test("The count is the whole album, not the size of the preview", async () => {
  const { fetchFn } = _fake({ "/photos?albumId=3": _album(50) });
  const [count] = await albumPreview(fetchFn, 3);
  expect(count).toBe(50);
});

test("A short album returns the titles it has", async () => {
  const { fetchFn } = _fake({ "/photos?albumId=4": _album(2) });
  const [count, titles] = await albumPreview(fetchFn, 4);
  expect(count).toBe(2);
  expect(titles).toEqual(["photo 1", "photo 2"]);
});

test("An empty album is zero and no titles", async () => {
  const { fetchFn } = _fake({ "/photos?albumId=6": [] });
  const [count, titles] = await albumPreview(fetchFn, 6);
  expect(count).toBe(0);
  expect(titles).toEqual([]);
});

test("Count and titles come from a single request for that album", async () => {
  const { fetchFn, calls } = _fake({ "/photos?albumId=8": _album(6) });
  await albumPreview(fetchFn, 8);
  expect(calls).toEqual(["/photos?albumId=8"]);
});
