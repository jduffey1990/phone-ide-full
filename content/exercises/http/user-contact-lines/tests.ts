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

test("Each user becomes one line, in the order the API sends them", async () => {
  const { fetchFn } = _fake({
    "/users": [
      { id: 1, name: "Leanne Graham", email: "Sincere@april.biz" },
      { id: 2, name: "Ervin Howell", email: "Shanna@melissa.tv" },
    ],
  });
  expect(await userContactLines(fetchFn)).toEqual([
    "user Leanne Graham has an email of Sincere@april.biz",
    "user Ervin Howell has an email of Shanna@melissa.tv",
  ]);
});

test("The users come from one request to /users", async () => {
  const { fetchFn, calls } = _fake({ "/users": [{ id: 1, name: "A", email: "a@x.io" }] });
  await userContactLines(fetchFn);
  expect(calls).toEqual(["/users"]);
});

test("No users gives no lines", async () => {
  const { fetchFn } = _fake({ "/users": [] });
  expect(await userContactLines(fetchFn)).toEqual([]);
});
