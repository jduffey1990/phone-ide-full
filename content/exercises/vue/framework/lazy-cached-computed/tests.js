test("nothing runs until the value is read", () => {
  let calls = 0
  computed(() => {
    calls++
    return 1
  })
  expect(calls).toBe(0)
})

test("two reads with no change call the getter once", () => {
  const n = ref(2)
  let calls = 0
  const double = computed(() => {
    calls++
    return n.value * 2
  })
  expect(double.value).toBe(4)
  expect(double.value).toBe(4)
  expect(calls).toBe(1)
})

test("a change waits for the next read before recomputing", () => {
  const n = ref(2)
  let calls = 0
  const double = computed(() => {
    calls++
    return n.value * 2
  })
  double.value
  n.value = 3
  n.value = 4
  expect(calls).toBe(1)
  expect(double.value).toBe(8)
  expect(calls).toBe(2)
})

test("an effect that reads it reruns when the source changes", () => {
  const n = ref(1)
  const double = computed(() => n.value * 2)
  const seen = []
  effect(() => seen.push(double.value))
  n.value = 5
  expect(seen).toEqual([2, 10])
})

test("a computed built on a computed stays in sync", () => {
  const n = ref(1)
  const double = computed(() => n.value * 2)
  const plusOne = computed(() => double.value + 1)
  expect(plusOne.value).toBe(3)
  n.value = 3
  expect(plusOne.value).toBe(7)
})
