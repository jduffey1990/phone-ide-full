// Minimal stand-ins for Express's req and res, with only what these tests use.
function fakeReq(fields = {}) {
  const headers = Object.fromEntries(Object.entries(fields.headers ?? {}).map(([k, v]) => [k.toLowerCase(), v]))
  return { method: "GET", path: "/", query: {}, params: {}, ip: "203.0.113.1", ...fields, headers }
}

function fakeRes() {
  return {
    statusCode: 200,
    headers: {},
    body: undefined,
    headersSent: false,
    status(code) {
      this.statusCode = code
      return this
    },
    set(name, value) {
      this.headers[name.toLowerCase()] = String(value)
      return this
    },
    json(body) {
      return this.send(body)
    },
    send(body) {
      if (this.headersSent) throw new Error("Cannot set headers after they are sent to the client")
      this.headersSent = true
      this.body = body
      return this
    },
    end() {
      return this.send(undefined)
    },
  }
}

// Calls a middleware and records every call to next.
function run(middleware, req = fakeReq(), res = fakeRes()) {
  const nextCalls = []
  const returned = middleware(req, res, (...args) => nextCalls.push(args))
  return { req, res, nextCalls, returned }
}

const settle = () => new Promise((resolve) => setTimeout(resolve, 0))

test("a rejection reaches next", async () => {
  const boom = new Error("query failed")
  const handler = asyncHandler(async () => {
    await null
    throw boom
  })
  const nextCalls = []
  await Promise.resolve(handler(fakeReq(), fakeRes(), (...args) => nextCalls.push(args))).catch(() => {})
  await settle()
  expect(nextCalls).toEqual([[boom]])
})

test("a plain function that throws reaches next too", async () => {
  const boom = new Error("bad input")
  const handler = asyncHandler(() => {
    throw boom
  })
  const nextCalls = []
  let threw = false
  try {
    handler(fakeReq(), fakeRes(), (...args) => nextCalls.push(args))
  } catch {
    threw = true
  }
  await settle()
  expect([threw, nextCalls]).toEqual([false, [[boom]]])
})

test("a successful handler answers and does not call next", async () => {
  const handler = asyncHandler(async (req, res) => {
    await null
    res.json({ ok: true })
  })
  const { res, nextCalls } = run(handler)
  await settle()
  expect([res.body, nextCalls]).toEqual([{ ok: true }, []])
})
