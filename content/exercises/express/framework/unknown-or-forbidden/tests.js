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

test("the right role goes through", () => {
  const { nextCalls } = run(requireRole("admin"), fakeReq({ user: { roles: ["admin"] } }))
  expect(nextCalls).toEqual([[]])
})

test("a known user without the role is forbidden", () => {
  const { res, nextCalls } = run(requireRole("admin"), fakeReq({ user: { roles: ["viewer"] } }))
  expect([res.statusCode, res.body, nextCalls.length]).toEqual([403, { error: "forbidden" }, 0])
})

test("an unknown caller is unauthorized, not forbidden", () => {
  const { res, nextCalls } = run(requireRole("admin"), fakeReq())
  expect([res.statusCode, res.body, nextCalls.length]).toEqual([401, { error: "unauthorized" }, 0])
})
