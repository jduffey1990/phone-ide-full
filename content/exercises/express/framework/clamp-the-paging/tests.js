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

const pageFor = (query) => run(parsePaging, fakeReq({ query })).req.page

test("defaults when nothing is given", () => {
  expect(pageFor({})).toEqual({ limit: 20, offset: 0 })
})

test("plain numbers are used", () => {
  expect(pageFor({ limit: "5", offset: "40" })).toEqual({ limit: 5, offset: 40 })
})

test("limit is capped at 100", () => {
  expect(pageFor({ limit: "5000" }).limit).toBe(100)
})

test("limit 0 becomes 1", () => {
  expect(pageFor({ limit: "0" }).limit).toBe(1)
})

test("not plainly a whole number gets the default", () => {
  expect(["abc", "10abc", "2.5", ""].map((limit) => pageFor({ limit }).limit)).toEqual([20, 20, 20, 20])
})

test("a negative offset gets the default", () => {
  expect(pageFor({ offset: "-3" }).offset).toBe(0)
})

test("a repeated key (an array) gets the default", () => {
  expect(pageFor({ limit: ["5", "6"] }).limit).toBe(20)
})

test("always moves on", () => {
  expect(run(parsePaging, fakeReq({ query: { limit: "nope" } })).nextCalls).toEqual([[]])
})
