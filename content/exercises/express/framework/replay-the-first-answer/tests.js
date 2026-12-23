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

// A POST /orders handler that creates a new order every time it actually runs.
function ordersApi(status = 201) {
  const api = { created: 0 }
  api.handler = (req, res) => {
    api.created++
    res.status(status).json({ orderId: api.created })
  }
  return api
}

// Runs the middleware, then the handler if the middleware called next.
function post(middleware, api, headers = {}, method = "POST") {
  const req = fakeReq({ method, headers })
  const res = fakeRes()
  middleware(req, res, () => api.handler(req, res))
  return res
}

test("the first request runs and its answer is saved", () => {
  const store = new Map()
  const api = ordersApi()
  const res = post(idempotency(store), api, { "Idempotency-Key": "k1" })
  expect([res.statusCode, res.body, api.created]).toEqual([201, { orderId: 1 }, 1])
  expect(store.get("k1")).toEqual({ status: 201, body: { orderId: 1 } })
})

test("a repeat gets the same answer without running again", () => {
  const api = ordersApi()
  const mw = idempotency(new Map())
  post(mw, api, { "Idempotency-Key": "k1" })
  const res = post(mw, api, { "Idempotency-Key": "k1" })
  expect([res.statusCode, res.body, api.created]).toEqual([201, { orderId: 1 }, 1])
})

test("a different key is a different request", () => {
  const api = ordersApi()
  const mw = idempotency(new Map())
  post(mw, api, { "Idempotency-Key": "k1" })
  expect(post(mw, api, { "Idempotency-Key": "k2" }).body).toEqual({ orderId: 2 })
})

test("a server error is not saved, so the retry runs", () => {
  const store = new Map()
  const api = ordersApi(503)
  post(idempotency(store), api, { "Idempotency-Key": "k1" })
  post(idempotency(store), api, { "Idempotency-Key": "k1" })
  expect([store.size, api.created]).toEqual([0, 2])
})

test("no key, or not a POST, passes straight through", () => {
  const store = new Map()
  const api = ordersApi()
  post(idempotency(store), api)
  post(idempotency(store), api, { "Idempotency-Key": "k1" }, "GET")
  expect([store.size, api.created]).toEqual([0, 2])
})
