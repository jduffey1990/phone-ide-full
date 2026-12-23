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

test("Returns the count, then the names in the order the API sends them", async () => {
  const { fetchFn } = _fake({
    "/comments?postId=1": [
      { id: 1, postId: 1, name: "second in the alphabet" },
      { id: 2, postId: 1, name: "first in the alphabet" },
    ],
  });
  const [count, names] = await commentsOnPost(fetchFn, 1);
  expect(count).toBe(2);
  expect(names).toEqual(["second in the alphabet", "first in the alphabet"]);
});

test("Both answers come from a single request for that post", async () => {
  const { fetchFn, calls } = _fake({ "/comments?postId=4": [{ id: 9, postId: 4, name: "only" }] });
  await commentsOnPost(fetchFn, 4);
  expect(calls).toEqual(["/comments?postId=4"]);
});

test("A post with no comments is zero and an empty list", async () => {
  const { fetchFn } = _fake({ "/comments?postId=7": [] });
  const [count, names] = await commentsOnPost(fetchFn, 7);
  expect(count).toBe(0);
  expect(names).toEqual([]);
});
