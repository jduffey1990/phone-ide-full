export async function saveAll(items: string[], save: (item: string) => Promise<void>): Promise<void> {
  items.forEach(async (item) => {
    await save(item)
  })
}
