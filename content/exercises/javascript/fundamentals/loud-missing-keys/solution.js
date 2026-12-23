function strict(obj) {
  return new Proxy(obj, {
    get(target, key, receiver) {
      if (!(key in target)) throw new Error(`no such key: ${String(key)}`)
      return Reflect.get(target, key, receiver)
    },
  })
}
