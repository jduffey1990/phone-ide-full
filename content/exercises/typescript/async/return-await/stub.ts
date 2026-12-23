export async function loadDraft(load: () => Promise<string>, fallback: string): Promise<string> {
  try {
    return load()
  } catch {
    return fallback
  }
}
