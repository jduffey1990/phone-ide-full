async function loadAll(ids, load) {
  const results = await Promise.allSettled(ids.map((id) => load(id)))
  return {
    loaded: results.filter((r) => r.status === "fulfilled").map((r) => r.value),
    failed: ids.filter((_, i) => results[i].status === "rejected"),
  }
}
