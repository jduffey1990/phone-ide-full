type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type NewTodo = { title: string; completed: boolean };
type Todo = NewTodo & { id: number };

const BASE = "https://jsonplaceholder.typicode.com";

export async function createTodo(
  todo: NewTodo,
  fetchFn: FetchFn,
): Promise<Todo> {
  const res = await fetchFn(`${BASE}/todos`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(todo),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

async function main() {
  const todo = { title: "practice on the phone", completed: false };
  console.log(await createTodo(todo, fetch));
}
