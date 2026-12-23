const _lessNum = (a: number, b: number) => a < b;

function _filled<T>(values: T[], less: (a: T, b: T) => boolean): MinHeap<T> {
  const heap = new MinHeap<T>(less);
  for (const value of values) heap.push(value);
  return heap;
}

function _drain<T>(heap: MinHeap<T>): (T | undefined)[] {
  const out: (T | undefined)[] = [];
  while (heap.size > 0) out.push(heap.pop());
  return out;
}

test("pops come out smallest first", () => {
  expect(_drain(_filled([5, 3, 8, 1], _lessNum))).toEqual([1, 3, 5, 8]);
});

test("the new root sinks toward its smaller child", () => {
  expect(_drain(_filled([1, 5, 2, 9], _lessNum))).toEqual([1, 2, 5, 9]);
});

test("eleven items with a repeat come out sorted", () => {
  const heap = _filled([9, 4, 7, 1, 8, 2, 6, 3, 5, 0, 4], _lessNum);
  expect(_drain(heap)).toEqual([0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 9]);
});

test("pops and pushes can interleave", () => {
  const heap = _filled([6, 2, 9], _lessNum);
  const first = heap.pop();
  heap.push(1);
  heap.push(7);
  expect([first, ..._drain(heap)]).toEqual([2, 1, 6, 7, 9]);
});

test("popping the only item empties the heap", () => {
  const heap = _filled([42], _lessNum);
  expect([heap.pop(), heap.size, heap.pop()]).toEqual([42, 0, undefined]);
});

test("popping an empty heap returns nothing and keeps it empty", () => {
  const heap = _filled([], _lessNum);
  expect([heap.pop(), heap.size]).toEqual([undefined, 0]);
});

test("the comparison decides the order: highest priority first", () => {
  const tasks: [string, number][] = [
    ["low", 1],
    ["urgent", 9],
    ["mid", 5],
    ["high", 7],
  ];
  const heap = _filled(tasks, (a, b) => a[1] > b[1]);
  expect(_drain(heap).map((task) => task && task[0])).toEqual([
    "urgent",
    "high",
    "mid",
    "low",
  ]);
});
