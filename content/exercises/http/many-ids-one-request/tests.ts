const _idsIn = (url: string) => new URL(url).searchParams.getAll("id");

// A fake server that, like the real one, filters posts by every id parameter it receives.
function _server() {
  const posts = [1, 2, 3, 4].map((id) => ({ id, title: `post ${id}` }));
  const urls: string[] = [];
  const fetchFn = async (url: string) => {
    urls.push(url);
    const wanted = _idsIn(url);
    return new Response(JSON.stringify(posts.filter((p) => wanted.includes(String(p.id)))), { status: 200 });
  };
  return { fetchFn, urls };
}

test("one request with one id parameter per id, in order", async () => {
  const { fetchFn, urls } = _server();
  await postsByIds([3, 1], fetchFn);
  expect(urls).toHaveLength(1);
  expect(_idsIn(urls[0])).toEqual(["3", "1"]);
});

test("the matching posts come back", async () => {
  const { fetchFn } = _server();
  const posts = await postsByIds([3, 1], fetchFn);
  expect(posts.map((p) => p.id).sort()).toEqual([1, 3]);
});

test("no ids means no request", async () => {
  const { fetchFn, urls } = _server();
  expect(await postsByIds([], fetchFn)).toEqual([]);
  expect(urls).toEqual([]);
});
