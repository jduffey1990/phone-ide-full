// A fake fetch that honors init.signal the way the real one does, and answers after some timer hops.
function _fake(hops = 0, error: unknown = null) {
  const seen: (AbortSignal | null | undefined)[] = [];
  const fetchFn = (url: string, init: RequestInit = {}) => {
    seen.push(init.signal);
    return new Promise<Response>((resolve, reject) => {
      init.signal?.addEventListener("abort", () =>
        reject(new DOMException("The operation was aborted.", "AbortError")),
      );
      const respond = () => (error ? reject(error) : resolve(new Response(JSON.stringify({ id: 1 }))));
      let left = hops;
      const hop = () => (left-- > 0 ? setTimeout(hop, 0) : respond());
      hop();
    });
  };
  return { seen, fetchFn };
}

const _nextTimer = () => new Promise((resolve) => setTimeout(resolve, 0));

async function _failureMessage(promise: Promise<unknown>) {
  try {
    await promise;
  } catch (err) {
    return err instanceof Error ? err.message : String(err);
  }
  return "no error";
}

test("a fast answer comes through", async () => {
  expect(await getWithTimeout("/x", _fake().fetchFn, 1000)).toEqual({ id: 1 });
});

test("a slow answer is reported as timed out", async () => {
  const message = await _failureMessage(getWithTimeout("/x", _fake(3).fetchFn, 0));
  expect(message).toContain("timed out");
});

test("giving up cancels the request instead of leaving it running", async () => {
  const { seen, fetchFn } = _fake(3);
  await _failureMessage(getWithTimeout("/x", fetchFn, 0));
  expect(seen[0]?.aborted).toBe(true);
});

test("other failures come through unchanged", async () => {
  const { fetchFn } = _fake(0, new TypeError("network down"));
  expect(await _failureMessage(getWithTimeout("/x", fetchFn, 1000))).toBe("network down");
});

test("a failure that only looks like ours keeps its own message", async () => {
  const { fetchFn } = _fake(0, new DOMException("gave up upstream", "AbortError"));
  expect(await _failureMessage(getWithTimeout("/x", fetchFn, 1000))).toBe("gave up upstream");
});

test("nothing fires after a fast answer", async () => {
  const { seen, fetchFn } = _fake();
  await getWithTimeout("/x", fetchFn, 0);
  await _nextTimer();
  expect(seen[0]?.aborted).toBe(false);
});
