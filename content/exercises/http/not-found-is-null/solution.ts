type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type User = { id: number; name: string };

const BASE = "https://jsonplaceholder.typicode.com";

export async function findUser(
  id: number,
  fetchFn: FetchFn,
): Promise<User | null> {
  const res = await fetchFn(`${BASE}/users/${id}`);
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

async function main() {
  console.log(await findUser(1, fetch));
  console.log(await findUser(999, fetch));
}
