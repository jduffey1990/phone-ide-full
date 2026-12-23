// A fake server that, like the real one, reads the body only when Content-Type says JSON.
function _server(status = 201) {
  const seen: { url: string; method?: string; contentType: string | null; body: unknown }[] = [];
  const fetchFn = async (url: string, init: RequestInit = {}) => {
    const contentType = new Headers(init.headers).get("Content-Type");
    seen.push({ url, method: init.method, contentType, body: init.body });
    let parsed = {};
    if (contentType !== null && contentType.includes("application/json") && typeof init.body === "string") {
      parsed = JSON.parse(init.body);
    }
    return new Response(JSON.stringify({ ...parsed, id: 201 }), { status });
  };
  return { fetchFn, seen };
}

const _todo = { title: "practice", completed: false };

test("POSTs to /todos", async () => {
  const { fetchFn, seen } = _server();
  await createTodo(_todo, fetchFn);
  expect([seen[0].method, seen[0].url]).toEqual(["POST", "https://jsonplaceholder.typicode.com/todos"]);
});

test("the body is the todo as JSON text", async () => {
  const { fetchFn, seen } = _server();
  await createTodo(_todo, fetchFn);
  expect(typeof seen[0].body).toBe("string");
  expect(JSON.parse(String(seen[0].body))).toEqual(_todo);
});

test("the body is labeled as JSON", async () => {
  const { fetchFn, seen } = _server();
  await createTodo(_todo, fetchFn);
  expect(seen[0].contentType).toContain("application/json");
});

test("the server reads the todo and sends it back as created", async () => {
  const { fetchFn } = _server();
  expect(await createTodo(_todo, fetchFn)).toEqual({ title: "practice", completed: false, id: 201 });
});

test("an error status throws", async () => {
  const { fetchFn } = _server(500);
  await expect(createTodo(_todo, fetchFn)).rejects.toThrow("500");
});
