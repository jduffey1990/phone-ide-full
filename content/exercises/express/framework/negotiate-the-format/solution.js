function toCsv(rows) {
  const keys = Object.keys(rows[0] ?? {})
  return [keys.join(","), ...rows.map((row) => keys.map((k) => row[k]).join(","))].join("\n")
}

function respondAs(req, res, rows) {
  res.set("Vary", "Accept")
  const wanted = (req.headers.accept ?? "*/*").split(",").map((type) => type.split(";")[0].trim())
  for (const type of wanted) {
    if (type === "application/json" || type === "*/*") return res.json(rows)
    if (type === "text/csv") return res.set("Content-Type", "text/csv").send(toCsv(rows))
  }
  res.status(406).json({ error: "Not Acceptable" })
}
