// A fake API that takes a few microtask turns per request. Tracks the peak in flight.
function _fakeApi() {
  const state = { running: 0, peak: 0 };
  const data: Record<string, unknown> = {
    "/posts": [
      { userId: 1, title: "first" },
      { userId: 2, title: "second" },
      { userId: 9, title: "orphan" },
    ],
    "/users": [
      { id: 1, name: "Leanne" },
      { id: 2, name: "Ervin" },
    ],
  };
  const fetchFn = async (url: string) => {
    state.running++;
    state.peak = Math.max(state.peak, state.running);
    for (let i = 0; i < 3; i++) await null;
    state.running--;
    return new Response(JSON.stringify(data[new URL(url).pathname]));
  };
  return { fetchFn, state };
}

test("both requests are in flight at the same time", async () => {
  const { fetchFn, state } = _fakeApi();
  await postsWithAuthors(fetchFn);
  expect(state.peak).toBe(2);
});

test("each post gets its author's name, in post order", async () => {
  const rows = await postsWithAuthors(_fakeApi().fetchFn);
  expect(rows.slice(0, 2)).toEqual([
    { title: "first", author: "Leanne" },
    { title: "second", author: "Ervin" },
  ]);
});

test("a post by a user who is not in the list still appears, as unknown", async () => {
  const rows = await postsWithAuthors(_fakeApi().fetchFn);
  expect(rows[2]).toEqual({ title: "orphan", author: "unknown" });
});
