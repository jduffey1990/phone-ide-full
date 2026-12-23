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

test("JSON goes through to the next handler", () => {
  const { res, nextCalls } = run(requireJson, fakeReq({ headers: { "Content-Type": "application/json" } }))
  expect(nextCalls).toEqual([[]])
  expect(res.headersSent).toBe(false)
})

test("a charset suffix is still JSON", () => {
  const { nextCalls } = run(requireJson, fakeReq({ headers: { "Content-Type": "application/json; charset=utf-8" } }))
  expect(nextCalls).toEqual([[]])
})

test("anything else gets a 415", () => {
  const { res } = run(requireJson, fakeReq({ headers: { "Content-Type": "text/plain" } }))
  expect([res.statusCode, res.body]).toEqual([415, { error: "Content-Type must be application/json" }])
})

test("a rejected request is not passed on", () => {
  const { nextCalls } = run(requireJson, fakeReq({ headers: { "Content-Type": "text/plain" } }))
  expect(nextCalls).toEqual([])
})

test("no Content-Type at all is rejected", () => {
  const { res, nextCalls } = run(requireJson, fakeReq())
  expect([res.statusCode, nextCalls.length]).toEqual([415, 0])
})
