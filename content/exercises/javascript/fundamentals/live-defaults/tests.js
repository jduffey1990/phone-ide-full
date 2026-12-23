test("reads a default", () => {
  const settings = withDefaults({ theme: "dark" })
  expect(settings.theme).toBe("dark")
})

test("setting a key overrides it without touching the defaults", () => {
  const defaults = { theme: "dark" }
  const settings = withDefaults(defaults)
  settings.theme = "light"
  expect([settings.theme, defaults.theme]).toEqual(["light", "dark"])
})

test("a default changed later still shows through", () => {
  const defaults = { lang: "en" }
  const settings = withDefaults(defaults)
  defaults.lang = "fr"
  expect(settings.lang).toBe("fr")
})

test("only keys set directly are its own", () => {
  const settings = withDefaults({ theme: "dark", lang: "en" })
  expect(Object.keys(settings)).toEqual([])
  settings.theme = "light"
  expect(Object.keys(settings)).toEqual(["theme"])
})
