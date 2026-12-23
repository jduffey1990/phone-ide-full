// Versions 1..n, bad from firstBad on. Counts checks and refuses versions out of range.
function _versions(n: number, firstBad: number) {
  const counter = { checks: 0 };
  const isBad = (version: number) => {
    if (!Number.isInteger(version) || version < 1 || version > n) {
      throw new Error(
        `version ${version} does not exist: versions run from 1 to ${n}`,
      );
    }
    counter.checks += 1;
    return version >= firstBad;
  };
  return { isBad, counter };
}

const _find = (n: number, firstBad: number) =>
  firstBadVersion(n, _versions(n, firstBad).isBad);

test("the bug went in partway through", () => {
  expect(_find(5, 4)).toBe(4);
});

test("the only version is the bad one", () => {
  expect(_find(1, 1)).toBe(1);
});

test("every version is bad: the answer is 1", () => {
  expect(_find(10, 1)).toBe(1);
});

test("only the last version is bad", () => {
  expect(_find(10, 10)).toBe(10);
});

test("a bad midpoint can itself be the answer", () => {
  expect(_find(3, 2)).toBe(2);
});

test("two versions, the second one bad", () => {
  expect(_find(2, 2)).toBe(2);
});

test("a million versions take no more than 25 checks", () => {
  const { isBad, counter } = _versions(1_000_000, 123_456);
  const found = firstBadVersion(1_000_000, isBad);
  expect([found, counter.checks <= 25]).toEqual([123_456, true]);
});
