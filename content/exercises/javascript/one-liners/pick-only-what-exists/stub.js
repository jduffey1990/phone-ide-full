function pick(obj, keys) {
  return Object.fromEntries(keys.map((k) => [k, obj[k]]))
}
