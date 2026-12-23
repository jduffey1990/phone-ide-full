test("spread gives the songs in order", () => {
  expect([...new Playlist(["a", "b", "c"])]).toEqual(["a", "b", "c"])
})

test("for...of works", () => {
  const seen: string[] = []
  for (const song of new Playlist(["x", "y"])) seen.push(song)
  expect(seen).toEqual(["x", "y"])
})

test("every loop starts from the beginning", () => {
  const p = new Playlist(["a", "b"])
  expect([...p]).toEqual(["a", "b"])
  expect(Array.from(p)).toEqual(["a", "b"])
})

test("a loop inside a loop over the same playlist sees every pair", () => {
  const p = new Playlist(["a", "b"])
  const pairs: string[] = []
  for (const x of p) for (const y of p) pairs.push(x + y)
  expect(pairs).toEqual(["aa", "ab", "ba", "bb"])
})

test("changing the spread copy does not change the playlist", () => {
  const p = new Playlist(["a"])
  const copy = [...p]
  copy.push("z")
  expect([...p]).toEqual(["a"])
})
