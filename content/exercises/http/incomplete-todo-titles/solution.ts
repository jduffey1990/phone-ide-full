type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Todo = { id: number; title: string; completed: boolean };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function incompleteTodoTitles(
  fetchFn: FetchFn,
  userId: number,
): Promise<string[]> {
  const res = await fetchFn(`${API_URL}/todos?userId=${userId}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const todos: Todo[] = await res.json();
  return todos.filter((todo) => !todo.completed).map((todo) => todo.title);
}

async function main() {
  const titles = await incompleteTodoTitles(fetch, 1);
  console.log(`User 1 has ${titles.length} incomplete todos:`);
  for (const title of titles) console.log(`  - ${title}`);
}
