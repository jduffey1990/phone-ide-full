const _sample = () => [
  { date: "2022-02-04", timestamp: "2022-02-04T06:00:00:000Z", value: 10 },
  { date: "2022-02-06", timestamp: "2022-02-06T06:00:00:000Z", value: 7 },
  { date: "2022-02-28", timestamp: "2022-02-28T06:00:00:000Z", value: 3 },
];

const _fill = (data: any[], start = "2022-02-04", end = "2022-02-28") => {
  const result = fillMissingDates(structuredClone(data), start, end);
  if (!Array.isArray(result)) throw new Error("expected a list of records");
  return result;
};

const _dates = (records: any[]) => records.map((record) => record.date);

const _february = Array.from(
  { length: 25 },
  (_, i) => `2022-02-${String(i + 4).padStart(2, "0")}`,
);

test("every day in the range appears exactly once", () => {
  expect(_dates(_fill(_sample())).sort()).toEqual(_february);
});

test("a missing day gets value 0 and the 05:00 timestamp", () => {
  const found = _fill(_sample()).find((record) => record.date === "2022-02-05");
  expect(found).toEqual({
    date: "2022-02-05",
    timestamp: "2022-02-05T05:00:00:000Z",
    value: 0,
  });
});

test("a day that already has a record keeps it unchanged", () => {
  const found = _fill(_sample()).find((record) => record.date === "2022-02-06");
  expect(found).toEqual({
    date: "2022-02-06",
    timestamp: "2022-02-06T06:00:00:000Z",
    value: 7,
  });
});

test("records that arrive out of order come back earliest first", () => {
  const [a, b, c] = _sample();
  const result = _fill([c, a, b], "2022-02-04", "2022-02-28");
  expect(_dates(result)).toEqual(_february);
});

test("the list passed in is left as it was", () => {
  const data = _sample();
  fillMissingDates(data, "2022-02-04", "2022-02-28");
  expect(data).toEqual(_sample());
});

test("a range with no gaps comes back with nothing added", () => {
  const full = [
    { date: "2022-02-04", timestamp: "2022-02-04T06:00:00:000Z", value: 1 },
    { date: "2022-02-05", timestamp: "2022-02-05T06:00:00:000Z", value: 2 },
    { date: "2022-02-06", timestamp: "2022-02-06T06:00:00:000Z", value: 3 },
  ];
  expect(_fill(full, "2022-02-04", "2022-02-06")).toEqual(full);
});

test("with no records at all, every day in the range is filled", () => {
  expect(_fill([], "2022-02-04", "2022-02-06")).toEqual([
    { date: "2022-02-04", timestamp: "2022-02-04T05:00:00:000Z", value: 0 },
    { date: "2022-02-05", timestamp: "2022-02-05T05:00:00:000Z", value: 0 },
    { date: "2022-02-06", timestamp: "2022-02-06T05:00:00:000Z", value: 0 },
  ]);
});

test("a range of one day includes that day", () => {
  expect(_dates(_fill([], "2022-02-10", "2022-02-10"))).toEqual(["2022-02-10"]);
});

test("the walk rolls from 28 February into March", () => {
  expect(_dates(_fill([], "2022-02-27", "2022-03-02"))).toEqual([
    "2022-02-27",
    "2022-02-28",
    "2022-03-01",
    "2022-03-02",
  ]);
});

test("a leap year has a 29 February", () => {
  expect(_dates(_fill([], "2024-02-28", "2024-03-01"))).toEqual([
    "2024-02-28",
    "2024-02-29",
    "2024-03-01",
  ]);
});

test("the walk rolls from 31 December into the next year", () => {
  expect(_dates(_fill([], "2022-12-31", "2023-01-01"))).toEqual([
    "2022-12-31",
    "2023-01-01",
  ]);
});

test("a whole year of days with one record in the middle", () => {
  const data = [
    { date: "2023-07-01", timestamp: "2023-07-01T06:00:00:000Z", value: 5 },
  ];
  const result = _fill(data, "2023-01-01", "2023-12-31");
  expect([result.length, result[181]]).toEqual([365, data[0]]);
});
