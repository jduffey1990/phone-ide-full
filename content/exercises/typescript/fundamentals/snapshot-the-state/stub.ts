type State = { savedAt: Date; tags: Set<string>; draft: { title: string } }

export function snapshot(state: State): State {
  return JSON.parse(JSON.stringify(state))
}
