test("the effect runs once right away", () => {
  const count = ref(1)
  const seen = []
  effect(() => seen.push(count.value))
  expect(seen).toEqual([1])
})

test("setting a ref it read runs it again", () => {
  const count = ref(1)
  const seen = []
  effect(() => seen.push(count.value))
  count.value = 2
  count.value = 3
  expect(seen).toEqual([1, 2, 3])
})

test("a ref it never read does not run it", () => {
  const a = ref(1)
  const b = ref(1)
  let runs = 0
  effect(() => {
    runs++
    a.value
  })
  b.value = 2
  expect(runs).toBe(1)
})

test("reading the same ref twice still means one rerun per change", () => {
  const n = ref(1)
  let runs = 0
  effect(() => {
    runs++
    n.value + n.value
  })
  n.value = 2
  expect(runs).toBe(2)
})

test("a read after the effect finished does not subscribe it", () => {
  const a = ref(1)
  const b = ref(1)
  let runs = 0
  effect(() => {
    runs++
    a.value
  })
  b.value
  b.value = 2
  expect(runs).toBe(1)
})

test("two effects each rerun only for their own ref", () => {
  const a = ref("a")
  const b = ref("b")
  const seen = []
  effect(() => seen.push(a.value))
  effect(() => seen.push(b.value))
  b.value = "b2"
  expect(seen).toEqual(["a", "b", "b2"])
})
