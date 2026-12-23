export function parseSettings(userId: string, text: string): unknown {
  try {
    return JSON.parse(text)
  } catch (err) {
    throw new Error(`settings unavailable for ${userId}`, { cause: err })
  }
}
