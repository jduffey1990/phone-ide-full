// A fake service: `up` decides whether calls work. Counts calls.
function _service() {
  const service = {
    up: true,
    calls: 0,
    fn: async () => {
      service.calls++;
      if (!service.up) throw new Error("down");
      return "ok";
    },
  };
  return service;
}

// "ok", "open" for the circuit-open error, or the message of any other error.
async function _outcome(breaker: Breaker, fn: () => Promise<string>) {
  try {
    return await breaker.call(fn);
  } catch (err) {
    if (err instanceof CircuitOpen) return "open";
    return err instanceof Error ? err.message : String(err);
  }
}

// A breaker that has just opened at time 0 against a service that is down.
async function _tripped(threshold = 2, cooldown = 10) {
  const service = _service();
  const clock = { now: 0 };
  service.up = false;
  const breaker = new Breaker(threshold, cooldown, () => clock.now);
  for (let i = 0; i < threshold; i++) await _outcome(breaker, service.fn);
  return { breaker, service, clock };
}

test("while closed, results and errors pass through unchanged", async () => {
  const service = _service();
  const breaker = new Breaker(3, 10, () => 0);
  expect(await _outcome(breaker, service.fn)).toBe("ok");
  service.up = false;
  expect(await _outcome(breaker, service.fn)).toBe("down");
});

test("after threshold failures in a row, calls fail fast without reaching the service", async () => {
  const { breaker, service } = await _tripped(3);
  expect(await _outcome(breaker, service.fn)).toBe("open");
  expect(service.calls).toBe(3);
});

test("failures that are not in a row do not open it", async () => {
  const service = _service();
  const breaker = new Breaker(2, 10, () => 0);
  service.up = false;
  await _outcome(breaker, service.fn);
  service.up = true;
  await _outcome(breaker, service.fn);
  service.up = false;
  expect(await _outcome(breaker, service.fn)).toBe("down");
  expect(service.calls).toBe(3);
});

test("just short of the cooldown the breaker is still open", async () => {
  const { breaker, service, clock } = await _tripped();
  clock.now = 9.9;
  expect(await _outcome(breaker, service.fn)).toBe("open");
});

test("at the cooldown one trial call goes through, and a success closes the breaker", async () => {
  const { breaker, service, clock } = await _tripped();
  clock.now = 10;
  service.up = true;
  expect(await _outcome(breaker, service.fn)).toBe("ok");
  service.up = false;
  expect(await _outcome(breaker, service.fn)).toBe("down");
  expect(service.calls).toBe(4);
});

test("a failed trial reopens for another full cooldown", async () => {
  const { breaker, service, clock } = await _tripped();
  clock.now = 10;
  expect(await _outcome(breaker, service.fn)).toBe("down");
  clock.now = 19;
  expect(await _outcome(breaker, service.fn)).toBe("open");
  expect(service.calls).toBe(3);
});
