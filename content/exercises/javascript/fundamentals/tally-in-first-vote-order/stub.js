function tally(votes) {
  const counts = {}
  for (const id of votes) counts[id] = (counts[id] ?? 0) + 1
  return Object.entries(counts)
}
