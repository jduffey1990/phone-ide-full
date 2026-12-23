function toCsv(rows) {
  const keys = Object.keys(rows[0] ?? {})
  return [keys.join(","), ...rows.map((row) => keys.map((k) => row[k]).join(","))].join("\n")
}

function respondAs(req, res, rows) {
  res.json(rows)
}
