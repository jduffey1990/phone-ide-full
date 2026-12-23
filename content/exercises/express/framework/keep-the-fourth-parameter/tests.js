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

// How Express chooses layers, in miniature: after next(err), only four-parameter layers run.
function dispatch(stack, req, res) {
  let index = 0
  const defaultHandler = () => res.status(500).send("<pre>Internal Server Error</pre>")
  function next(err) {
    const layer = stack[index++]
    if (!layer) return err ? defaultHandler() : res.status(404).send("Not Found")
    if (err && layer.length === 4) return layer(err, req, res, next)
    if (!err && layer.length < 4) return layer(req, res, next)
    next(err)
  }
  next()
}

const notFound = Object.assign(new Error("no such user"), { status: 404 })

test("Express routes errors to it", () => {
  const res = fakeRes()
  dispatch([(req, res, next) => next(notFound), errorHandler], fakeReq(), res)
  expect([res.statusCode, res.body]).toEqual([404, { error: { status: 404, message: "no such user" } }])
})

test("a 500 hides its message", () => {
  const res = fakeRes()
  dispatch([(req, res, next) => next(new Error("password=hunter2")), errorHandler], fakeReq(), res)
  expect(res.body).toEqual({ error: { status: 500, message: "Internal Server Error" } })
})

test("after the response has started, the error goes to Express's default handler", () => {
  const res = fakeRes()
  res.headersSent = true
  const passed = []
  errorHandler(notFound, fakeReq(), res, (err) => passed.push(err))
  expect(passed).toEqual([notFound])
})
