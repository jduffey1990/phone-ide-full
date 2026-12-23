// A fake fetch that answers with `payload` as a JSON body and records the URLs it is given.
function _opener(payload: unknown) {
  const urls: string[] = [];
  const response = new Response(JSON.stringify(payload), { status: 200 });
  const fetchFn = async (url: string) => {
    urls.push(url);
    return response;
  };
  return { fetchFn, urls, response };
}

test("a JSON object comes back as a mapping", async () => {
  expect(await getJson("http://x", _opener({ id: 1, name: "ada" }).fetchFn)).toEqual({ id: 1, name: "ada" });
});

test("a JSON array comes back as a list", async () => {
  expect(await getJson("http://x", _opener([1, 2, 3]).fetchFn)).toEqual([1, 2, 3]);
});

test("non-ASCII text in the body survives", async () => {
  expect(await getJson("http://x", _opener({ name: "zo\u00eb" }).fetchFn)).toEqual({ name: "zo\u00eb" });
});

test("the URL is passed to the injected function, once", async () => {
  const { fetchFn, urls } = _opener({ ok: true });
  await getJson("http://example.com/data", fetchFn);
  expect(urls).toEqual(["http://example.com/data"]);
});

test("the response is finished with by the time the function returns", async () => {
  const { fetchFn, response } = _opener({ ok: true });
  await getJson("http://x", fetchFn);
  expect(response.bodyUsed).toBe(true);
});
