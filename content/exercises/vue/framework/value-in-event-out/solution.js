function useCheckboxGroup(props, emit) {
  return {
    isChecked(option) {
      return props.modelValue.includes(option)
    },
    toggle(option) {
      const current = props.modelValue
      const next = current.includes(option) ? current.filter((o) => o !== option) : [...current, option]
      emit("update:modelValue", next)
    },
  }
}
