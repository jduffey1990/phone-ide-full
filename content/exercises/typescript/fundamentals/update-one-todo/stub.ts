type Todo = { id: number; text: string; done: boolean }
type State = { user: { name: string }; lists: Record<string, Todo[]> }

export function markDone(state: State, listId: string, todoId: number): State {
  const next = structuredClone(state)
  for (const todo of next.lists[listId]) if (todo.id === todoId) todo.done = true
  return next
}
