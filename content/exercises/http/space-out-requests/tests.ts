// A clock you move by hand, and a sleep that records how long each caller asked to wait.
// Times here are milliseconds; waits() reports them in seconds.
function _fakeTime() {
  const t = {
    now: 0,
    asked: [] as number[],
    clock: () => t.now,
    sleep: async (ms: number) => {
      t.asked.push(ms);
      await null;
    },
    waits: () =>
      t.asked
        .filter((ms) => ms > 0)
        .map((ms) => Math.round(ms) / 1000)
        .sort((a, b) => a - b),
  };
  return t;
}

test("the first caller does not wait", async () => {
  const t = _fakeTime();
  await new Spacer(2, t.clock, t.sleep).wait();
  expect(t.waits()).toEqual([]);
});

test("three callers at once get slots 0, 0.5 and 1.0 seconds apart", async () => {
  const t = _fakeTime();
  const spacer = new Spacer(2, t.clock, t.sleep);
  await Promise.all([spacer.wait(), spacer.wait(), spacer.wait()]);
  expect(t.waits()).toEqual([0.5, 1]);
});

test("a caller 0.2 seconds after the last slot waits only the remaining 0.3", async () => {
  const t = _fakeTime();
  const spacer = new Spacer(2, t.clock, t.sleep);
  await spacer.wait();
  t.now = 200;
  await spacer.wait();
  expect(t.waits()).toEqual([0.3]);
});

test("after a quiet spell longer than the interval, the next caller goes at once", async () => {
  const t = _fakeTime();
  const spacer = new Spacer(2, t.clock, t.sleep);
  await spacer.wait();
  t.now = 5000;
  await spacer.wait();
  expect(t.waits()).toEqual([]);
});

test("quiet time is not saved up: the caller after that still waits a full interval", async () => {
  const t = _fakeTime();
  const spacer = new Spacer(2, t.clock, t.sleep);
  await spacer.wait();
  t.now = 5000;
  await spacer.wait();
  await spacer.wait();
  expect(t.waits()).toEqual([0.5]);
});
