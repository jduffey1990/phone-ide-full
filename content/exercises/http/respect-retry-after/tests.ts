function _response(status: number, headers: Record<string, string> = {}) {
  return new Response(null, { status, headers });
}

test("Retry-After seconds win over the backoff", () => {
  expect(waitBeforeRetry(_response(429, { "Retry-After": "7" }), 0)).toBe(7);
});

test("header names match in any letter case", () => {
  expect(waitBeforeRetry(_response(429, { "retry-after": "4" }), 0)).toBe(4);
  expect(waitBeforeRetry(_response(429, { "RETRY-AFTER": "4" }), 0)).toBe(4);
});

test("with no header, the wait doubles per attempt", () => {
  const waits = [0, 1, 2, 3].map((n) => waitBeforeRetry(_response(503), n));
  expect(waits).toEqual([0.5, 1, 2, 4]);
});

test("an HTTP date is treated as missing", () => {
  const res = _response(503, { "Retry-After": "Wed, 21 Oct 2015 07:28:00 GMT" });
  expect(waitBeforeRetry(res, 1)).toBe(1);
});

test("a Retry-After longer than cap waits only cap", () => {
  expect(waitBeforeRetry(_response(429, { "Retry-After": "3600" }), 0)).toBe(30);
});

test("the backoff stops growing at cap", () => {
  expect(waitBeforeRetry(_response(503), 10)).toBe(30);
});

test("Retry-After: 0 means retry now", () => {
  expect(waitBeforeRetry(_response(429, { "Retry-After": "0" }), 2)).toBe(0);
});
