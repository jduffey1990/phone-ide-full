export async function loadDraft(load: () => Promise<string>, fallback: string): Promise<string> {
  try {
    return await load()
  } catch {
    return fallback
  }
}
