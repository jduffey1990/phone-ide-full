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

function setup() {
  const clock = { time: 1000 }
  const limiter = rateLimit({ limit: 2, windowMs: 60000, now: () => clock.time })
  const hit = (ip = "203.0.113.1") => run(limiter, fakeReq({ ip }))
  return { clock, hit }
}

test("requests under the limit go through", () => {
  const { hit } = setup()
  expect([hit().nextCalls, hit().nextCalls]).toEqual([[[]], [[]]])
})

test("the next one is a 429 and is not passed on", () => {
  const { hit } = setup()
  hit()
  hit()
  const { res, nextCalls } = hit()
  expect([res.statusCode, res.body, nextCalls.length]).toEqual([429, { error: "too many requests" }, 0])
})

test("Retry-After counts the seconds left, rounded up", () => {
  const { clock, hit } = setup()
  hit()
  hit()
  clock.time = 1500
  expect(hit().res.headers["retry-after"]).toBe("60")
})

test("a new window starts fresh", () => {
  const { clock, hit } = setup()
  hit()
  hit()
  hit()
  clock.time = 61000
  expect(hit().nextCalls).toEqual([[]])
})

test("each IP has its own count", () => {
  const { hit } = setup()
  hit("198.51.100.1")
  hit("198.51.100.1")
  expect(hit("198.51.100.2").nextCalls).toEqual([[]])
})
