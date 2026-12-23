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

// A stand-in hash: the text's length is enough to tell these bodies apart.
const hash = (text) => `len${text.length}`
const body = { id: 1, name: "Ada" }
const tag = `"${hash(JSON.stringify(body))}"`

function get(ifNoneMatch) {
  const req = fakeReq({ headers: ifNoneMatch === undefined ? {} : { "If-None-Match": ifNoneMatch } })
  const res = fakeRes()
  sendWithEtag(req, res, body, hash)
  return res
}

test("a first request gets the data and a quoted ETag", () => {
  const res = get(undefined)
  expect([res.statusCode, res.body, res.headers.etag]).toEqual([200, body, tag])
})

test("a matching tag gets a bodiless 304", () => {
  const res = get(tag)
  expect([res.statusCode, res.body]).toEqual([304, undefined])
})

test("a match anywhere in a list counts", () => {
  expect(get(`"other", ${tag}`).statusCode).toBe(304)
})

test("a weak tag still matches", () => {
  expect(get(`W/${tag}`).statusCode).toBe(304)
})

test("* matches anything", () => {
  expect(get("*").statusCode).toBe(304)
})

test("a stale tag gets the data", () => {
  const res = get('"stale"')
  expect([res.statusCode, res.body]).toEqual([200, body])
})
