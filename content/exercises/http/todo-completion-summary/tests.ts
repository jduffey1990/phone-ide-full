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

function _todos(...flags: boolean[]) {
  return flags.map((completed, i) => ({ id: i + 1, completed }));
}

test("Counts the completed todos and what is left", async () => {
  const { fetchFn } = _fake({ "/todos": _todos(true, false, true, false, false) });
  expect(await todoSummary(fetchFn)).toBe("there are 2 completed todos in a list of 5, leaving 3 to complete");
});

test("Nothing completed leaves everything", async () => {
  const { fetchFn } = _fake({ "/todos": _todos(false, false) });
  expect(await todoSummary(fetchFn)).toBe("there are 0 completed todos in a list of 2, leaving 2 to complete");
});

test("Everything completed leaves nothing", async () => {
  const { fetchFn } = _fake({ "/todos": _todos(true, true, true) });
  expect(await todoSummary(fetchFn)).toBe("there are 3 completed todos in a list of 3, leaving 0 to complete");
});

test("An empty list is zero of zero", async () => {
  const { fetchFn } = _fake({ "/todos": [] });
  expect(await todoSummary(fetchFn)).toBe("there are 0 completed todos in a list of 0, leaving 0 to complete");
});

test("The todos come from one request to /todos", async () => {
  const { fetchFn, calls } = _fake({ "/todos": _todos(true) });
  await todoSummary(fetchFn);
  expect(calls).toEqual(["/todos"]);
});
