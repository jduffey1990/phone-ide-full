test("missing connections are listed by first node, then second", () => {
  expect(transitivityRelations(["(1,1,1)", "(1,0,0)", "(0,1,0)"])).toBe(
    "(1,2)-(2,0)",
  );
});

test("a matrix that already has every shortcut is transitive", () => {
  expect(transitivityRelations(["(1,1,1)", "(0,1,1)", "(0,0,1)"])).toBe(
    "transitive",
  );
});

test("a three-hop chain needs its end-to-end connection, not only the two-hop ones", () => {
  const rows = ["(0,1,0,0)", "(0,0,1,0)", "(0,0,0,1)", "(0,0,0,0)"];
  expect(transitivityRelations(rows)).toBe("(0,2)-(0,3)-(1,3)");
});

test("self connections in the input change nothing", () => {
  const rows = ["(0,1,0,0)", "(0,0,1,0)", "(0,0,1,1)", "(0,0,0,1)"];
  expect(transitivityRelations(rows)).toBe("(0,2)-(0,3)-(1,3)");
});

test("a chain 0 to 2 to 1 to 3 is closed even though its middle nodes are out of order", () => {
  const rows = ["(0,0,1,0)", "(0,0,0,1)", "(0,1,0,0)", "(0,0,0,0)"];
  expect(transitivityRelations(rows)).toBe("(0,1)-(0,3)-(2,3)");
});

test("a chain from high numbers to low is closed in its own direction", () => {
  const rows = ["(0,0,0,0)", "(1,0,0,0)", "(0,1,0,0)", "(0,0,1,0)"];
  expect(transitivityRelations(rows)).toBe("(2,0)-(3,0)-(3,1)");
});

test("a five-node chain needs all six shortcuts", () => {
  const rows = [
    "(0,1,0,0,0)",
    "(0,0,1,0,0)",
    "(0,0,0,1,0)",
    "(0,0,0,0,1)",
    "(0,0,0,0,0)",
  ];
  expect(transitivityRelations(rows)).toBe(
    "(0,2)-(0,3)-(0,4)-(1,3)-(1,4)-(2,4)",
  );
});

test("two connections that share no node are transitive", () => {
  const rows = ["(0,1,0,0)", "(0,0,0,0)", "(0,0,1,1)", "(0,0,0,1)"];
  expect(transitivityRelations(rows)).toBe("transitive");
});

test("only the chain with a gap is reported, not the separate connection", () => {
  const rows = [
    "(0,1,0,0,0)",
    "(0,0,1,0,0)",
    "(0,0,0,0,0)",
    "(0,0,0,0,1)",
    "(0,0,0,0,0)",
  ];
  expect(transitivityRelations(rows)).toBe("(0,2)");
});

test("a cycle needs every reverse connection, and no node to itself", () => {
  expect(transitivityRelations(["(0,1,0)", "(0,0,1)", "(1,0,0)"])).toBe(
    "(0,2)-(1,0)-(2,1)",
  );
});

test("a five-node cycle needs every pair it does not already have", () => {
  const rows = [
    "(0,1,0,0,0)",
    "(0,0,1,0,0)",
    "(0,0,0,1,0)",
    "(0,0,0,0,1)",
    "(1,0,0,0,0)",
  ];
  const expected =
    "(0,2)-(0,3)-(0,4)-(1,0)-(1,3)-(1,4)-(2,0)-(2,1)-(2,4)-(3,0)-(3,1)-(3,2)-(4,1)-(4,2)-(4,3)";
  expect(transitivityRelations(rows)).toBe(expected);
});

test("a two-way pair is transitive, because a node to itself is ignored", () => {
  expect(transitivityRelations(["(0,1)", "(1,0)"])).toBe("transitive");
});

test("a single connection is transitive", () => {
  expect(transitivityRelations(["(0,1)", "(0,0)"])).toBe("transitive");
});

test("no connections at all is transitive", () => {
  expect(transitivityRelations(["(0,0,0)", "(0,0,0)", "(0,0,0)"])).toBe(
    "transitive",
  );
});

test("a fully connected matrix is transitive", () => {
  const rows = [
    "(1,1,1,1,1)",
    "(1,1,1,1,1)",
    "(1,1,1,1,1)",
    "(1,1,1,1,1)",
    "(1,1,1,1,1)",
  ];
  expect(transitivityRelations(rows)).toBe("transitive");
});
