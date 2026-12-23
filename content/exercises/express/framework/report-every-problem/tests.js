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

const schema = { name: "string", age: "number", admin: "boolean" }

test("a valid body goes through", () => {
  const { nextCalls } = run(validateBody(schema), fakeReq({ body: { name: "Ada", age: 36, admin: false, extra: 1 } }))
  expect(nextCalls).toEqual([[]])
})

test("every problem is reported, in schema order", () => {
  const { res, nextCalls } = run(validateBody(schema), fakeReq({ body: { age: "36", admin: true } }))
  expect([res.statusCode, nextCalls.length]).toEqual([400, 0])
  expect(res.body).toEqual({
    error: "invalid body",
    details: [
      { field: "name", problem: "missing" },
      { field: "age", problem: "expected number" },
    ],
  })
})

test("null counts as missing", () => {
  const { res } = run(validateBody({ name: "string" }), fakeReq({ body: { name: null } }))
  expect(res.body.details).toEqual([{ field: "name", problem: "missing" }])
})

test("no body at all: everything is missing", () => {
  const { res } = run(validateBody(schema), fakeReq())
  expect(res.body.details.map((d) => d.field)).toEqual(["name", "age", "admin"])
})
