// A fake /comments endpoint with `total` comments. Records the pages asked for.
function _fakeApi(total: number) {
  const pages: number[] = [];
  const fetchFn = async (url: string) => {
    const match = /^https:\/\/jsonplaceholder\.typicode\.com\/comments\?_page=(\d+)&_limit=(\d+)$/.exec(url);
    if (!match) throw new Error(`unexpected URL ${url}`);
    const page = Number(match[1]);
    const limit = Number(match[2]);
    pages.push(page);
    const start = (page - 1) * limit;
    const items = [];
    for (let i = start; i < Math.min(start + limit, total); i++) items.push({ id: i + 1, body: "" });
    return new Response(JSON.stringify(items), { status: 200 });
  };
  return { fetchFn, pages };
}

test("gets every comment, in order", async () => {
  const { fetchFn } = _fakeApi(25);
  const comments = await allComments(fetchFn, 10);
  expect(comments.map((c) => c.id)).toEqual(Array.from({ length: 25 }, (_, i) => i + 1));
});

test("25 comments at 10 per page is 3 requests, not 4", async () => {
  const { fetchFn, pages } = _fakeApi(25);
  await allComments(fetchFn, 10);
  expect(pages).toEqual([1, 2, 3]);
});

test("20 comments at 10 per page needs the empty third page to know it is done", async () => {
  const { fetchFn, pages } = _fakeApi(20);
  expect(await allComments(fetchFn, 10)).toHaveLength(20);
  expect(pages).toEqual([1, 2, 3]);
});

test("no comments is one request", async () => {
  const { fetchFn, pages } = _fakeApi(0);
  expect(await allComments(fetchFn, 10)).toEqual([]);
  expect(pages).toEqual([1]);
});
