// A fake list endpoint with `count` entries named p0, p1, ... Records offsets and the peak in flight.
function _fakeApi(count: number) {
  const state = { offsets: [] as number[], inFlight: 0, peak: 0 };
  const fetchFn = async (url: string) => {
    const match = /^https:\/\/api\.test\/entries\?limit=(\d+)&offset=(\d+)$/.exec(url);
    if (!match) throw new Error(`unexpected URL ${url}`);
    const limit = Number(match[1]);
    const offset = Number(match[2]);
    state.offsets.push(offset);
    state.inFlight++;
    state.peak = Math.max(state.peak, state.inFlight);
    // Later pages answer sooner, so order by arrival would be wrong.
    for (let i = 0; i < Math.max(1, 5 - offset / limit); i++) await null;
    state.inFlight--;
    const results = [];
    for (let i = offset; i < Math.min(offset + limit, count); i++) results.push({ name: `p${i}`, url: "x" });
    return new Response(JSON.stringify({ count, next: null, results }));
  };
  return { fetchFn, state };
}

const _range = (n: number) => Array.from({ length: n }, (_, i) => i);

test("every name, in order, even when later pages answer first", async () => {
  const { fetchFn } = _fakeApi(250);
  expect(await allNames(fetchFn, 100)).toEqual(_range(250).map((i) => `p${i}`));
});

test("the first page is fetched on its own, before any other", async () => {
  const { fetchFn, state } = _fakeApi(450);
  await allNames(fetchFn, 100);
  expect(state.offsets[0]).toBe(0);
});

test("after page one, the remaining pages are in flight together", async () => {
  const { fetchFn, state } = _fakeApi(450);
  await allNames(fetchFn, 100);
  expect(state.peak).toBe(4);
});

test("200 entries at 100 per page is 2 requests", async () => {
  const { fetchFn, state } = _fakeApi(200);
  await allNames(fetchFn, 100);
  expect([...state.offsets].sort((a, b) => a - b)).toEqual([0, 100]);
});

test("fewer entries than a page is a single request", async () => {
  const { fetchFn, state } = _fakeApi(30);
  expect(await allNames(fetchFn, 100)).toHaveLength(30);
  expect(state.offsets).toEqual([0]);
});
