const SECRET_KEYS = new Set(["password", "token"])

function toWire(value) {
  return JSON.stringify(value, (key, v) => (SECRET_KEYS.has(key) ? undefined : v))
}
