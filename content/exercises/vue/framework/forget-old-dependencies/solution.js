let activeEffect = null

function effect(fn) {
  const run = () => {
    for (const subscribers of run.deps) subscribers.delete(run)
    run.deps.clear()
    const previous = activeEffect
    activeEffect = run
    try {
      fn()
    } finally {
      activeEffect = previous
    }
  }
  run.deps = new Set()
  run()
}

function ref(value) {
  const subscribers = new Set()
  return {
    get value() {
      if (activeEffect) {
        subscribers.add(activeEffect)
        activeEffect.deps.add(subscribers)
      }
      return value
    },
    set value(next) {
      value = next
      for (const run of [...subscribers]) run()
    },
  }
}
