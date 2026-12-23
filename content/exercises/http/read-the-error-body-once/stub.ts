type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type User = { id: number; name: string };

const BASE = "https://jsonplaceholder.typicode.com";

export async function getUser(id: number, fetchFn: FetchFn): Promise<User> {
  const res = await fetchFn(`${BASE}/users/${id}`);
  if (res.ok) return res.json();
  let message;
  try {
    message = (await res.json()).message;
  } catch {
    message = await res.text();
  }
  throw new Error(message ?? `HTTP ${res.status}`);
}

async function main() {
  console.log((await getUser(1, fetch)).name);
  await getUser(999, fetch).catch((e) => console.log(e.message));
}
