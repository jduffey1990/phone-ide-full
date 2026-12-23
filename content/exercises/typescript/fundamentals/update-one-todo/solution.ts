type Todo = { id: number; text: string; done: boolean }
type State = { user: { name: string }; lists: Record<string, Todo[]> }

export function markDone(state: State, listId: string, todoId: number): State {
  return {
    ...state,
    lists: {
      ...state.lists,
      [listId]: state.lists[listId].map((todo) => (todo.id === todoId ? { ...todo, done: true } : todo)),
    },
  }
}
