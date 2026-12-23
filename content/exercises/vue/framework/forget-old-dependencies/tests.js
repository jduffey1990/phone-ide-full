function setup() {
  const showA = ref(true)
  const a = ref("a")
  const b = ref("b")
  const seen = []
  effect(() => seen.push(showA.value ? a.value : b.value))
  return { showA, a, b, seen }
}

test("after switching branches, the old branch no longer reruns it", () => {
  const { showA, a, seen } = setup()
  showA.value = false
  a.value = "a2"
  expect(seen).toEqual(["a", "b"])
})

test("the new branch does rerun it", () => {
  const { showA, b, seen } = setup()
  showA.value = false
  b.value = "b2"
  expect(seen).toEqual(["a", "b", "b2"])
})

test("switching back picks the first branch up again", () => {
  const { showA, a, b, seen } = setup()
  showA.value = false
  showA.value = true
  b.value = "b2"
  a.value = "a2"
  expect(seen).toEqual(["a", "b", "a", "a2"])
})

test("an effect that always reads the same ref still reruns every time", () => {
  const n = ref(1)
  const seen = []
  effect(() => seen.push(n.value))
  n.value = 2
  n.value = 3
  expect(seen).toEqual([1, 2, 3])
})
