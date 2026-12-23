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

const fail = (req, res, next) => next(new Error("db down"))
const report = (err, req, res, next) => res.status(503).json({ error: err.message })

test("next(err) skips ordinary layers to the error handler", () => {
  const seen = []
  const res = fakeRes()
  runStack([fail, () => seen.push("skipped"), report], fakeReq(), res)
  expect([seen, res.statusCode, res.body]).toEqual([[], 503, { error: "db down" }])
})

test("error handlers are skipped when nothing failed", () => {
  const res = fakeRes()
  runStack([(req, res, next) => next(), report, (req, res) => res.json({ ok: true })], fakeReq(), res)
  expect(res.body).toEqual({ ok: true })
})

test("an error handler can pass the error on", () => {
  const res = fakeRes()
  const log = []
  const logIt = (err, req, res, next) => (log.push(err.message), next(err))
  runStack([fail, logIt, report], fakeReq(), res)
  expect([log, res.statusCode]).toEqual([["db down"], 503])
})

test("an unhandled error is a 500", () => {
  const res = fakeRes()
  runStack([fail, (req, res) => res.json({ ok: true })], fakeReq(), res)
  expect([res.statusCode, res.body]).toEqual([500, { error: "Internal Server Error" }])
})

test("no error off the end is still a 404", () => {
  const res = fakeRes()
  runStack([report], fakeReq(), res)
  expect(res.statusCode).toBe(404)
})
