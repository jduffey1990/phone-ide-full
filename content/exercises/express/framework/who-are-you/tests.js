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

const tokens = new Map([["t0ken", { id: 7, name: "Ada" }]])
const withAuth = (value) => fakeReq({ headers: value === undefined ? {} : { Authorization: value } })

function expectRejected({ res, nextCalls, req }) {
  expect([res.statusCode, res.body, res.headers["www-authenticate"]]).toEqual([401, { error: "unauthorized" }, "Bearer"])
  expect([nextCalls.length, req.user]).toEqual([0, undefined])
}

test("a known token sets the user and goes on", () => {
  const { req, nextCalls } = run(bearerAuth(tokens), withAuth("Bearer t0ken"))
  expect([req.user, nextCalls]).toEqual([{ id: 7, name: "Ada" }, [[]]])
})

test("the scheme is case-insensitive", () => {
  const { req } = run(bearerAuth(tokens), withAuth("bearer t0ken"))
  expect(req.user).toEqual({ id: 7, name: "Ada" })
})

test("no Authorization header is a 401", () => {
  expectRejected(run(bearerAuth(tokens), withAuth(undefined)))
})

test("an unknown token is a 401", () => {
  expectRejected(run(bearerAuth(tokens), withAuth("Bearer nope")))
})

test("another scheme is a 401", () => {
  expectRejected(run(bearerAuth(tokens), withAuth("Basic t0ken")))
})

test("the scheme with no token is a 401", () => {
  expectRejected(run(bearerAuth(tokens), withAuth("Bearer")))
})
