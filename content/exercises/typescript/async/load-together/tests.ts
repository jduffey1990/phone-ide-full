// A fake api that logs when each request starts and ends. Each takes a few event loop turns.
function fakeApi(fail?: "user" | "posts") {
  const log: string[] = []
  async function call<T>(name: "user" | "posts", value: T): Promise<T> {
    log.push(`${name} start`)
    for (let i = 0; i < 3; i++) await Promise.resolve()
    log.push(`${name} end`)
    if (fail === name) throw new Error(`${name} failed`)
    return value
  }
  return {
    log,
    api: {
      user: (id: number) => call("user", { name: `user ${id}` }),
      posts: (id: number) => call("posts", [`post by ${id}`]),
    },
  }
}

test("returns the name and posts", async () => {
  const { api } = fakeApi()
  expect(await loadProfile(7, api)).toEqual({ name: "user 7", posts: ["post by 7"] })
})

test("posts are requested before the user has arrived", async () => {
  const { api, log } = fakeApi()
  await loadProfile(1, api)
  expect(log.indexOf("posts start") < log.indexOf("user end")).toBe(true)
})

test("a failed user request rejects", async () => {
  await expect(loadProfile(1, fakeApi("user").api)).rejects.toThrow("user failed")
})

test("a failed posts request rejects", async () => {
  await expect(loadProfile(1, fakeApi("posts").api)).rejects.toThrow("posts failed")
})
