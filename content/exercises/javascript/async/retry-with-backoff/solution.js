async function retry(fn, { attempts = 3, baseMs = 100, sleep }) {
  for (let attempt = 1; ; attempt++) {
    try {
      return await fn()
    } catch (err) {
      if (attempt >= attempts) throw err
      await sleep(baseMs * 2 ** (attempt - 1))
    }
  }
}
