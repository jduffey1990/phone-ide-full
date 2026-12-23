function _filled(values: number[]): MinStack {
  const stack = new MinStack();
  for (const value of values) stack.push(value);
  return stack;
}

test("the minimum follows each smaller value pushed", () => {
  const stack = _filled([5, 3, 1]);
  expect(stack.getMin()).toBe(1);
});

test("pushing a larger value leaves the minimum alone", () => {
  const stack = _filled([2, 9]);
  expect(stack.getMin()).toBe(2);
});

test("top is the last value pushed, not the minimum", () => {
  const stack = _filled([-2, 0]);
  expect(stack.top()).toBe(0);
});

test("popping the minimum brings back the one before it", () => {
  const stack = _filled([-2, 0, -3]);
  stack.pop();
  expect(stack.getMin()).toBe(-2);
});

test("pop uncovers the value underneath", () => {
  const stack = _filled([-2, 0, -3]);
  stack.pop();
  expect(stack.top()).toBe(0);
});

test("a minimum pushed twice survives one pop", () => {
  const stack = _filled([5, 3, 3]);
  stack.pop();
  expect(stack.getMin()).toBe(3);
});

test("a minimum pushed twice is gone after two pops", () => {
  const stack = _filled([5, 3, 3]);
  stack.pop();
  stack.pop();
  expect(stack.getMin()).toBe(5);
});

test("an emptied stack forgets its old minimum", () => {
  const stack = _filled([1]);
  stack.pop();
  stack.push(7);
  expect(stack.getMin()).toBe(7);
});

test("two stacks do not share their values", () => {
  const first = _filled([1]);
  const second = _filled([4]);
  expect([first.getMin(), second.getMin()]).toEqual([1, 4]);
});
