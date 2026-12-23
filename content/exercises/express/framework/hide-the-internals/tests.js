const withStatus = (message, fields) => Object.assign(new Error(message), fields)

test("a client error keeps its message", () => {
  expect(errorResponse(withStatus("email is taken", { status: 409 }), "r1")).toEqual({
    status: 409,
    body: { error: { status: 409, message: "email is taken" } },
  })
})

test("statusCode works as well as status", () => {
  expect(errorResponse(withStatus("gone", { statusCode: 410 }), "r1").status).toBe(410)
})

test("a server error hides its message and stack, and carries the request id", () => {
  const err = new Error('relation "users" does not exist')
  const { status, body } = errorResponse(err, "r2")
  expect([status, body]).toEqual([500, { error: { status: 500, message: "Internal Server Error", requestId: "r2" } }])
  expect(JSON.stringify(body)).not.toContain("users")
})

test("a status that is not an error status becomes 500", () => {
  expect(errorResponse(withStatus("odd", { status: 200 }), "r3").status).toBe(500)
})

test("a thrown string or null is a 500", () => {
  expect([errorResponse("oops", "r4").status, errorResponse(null, "r5").status]).toEqual([500, 500])
})
