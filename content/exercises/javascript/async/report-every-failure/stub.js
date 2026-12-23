async function loadAll(ids, load) {
  const loaded = await Promise.all(ids.map((id) => load(id)))
  return { loaded, failed: [] }
}
