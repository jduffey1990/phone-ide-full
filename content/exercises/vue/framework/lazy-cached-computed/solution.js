let activeEffect = null

function track(subscribers) {
  if (!activeEffect) return
  subscribers.add(activeEffect)
  activeEffect.deps.add(subscribers)
}

function trigger(subscribers) {
  for (const run of [...subscribers]) {
    if (run.scheduler) run.scheduler()
    else run()
  }
}

function effect(fn, { lazy = false, scheduler = null } = {}) {
  const run = () => {
    for (const subscribers of run.deps) subscribers.delete(run)
    run.deps.clear()
    const previous = activeEffect
    activeEffect = run
    try {
      return fn()
    } finally {
      activeEffect = previous
    }
  }
  run.deps = new Set()
  run.scheduler = scheduler
  if (!lazy) run()
  return run
}

function ref(value) {
  const subscribers = new Set()
  return {
    get value() {
      track(subscribers)
      return value
    },
    set value(next) {
      value = next
      trigger(subscribers)
    },
  }
}

function computed(getter) {
  let cached
  let dirty = true
  const subscribers = new Set()
  const runner = effect(getter, {
    lazy: true,
    scheduler() {
      if (dirty) return
      dirty = true
      trigger(subscribers)
    },
  })
  return {
    get value() {
      track(subscribers)
      if (dirty) {
        cached = runner()
        dirty = false
      }
      return cached
    },
  }
}
