const BASE = "http://app.invalid"

function safeRedirect(target) {
  if (typeof target !== "string" || !target.startsWith("/")) return "/"
  const url = new URL(target, BASE)
  if (url.origin !== BASE) return "/"
  return url.pathname + url.search + url.hash
}
