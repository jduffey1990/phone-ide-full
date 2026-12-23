test("values are escaped, markup is not", () => {
  const name = "<b>Tom & Jerry</b>"
  expect(html`<p>${name}</p>`).toBe("<p>&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;</p>")
})

test("several values, including at the very start and end", () => {
  const a = "<"
  const b = ">"
  expect(html`${a}<i>${3}</i>${b}`).toBe("&lt;<i>3</i>&gt;")
})

test("no values at all", () => {
  expect(html`<br>`).toBe("<br>")
})
