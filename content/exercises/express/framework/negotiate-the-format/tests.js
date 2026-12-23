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

const rows = [
  { id: 1, name: "Ada" },
  { id: 2, name: "Lin" },
]

function respond(accept) {
  const res = fakeRes()
  respondAs(fakeReq({ headers: accept === undefined ? {} : { Accept: accept } }), res, rows)
  return res
}

test("no Accept header gets JSON", () => {
  expect(respond(undefined).body).toEqual(rows)
})

test("text/csv gets CSV with the right Content-Type", () => {
  const res = respond("text/csv")
  expect([res.headers["content-type"], res.body]).toEqual(["text/csv", "id,name\n1,Ada\n2,Lin"])
})

test("the first type the server can produce wins", () => {
  expect(respond("text/html, text/csv;q=0.9, application/json").headers["content-type"]).toBe("text/csv")
})

test("a wildcard gets JSON", () => {
  expect(respond("text/html, */*;q=0.1").body).toEqual(rows)
})

test("nothing usable is a 406", () => {
  const res = respond("image/png")
  expect([res.statusCode, res.body]).toEqual([406, { error: "Not Acceptable" }])
})

test("every answer says it varies by Accept", () => {
  expect([respond(undefined), respond("text/csv"), respond("image/png")].map((r) => r.headers.vary)).toEqual([
    "Accept",
    "Accept",
    "Accept",
  ])
})
