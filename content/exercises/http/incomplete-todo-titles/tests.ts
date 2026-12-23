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

test("Completed todos are left out and the rest keep their order", async () => {
  const { fetchFn } = _fake({
    "/todos?userId=1": [
      { id: 1, title: "write", completed: false },
      { id: 2, title: "read", completed: true },
      { id: 3, title: "ship", completed: false },
    ],
  });
  expect(await incompleteTodoTitles(fetchFn, 1)).toEqual(["write", "ship"]);
});

test("Nothing completed returns every title", async () => {
  const { fetchFn } = _fake({
    "/todos?userId=5": [
      { id: 1, title: "b", completed: false },
      { id: 2, title: "a", completed: false },
    ],
  });
  expect(await incompleteTodoTitles(fetchFn, 5)).toEqual(["b", "a"]);
});

test("Everything completed gives an empty list", async () => {
  const { fetchFn } = _fake({ "/todos?userId=2": [{ id: 1, title: "x", completed: true }] });
  expect(await incompleteTodoTitles(fetchFn, 2)).toEqual([]);
});

test("The only request is for that user's todos", async () => {
  const { fetchFn, calls } = _fake({ "/todos?userId=7": [] });
  await incompleteTodoTitles(fetchFn, 7);
  expect(calls).toEqual(["/todos?userId=7"]);
});
