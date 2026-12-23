// A fake fetch: statuses maps id to an error status; ids in crash throw TypeError. Tracks the peak in flight.
function _fakeApi(statuses: Record<number, number> = {}, crash: number[] = []) {
  const state = { inFlight: 0, peak: 0 };
  const fetchFn = async (url: string) => {
    const userId = Number(url.split("/").pop());
    state.inFlight++;
    state.peak = Math.max(state.peak, state.inFlight);
    await null;
    state.inFlight--;
    if (crash.includes(userId)) throw new TypeError("a bug in the code");
    if (userId in statuses) return new Response("{}", { status: statuses[userId] });
    return new Response(JSON.stringify({ id: userId }));
  };
  return { fetchFn, state };
}

test("every user that exists is returned by id", async () => {
  const { fetchFn } = _fakeApi();
  const [users, failed] = await fetchUsers([1, 2], fetchFn);
  expect(users).toEqual({ 1: { id: 1 }, 2: { id: 2 } });
  expect(failed).toEqual({});
});

test("error statuses are listed by id, and the rest still come back", async () => {
  const { fetchFn } = _fakeApi({ 2: 404, 3: 503 });
  const [users, failed] = await fetchUsers([1, 2, 3, 4], fetchFn);
  expect(Object.keys(users)).toEqual(["1", "4"]);
  expect(failed).toEqual({ 2: 404, 3: 503 });
});

test("a failure that is not an HTTP status is not hidden as a failed item", async () => {
  const { fetchFn } = _fakeApi({}, [2]);
  await expect(fetchUsers([1, 2, 3], fetchFn)).rejects.toThrow(TypeError);
});

test("exactly `limit` requests are in flight at the peak", async () => {
  const { fetchFn, state } = _fakeApi();
  const ids = Array.from({ length: 12 }, (_, i) => i + 1);
  await fetchUsers(ids, fetchFn, 4);
  expect(state.peak).toBe(4);
});
