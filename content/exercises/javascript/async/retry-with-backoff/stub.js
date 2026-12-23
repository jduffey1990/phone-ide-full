async function retry(fn, { attempts = 3, baseMs = 100, sleep }) {
  try {
    return fn()
  } catch (err) {
    throw err
  }
}
