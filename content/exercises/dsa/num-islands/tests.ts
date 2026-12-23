// Strings like "110" to a grid of one-character cells.
const _gridOf = (...rows: string[]) => rows.map((row) => [...row]);

test("a block, a single cell and a pair are three islands", () => {
  expect(numIslands(_gridOf("11000", "11000", "00100", "00011"))).toBe(3);
});

test("land that bends around water is still one island", () => {
  expect(numIslands(_gridOf("11110", "11010", "11000", "00000"))).toBe(1);
});

test("cells touching only at a corner are separate islands", () => {
  expect(numIslands(_gridOf("10", "01"))).toBe(2);
});

test("a checkerboard has one island per land cell", () => {
  expect(numIslands(_gridOf("101", "010", "101"))).toBe(5);
});

test("a grid of water has no islands", () => {
  expect(numIslands(_gridOf("00", "00"))).toBe(0);
});

test("an empty grid has no islands", () => {
  expect(numIslands([])).toBe(0);
});

test("a single land cell is one island", () => {
  expect(numIslands(_gridOf("1"))).toBe(1);
});

test("land in one row is split by each water cell", () => {
  expect(numIslands(_gridOf("10101"))).toBe(3);
});

test("two bars joined by one cell are a single island", () => {
  expect(numIslands(_gridOf("111", "010", "111"))).toBe(1);
});

test("an island inside a ring of land is counted separately", () => {
  const grid = _gridOf("11111", "10001", "10101", "10001", "11111");
  expect(numIslands(grid)).toBe(2);
});

test("two islands that hook around each other without touching stay two", () => {
  expect(numIslands(_gridOf("1011", "1001", "1101"))).toBe(2);
});

test("a 200 by 200 grid of land is one island", () => {
  const grid = Array.from({ length: 200 }, () => new Array(200).fill("1"));
  expect(numIslands(grid)).toBe(1);
});
