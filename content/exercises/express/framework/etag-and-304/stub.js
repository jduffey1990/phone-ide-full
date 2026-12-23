function sendWithEtag(req, res, body, hash) {
  const etag = `"${hash(JSON.stringify(body))}"`
  res.set("ETag", etag)
  if (req.headers["if-none-match"] === etag) {
    res.status(304).end()
    return
  }
  res.json(body)
}
