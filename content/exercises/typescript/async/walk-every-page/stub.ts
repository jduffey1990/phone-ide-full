type Page<T> = { items: T[]; next: string | null }

export async function* allItems<T>(fetchPage: (cursor: string | null) => Promise<Page<T>>): AsyncGenerator<T> {
  const page = await fetchPage(null)
  yield* page.items
}
