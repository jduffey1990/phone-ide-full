// Serves one resource at "/a" with a version tag, and 404 elsewhere. Records the If-None-Match values it saw.
function _fakeServer(body: unknown, etag: string | null = '"v1"', name = "ETag") {
  const server = {
    body,
    etag,
    seen: [] as (string | null)[],
    fetchFn: async (url: string, init: RequestInit = {}) => {
      const sent = new Headers(init.headers).get("If-None-Match");
      server.seen.push(sent);
      if (url !== "/a") return new Response(JSON.stringify({ error: "not found" }), { status: 404 });
      const headers: Record<string, string> = {};
      if (server.etag !== null) headers[name] = server.etag;
      if (server.etag !== null && sent === server.etag) return new Response(null, { status: 304, headers });
      return new Response(JSON.stringify(server.body), { status: 200, headers });
    },
  };
  return server;
}

test("the first request has no If-None-Match and returns the body", async () => {
  const server = _fakeServer({ title: "first" });
  const cache = new EtagCache(server.fetchFn);
  expect(await cache.get("/a")).toEqual({ title: "first" });
  expect(server.seen).toEqual([null]);
});

test("the second request sends the stored ETag as If-None-Match", async () => {
  const server = _fakeServer({ title: "first" });
  const cache = new EtagCache(server.fetchFn);
  await cache.get("/a");
  await cache.get("/a");
  expect(server.seen).toEqual([null, '"v1"']);
});

test("a 304 returns the stored body", async () => {
  const server = _fakeServer({ title: "first" });
  const cache = new EtagCache(server.fetchFn);
  await cache.get("/a");
  expect(await cache.get("/a")).toEqual({ title: "first" });
});

test("a changed resource comes back new, and its ETag replaces the stored one", async () => {
  const server = _fakeServer({ title: "first" });
  const cache = new EtagCache(server.fetchFn);
  await cache.get("/a");
  server.body = { title: "second" };
  server.etag = '"v2"';
  expect(await cache.get("/a")).toEqual({ title: "second" });
  expect(await cache.get("/a")).toEqual({ title: "second" });
  expect(server.seen).toEqual([null, '"v1"', '"v2"']);
});

test("an etag header in lowercase is still used", async () => {
  const server = _fakeServer({ title: "first" }, '"v1"', "etag");
  const cache = new EtagCache(server.fetchFn);
  await cache.get("/a");
  await cache.get("/a");
  expect(server.seen).toEqual([null, '"v1"']);
});

test("a response without an ETag is not stored", async () => {
  const server = _fakeServer({ title: "first" }, null);
  const cache = new EtagCache(server.fetchFn);
  await cache.get("/a");
  expect(await cache.get("/a")).toEqual({ title: "first" });
  expect(server.seen).toEqual([null, null]);
});

test("a 404 still fails, with the status in the message", async () => {
  const server = _fakeServer({ title: "first" });
  await expect(new EtagCache(server.fetchFn).get("/missing")).rejects.toThrow("404");
});
