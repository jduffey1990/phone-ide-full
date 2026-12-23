test("results line up with the input even when later URLs finish first", async () => {
  const getStatus = async (url: string) => {
    const n = Number(url.slice(-1));
    for (let i = 0; i < 3 - n; i++) await null;
    return 200 + n;
  };
  expect(await fetchAll(["u1", "u2", "u3"], getStatus)).toEqual([
    ["u1", 201],
    ["u2", 202],
    ["u3", 203],
  ]);
});

test("every request is started before the first one completes", async () => {
  const events: string[] = [];
  const getStatus = async () => {
    events.push("start");
    await null;
    events.push("end");
    return 200;
  };
  await fetchAll(["a", "b", "c"], getStatus);
  expect(events.slice(0, 3)).toEqual(["start", "start", "start"]);
});

test("a request that fails becomes null and the others still return", async () => {
  const getStatus = async (url: string) => {
    await null;
    if (url === "bad") throw new Error("boom");
    return 200;
  };
  expect(await fetchAll(["ok", "bad", "ok2"], getStatus)).toEqual([
    ["ok", 200],
    ["bad", null],
    ["ok2", 200],
  ]);
});

test("no URLs gives an empty list", async () => {
  expect(await fetchAll([], async () => 200)).toEqual([]);
});
