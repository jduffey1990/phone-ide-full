function sendWithEtag(req, res, body, hash) {
  const etag = `"${hash(JSON.stringify(body))}"`
  res.set("ETag", etag)
  const tags = (req.headers["if-none-match"] ?? "").split(",").map((tag) => tag.trim().replace(/^W\//, ""))
  if (tags.includes(etag) || tags.includes("*")) {
    res.status(304).end()
    return
  }
  res.json(body)
}
