let activeEffect = null

function effect(fn) {
}

function ref(value) {
  return {
    get value() {
      return value
    },
    set value(next) {
      value = next
    },
  }
}
