test("a successful load returns the draft", async () => {
  expect(await loadDraft(async () => "hello", "")).toBe("hello")
})

test("a failed load returns the fallback", async () => {
  const load = async (): Promise<string> => {
    throw new Error("offline")
  }
  expect(await loadDraft(load, "(empty)")).toBe("(empty)")
})

test("a load that fails later still returns the fallback", async () => {
  const load = async (): Promise<string> => {
    await Promise.resolve()
    throw new Error("timeout")
  }
  expect(await loadDraft(load, "(empty)")).toBe("(empty)")
})
