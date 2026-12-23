type State = { savedAt: Date; tags: Set<string>; draft: { title: string } }

export function snapshot(state: State): State {
  return structuredClone(state)
}
