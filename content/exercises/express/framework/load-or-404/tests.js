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

const users = new Map([["7", { id: 7, name: "Ada" }]])
const findUser = async (id) => users.get(id) ?? null

async function load(find, id) {
  const req = fakeReq({ params: { id } })
  const res = fakeRes()
  const nextCalls = []
  await loadParam(find)(req, res, (...args) => nextCalls.push(args), id)
  return { req, res, nextCalls }
}

test("a found item is stored and the request moves on", async () => {
  const { req, nextCalls } = await load(findUser, "7")
  expect([req.item, nextCalls]).toEqual([{ id: 7, name: "Ada" }, [[]]])
})

test("not found is a 404, and nothing runs after it", async () => {
  const { res, nextCalls } = await load(findUser, "8")
  expect([res.statusCode, res.body, nextCalls]).toEqual([404, { error: "Not Found" }, []])
})

test("a failure goes to the error handler, not a 404", async () => {
  const down = new Error("connection refused")
  const { res, nextCalls } = await load(async () => {
    throw down
  }, "7")
  expect([res.headersSent, nextCalls]).toEqual([false, [[down]]])
})
