// Run against a fake that answers with each status in turn, with delays 1, 2, 3.
// Returns [final status, final body, number of calls, waits].
async function _attempt(...statuses: number[]) {
  let calls = 0;
  const waits: number[] = [];
  const fetchFn = async () => {
    calls++;
    return new Response(JSON.stringify(`try ${calls}`), { status: statuses[calls - 1] });
  };
  const sleep = async (delay: number) => {
    waits.push(delay);
  };
  const res = await getWithRetry("/x", fetchFn, sleep, [1, 2, 3]);
  return [res.status, await res.json(), calls, waits];
}

test("a 200 is returned at once", async () => {
  expect(await _attempt(200)).toEqual([200, "try 1", 1, []]);
});

test("503, 503, then 200: two retries, each after its own delay", async () => {
  expect(await _attempt(503, 503, 200)).toEqual([200, "try 3", 3, [1, 2]]);
});

test("429 Too Many Requests is retried", async () => {
  expect(await _attempt(429, 200)).toEqual([200, "try 2", 2, [1]]);
});

test("a 404 comes back at once", async () => {
  expect(await _attempt(404, 200)).toEqual([404, "try 1", 1, []]);
});

test("400 and 409 come back at once", async () => {
  expect(await _attempt(400, 200)).toEqual([400, "try 1", 1, []]);
  expect(await _attempt(409, 200)).toEqual([409, "try 1", 1, []]);
});

test("when the delays run out, the last failure is returned with no extra wait", async () => {
  expect(await _attempt(500, 502, 503, 504, 200)).toEqual([504, "try 4", 4, [1, 2, 3]]);
});
