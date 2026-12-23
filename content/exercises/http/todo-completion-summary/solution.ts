type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Todo = { id: number; completed: boolean };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function todoSummary(fetchFn: FetchFn): Promise<string> {
  const res = await fetchFn(`${API_URL}/todos`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const todos: Todo[] = await res.json();
  const total = todos.length;
  const completed = todos.filter((todo) => todo.completed).length;
  return `there are ${completed} completed todos in a list of ${total}, leaving ${total - completed} to complete`;
}

async function main() {
  console.log(await todoSummary(fetch));
}
