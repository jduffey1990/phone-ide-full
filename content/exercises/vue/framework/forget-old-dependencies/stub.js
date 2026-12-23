let activeEffect = null

function effect(fn) {
  const run = () => {
    const previous = activeEffect
    activeEffect = run
    try {
      fn()
    } finally {
      activeEffect = previous
    }
  }
  run()
}

function ref(value) {
  const subscribers = new Set()
  return {
    get value() {
      if (activeEffect) subscribers.add(activeEffect)
      return value
    },
    set value(next) {
      value = next
      for (const run of [...subscribers]) run()
    },
  }
}
