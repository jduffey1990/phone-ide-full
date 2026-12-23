test("five edges that form one binary tree", () => {
  expect(
    treeConstructor(["(1,2)", "(2,4)", "(5,7)", "(7,2)", "(9,5)"]),
  ).toEqual(true);
});

test("a parent with three children is not binary", () => {
  expect(treeConstructor(["(1,2)", "(3,2)", "(2,12)", "(5,2)"])).toEqual(false);
});

test("a child listed under two parents is not a tree", () => {
  expect(treeConstructor(["(1,2)", "(1,3)"])).toEqual(false);
});

test("two separate trees are not one tree", () => {
  expect(treeConstructor(["(1,2)", "(3,4)"])).toEqual(false);
});

test("a single edge is a tree", () => {
  expect(treeConstructor(["(1,2)"])).toEqual(true);
});

test("two children under one parent is allowed", () => {
  expect(treeConstructor(["(1,2)", "(3,2)"])).toEqual(true);
});

test("two parents fail even when there is a single root", () => {
  expect(treeConstructor(["(1,2)", "(1,3)", "(2,3)"])).toEqual(false);
});

test("labels can have more than one digit", () => {
  expect(treeConstructor(["(12,3)", "(1,12)", "(2,12)"])).toEqual(true);
});

test("the same edge listed twice gives that child two parents", () => {
  expect(treeConstructor(["(1,2)", "(1,2)"])).toEqual(false);
});
