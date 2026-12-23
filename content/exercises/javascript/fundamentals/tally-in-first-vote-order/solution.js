function tally(votes) {
  const counts = new Map()
  for (const id of votes) counts.set(id, (counts.get(id) ?? 0) + 1)
  return [...counts]
}
