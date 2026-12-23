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

test("Posts are numbered from 1, not by their own id", async () => {
  const { fetchFn } = _fake({
    "/posts?userId=5": [
      { id: 41, userId: 5, title: "alpha" },
      { id: 42, userId: 5, title: "beta" },
    ],
  });
  expect(await numberedPostTitles(fetchFn, 5)).toEqual([
    "The title for user 5's post 1 is alpha",
    "The title for user 5's post 2 is beta",
  ]);
});

test("The only request is /posts?userId=9, so the server does the filtering", async () => {
  const { fetchFn, calls } = _fake({ "/posts?userId=9": [{ id: 81, userId: 9, title: "gamma" }] });
  expect(await numberedPostTitles(fetchFn, 9)).toEqual(["The title for user 9's post 1 is gamma"]);
  expect(calls).toEqual(["/posts?userId=9"]);
});

test("A user with no posts gives no lines", async () => {
  const { fetchFn } = _fake({ "/posts?userId=3": [] });
  expect(await numberedPostTitles(fetchFn, 3)).toEqual([]);
});
