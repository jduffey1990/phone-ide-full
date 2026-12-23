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

const makeId = () => "generated-1"
const withId = (value) => fakeReq({ headers: value === undefined ? {} : { "X-Request-Id": value } })

test("no incoming id: a new one, on req and on the response", () => {
  const { req, res, nextCalls } = run(requestId(makeId), withId(undefined))
  expect([req.id, res.headers["x-request-id"], nextCalls]).toEqual(["generated-1", "generated-1", [[]]])
})

test("a well-formed incoming id is reused", () => {
  const { req, res } = run(requestId(makeId), withId("abc-123"))
  expect([req.id, res.headers["x-request-id"]]).toEqual(["abc-123", "abc-123"])
})

test("an id with a line break is replaced", () => {
  const { req } = run(requestId(makeId), withId('abc\nlevel=error msg="admin login"'))
  expect(req.id).toBe("generated-1")
})

test("an overlong id is replaced", () => {
  expect(run(requestId(makeId), withId("a".repeat(65))).req.id).toBe("generated-1")
})

test("an empty id is replaced", () => {
  expect(run(requestId(makeId), withId("")).req.id).toBe("generated-1")
})
