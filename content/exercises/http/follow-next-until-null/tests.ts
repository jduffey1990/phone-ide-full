// A fake API serving the given { url: page } map. Records the URLs asked for.
function _fakeApi(pages: Record<string, unknown>) {
  const asked: string[] = [];
  const fetchFn = async (url: string) => {
    asked.push(url);
    if (!(url in pages)) throw new Error(`unexpected URL ${url}`);
    return new Response(JSON.stringify(pages[url]), { status: 200 });
  };
  return { fetchFn, asked };
}

function _page(names: string[], nextUrl: string | null) {
  return { count: 99, next: nextUrl, results: names.map((name) => ({ name, url: "x" })) };
}

test("follows next links until null", async () => {
  const { fetchFn, asked } = _fakeApi({
    "https://p.test/a": _page(["ada", "bo"], "https://p.test/b"),
    "https://p.test/b": _page(["cy"], null),
  });
  expect(await allNames("https://p.test/a", fetchFn)).toEqual(["ada", "bo", "cy"]);
  expect(asked).toEqual(["https://p.test/a", "https://p.test/b"]);
});

test("uses the next URL exactly as the server sent it, opaque token and all", async () => {
  const { fetchFn } = _fakeApi({
    "https://p.test/start": _page(["a"], "https://p.test/start?cursor=Zx9_q"),
    "https://p.test/start?cursor=Zx9_q": _page(["b"], null),
  });
  expect(await allNames("https://p.test/start", fetchFn)).toEqual(["a", "b"]);
});

test("an empty page that still has a next link is not the end", async () => {
  const { fetchFn } = _fakeApi({
    "https://p.test/1": _page(["a"], "https://p.test/2"),
    "https://p.test/2": _page([], "https://p.test/3"),
    "https://p.test/3": _page(["c"], null),
  });
  expect(await allNames("https://p.test/1", fetchFn)).toEqual(["a", "c"]);
});

test("one page with next null is one request", async () => {
  const { fetchFn, asked } = _fakeApi({ "https://p.test/1": _page(["a"], null) });
  expect(await allNames("https://p.test/1", fetchFn)).toEqual(["a"]);
  expect(asked).toHaveLength(1);
});
