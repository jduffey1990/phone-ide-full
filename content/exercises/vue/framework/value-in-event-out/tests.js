// The parent side: props hold a frozen array, emit records the events.
function mount(initial) {
  const props = { modelValue: Object.freeze([...initial]) }
  const events = []
  const emit = (name, value) => events.push([name, value])
  return { props, events, group: useCheckboxGroup(props, emit) }
}

test("reports which options are checked", () => {
  const { group } = mount(["a"])
  expect(group.isChecked("a")).toBe(true)
  expect(group.isChecked("b")).toBe(false)
})

test("checking an option emits the new selection", () => {
  const { group, events } = mount(["a"])
  group.toggle("b")
  expect(events).toEqual([["update:modelValue", ["a", "b"]]])
})

test("unchecking an option emits the selection without it", () => {
  const { group, events } = mount(["a", "b"])
  group.toggle("a")
  expect(events).toEqual([["update:modelValue", ["b"]]])
})

test("the parent's array is never changed (it is frozen here)", () => {
  const { group, props } = mount(["a"])
  group.toggle("b")
  expect(props.modelValue).toEqual(["a"])
})

test("follows the parent when it passes a new value down", () => {
  const { group, props } = mount(["a"])
  props.modelValue = Object.freeze(["c"])
  expect(group.isChecked("c")).toBe(true)
  expect(group.isChecked("a")).toBe(false)
})

test("a toggle after the parent's update builds on the new value", () => {
  const { group, props, events } = mount(["a"])
  props.modelValue = Object.freeze(["c"])
  group.toggle("d")
  expect(events).toEqual([["update:modelValue", ["c", "d"]]])
})
