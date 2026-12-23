// A fake fetch answering with a real Response, whose body can be read only once.
const _answer = (status: number, bodyText: string) => async () => new Response(bodyText, { status });

test("a success returns the user", async () => {
  expect(await getUser(1, _answer(200, '{"id":1,"name":"Leanne"}'))).toEqual({ id: 1, name: "Leanne" });
});

test("a JSON error uses the server's message", async () => {
  await expect(getUser(1, _answer(403, '{"message":"not yours"}'))).rejects.toThrow("not yours");
});

test("an HTML error page gives HTTP <status>", async () => {
  await expect(getUser(1, _answer(502, "<html>Bad Gateway</html>"))).rejects.toThrow(/^HTTP 502$/);
});

test("a JSON error without a message gives HTTP <status>", async () => {
  await expect(getUser(1, _answer(404, "{}"))).rejects.toThrow(/^HTTP 404$/);
});

test("an empty error body gives HTTP <status>", async () => {
  await expect(getUser(1, _answer(500, ""))).rejects.toThrow(/^HTTP 500$/);
});
