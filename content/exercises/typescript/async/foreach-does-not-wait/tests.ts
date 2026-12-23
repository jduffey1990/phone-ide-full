// A fake save that takes a couple of event loop turns and logs start and end.
function fakeSave(failOn?: string) {
  const log: string[] = []
  const save = async (item: string) => {
    log.push(`start ${item}`)
    await Promise.resolve()
    await Promise.resolve()
    if (item === failOn) throw new Error(`could not save ${item}`)
    log.push(`saved ${item}`)
  }
  return { save, log }
}

test("everything is saved by the time it resolves", async () => {
  const { save, log } = fakeSave()
  await saveAll(["a", "b", "c"], save)
  expect(log.filter((l) => l.startsWith("saved"))).toEqual(["saved a", "saved b", "saved c"])
})

test("one at a time: b starts after a is saved", async () => {
  const { save, log } = fakeSave()
  await saveAll(["a", "b"], save)
  expect(log).toEqual(["start a", "saved a", "start b", "saved b"])
})

test("a failed save rejects and the rest are not tried", async () => {
  const { save, log } = fakeSave("b")
  await expect(saveAll(["a", "b", "c"], save)).rejects.toThrow("could not save b")
  expect(log).toEqual(["start a", "saved a", "start b"])
})
