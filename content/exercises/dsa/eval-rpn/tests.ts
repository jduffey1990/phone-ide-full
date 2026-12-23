test("two operands, then their operator", () => {
  expect(evalRpn(["2", "1", "+"])).toBe(3);
});

test("a result becomes an operand of the next operator", () => {
  expect(evalRpn(["2", "1", "+", "3", "*"])).toBe(9);
});

test("subtraction: the earlier value is the left side", () => {
  expect(evalRpn(["5", "3", "-"])).toBe(2);
});

test("division: the earlier value is the left side", () => {
  expect(evalRpn(["8", "2", "/"])).toBe(4);
});

test("division drops the fraction: 13 / 5 is 2", () => {
  expect(evalRpn(["4", "13", "5", "/", "+"])).toBe(6);
});

test("a negative quotient rounds toward zero: 7 / -2 is -3", () => {
  expect(evalRpn(["7", "-2", "/"])).toBe(-3);
});

test("a token like -4 is a number, not a minus sign", () => {
  expect(evalRpn(["3", "-4", "+"])).toBe(-1);
});

test("a single number is its own value", () => {
  expect(evalRpn(["42"])).toBe(42);
});

test("a long expression using every operator", () => {
  const tokens = [
    "10",
    "6",
    "9",
    "3",
    "+",
    "-11",
    "*",
    "/",
    "*",
    "17",
    "+",
    "5",
    "+",
  ];
  expect(evalRpn(tokens)).toBe(22);
});
