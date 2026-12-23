type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type User = { id: number; name: string; email: string };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function userContactLines(fetchFn: FetchFn): Promise<string[]> {
  const res = await fetchFn(`${API_URL}/users`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const users: User[] = await res.json();
  return users.map((u) => `user ${u.name} has an email of ${u.email}`);
}

async function main() {
  for (const line of await userContactLines(fetch)) console.log(line);
}
