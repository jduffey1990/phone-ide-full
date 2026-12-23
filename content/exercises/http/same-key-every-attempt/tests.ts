// Creates orders, remembers idempotency keys, and can lose the response on chosen attempts.
function _fakeServer(loseResponseOn: number[] = []) {
  const server = {
    created: [] as { id?: number; title: string }[],
    keysSeen: [] as string[],
    attempt: 0,
    post: async (url: string, body: { title: string }, headers: Record<string, string>) => {
      server.attempt++;
      const key = headers["Idempotency-Key"];
      server.keysSeen.push(key);
      if (!byKey.has(key)) {
        const order = { ...body, id: server.created.length + 1 };
        server.created.push(order);
        byKey.set(key, order);
      }
      if (loseResponseOn.includes(server.attempt)) {
        const lost = new Error("response lost");
        lost.name = "TimeoutError";
        throw lost;
      }
      return byKey.get(key);
    },
  };
  const byKey = new Map<string, { id?: number; title: string }>();
  return server;
}

function _keyMaker() {
  let n = 0;
  return () => `key-${++n}`;
}

test("one attempt creates one order and returns it", async () => {
  const server = _fakeServer();
  const order = await createOrder({ title: "tea" }, server.post, _keyMaker());
  expect(order).toEqual({ title: "tea", id: 1 });
  expect(server.created).toHaveLength(1);
});

test("when the first response is lost, the retry gets the same order back instead of a second one", async () => {
  const server = _fakeServer([1]);
  const order = await createOrder({ title: "tea" }, server.post, _keyMaker());
  expect(server.created).toHaveLength(1);
  expect(order.id).toBe(1);
});

test("every attempt sends the same key", async () => {
  const server = _fakeServer([1, 2]);
  await createOrder({ title: "tea" }, server.post, _keyMaker());
  expect(server.keysSeen).toEqual(["key-1", "key-1", "key-1"]);
});

test("a second order gets a key of its own", async () => {
  const server = _fakeServer();
  const newKey = _keyMaker();
  await createOrder({ title: "tea" }, server.post, newKey);
  await createOrder({ title: "tea" }, server.post, newKey);
  expect(server.created).toHaveLength(2);
});

test("after the last attempt the timeout reaches the caller", async () => {
  const server = _fakeServer([1, 2, 3]);
  await expect(createOrder({ title: "tea" }, server.post, _keyMaker())).rejects.toThrow("response lost");
  expect(server.attempt).toBe(3);
});
