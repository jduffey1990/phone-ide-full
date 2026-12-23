function getPath(obj, path, fallback) {
  const value = path.split(".").reduce((node, key) => node?.[key], obj)
  return value === undefined ? fallback : value
}
