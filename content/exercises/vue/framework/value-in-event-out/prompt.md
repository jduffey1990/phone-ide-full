This is the setup logic of a checkbox group used as `<CheckboxGroup v-model="selected" />`.

`props.modelValue` is the parent's array of checked options.
`emit(name, value)` sends an event to the parent, which updates `selected` and passes the new array back down as `props.modelValue`.

Fill in `isChecked(option)` and `toggle(option)`.
Toggling `"b"` when `["a"]` is checked tells the parent the selection is now `["a", "b"]`.
