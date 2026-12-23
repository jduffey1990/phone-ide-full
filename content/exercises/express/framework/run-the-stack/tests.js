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

test("layers run in order", () => {
  const seen = []
  const res = fakeRes()
  runStack(
    [
      (req, res, next) => (seen.push(1), next()),
      (req, res, next) => (seen.push(2), next()),
      (req, res) => (seen.push(3), res.json({ ok: true })),
    ],
    fakeReq(),
    res,
  )
  expect([seen, res.body]).toEqual([[1, 2, 3], { ok: true }])
})

test("a layer that does not call next ends the chain", () => {
  const seen = []
  runStack([(req, res) => res.json({ early: true }), () => seen.push("should not run")], fakeReq(), fakeRes())
  expect(seen).toEqual([])
})

test("next can be called later, after an await", async () => {
  const res = fakeRes()
  runStack(
    [
      async (req, res, next) => {
        await null
        req.user = "ada"
        next()
      },
      (req, res) => res.json({ user: req.user }),
    ],
    fakeReq(),
    res,
  )
  await new Promise((resolve) => setTimeout(resolve, 0))
  expect(res.body).toEqual({ user: "ada" })
})

test("running off the end is a 404", () => {
  const res = fakeRes()
  runStack([(req, res, next) => next()], fakeReq(), res)
  expect([res.statusCode, res.body]).toEqual([404, { error: "Not Found" }])
})

test("an empty stack is a 404", () => {
  const res = fakeRes()
  runStack([], fakeReq(), res)
  expect(res.statusCode).toBe(404)
})
