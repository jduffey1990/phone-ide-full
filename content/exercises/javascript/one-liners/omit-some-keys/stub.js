function omit(obj, keys) {
  const copy = obj
  for (const k of keys) delete copy[k]
  return copy
}
