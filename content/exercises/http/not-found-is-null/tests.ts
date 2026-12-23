// A fake fetch that answers every request with one status and JSON body, and records the URLs.
function _fake(status: number, body: unknown = {}) {
  const urls: string[] = [];
  const fetchFn = async (url: string) => {
    urls.push(url);
    return new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
  };
  return { fetchFn, urls };
}

test("asks for the right URL", async () => {
  const { fetchFn, urls } = _fake(200, { id: 3, name: "Clementine" });
  await findUser(3, fetchFn);
  expect(urls).toEqual(["https://jsonplaceholder.typicode.com/users/3"]);
});

test("a user that exists is returned", async () => {
  const { fetchFn } = _fake(200, { id: 1, name: "Leanne" });
  expect(await findUser(1, fetchFn)).toEqual({ id: 1, name: "Leanne" });
});

test("a 404 means no such user: null", async () => {
  const { fetchFn } = _fake(404, {});
  expect(await findUser(999, fetchFn)).toBe(null);
});

test("a 500 is not 'no such user', it raises", async () => {
  const { fetchFn } = _fake(500, { error: "db down" });
  await expect(findUser(1, fetchFn)).rejects.toThrow("500");
});

test("a 403 raises too", async () => {
  const { fetchFn } = _fake(403, {});
  await expect(findUser(1, fetchFn)).rejects.toThrow("403");
});
