test("gaps around unsorted, overlapping meetings", () => {
  expect(freeSlots([[600, 660], [540, 570], [630, 700]], 540, 720)).toEqual([[570, 600], [700, 720]]);
});

test("a meeting inside a longer one does not open a gap", () => {
  expect(freeSlots([[540, 700], [560, 580]], 540, 720)).toEqual([[700, 720]]);
});

test("back-to-back meetings leave no empty gap between them", () => {
  expect(freeSlots([[540, 600], [600, 660]], 540, 720)).toEqual([[660, 720]]);
});

test("no meetings: the whole day is free", () => {
  expect(freeSlots([], 540, 720)).toEqual([[540, 720]]);
});

test("meetings that run past either end of the day are clipped", () => {
  expect(freeSlots([[480, 560], [700, 800]], 540, 720)).toEqual([[560, 700]]);
});

test("a meeting that ended before the day began changes nothing", () => {
  expect(freeSlots([[400, 500], [600, 630]], 540, 720)).toEqual([[540, 600], [630, 720]]);
});

test("a meeting that starts after the day ended changes nothing", () => {
  expect(freeSlots([[600, 630], [800, 900]], 540, 720)).toEqual([[540, 600], [630, 720]]);
});

test("a day covered end to end has no free slots", () => {
  expect(freeSlots([[500, 650], [650, 720]], 540, 720)).toEqual([]);
});

test("the input is not reordered", () => {
  const busy: [number, number][] = [[600, 660], [540, 570]];
  freeSlots(busy, 540, 720);
  expect(busy).toEqual([[600, 660], [540, 570]]);
});
