export async function saveAll(items: string[], save: (item: string) => Promise<void>): Promise<void> {
  for (const item of items) {
    await save(item)
  }
}
