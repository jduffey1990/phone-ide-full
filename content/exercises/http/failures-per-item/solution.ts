type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type User = { id: number };

const BASE = "https://jsonplaceholder.typicode.com";

export async function fetchUsers(
  ids: number[],
  fetchFn: FetchFn,
  limit = 5,
): Promise<[Record<number, User>, Record<number, number>]> {
  const users: Record<number, User> = {};
  const failed: Record<number, number> = {};
  let next = 0;

  async function worker() {
    while (next < ids.length) {
      const id = ids[next++];
      const res = await fetchFn(`${BASE}/users/${id}`);
      if (res.ok) users[id] = await res.json();
      else failed[id] = res.status;
    }
  }

  const workers = Array.from({ length: Math.min(limit, ids.length) }, worker);
  await Promise.all(workers);
  return [users, failed];
}

async function main() {
  const [users, failed] = await fetchUsers([1, 2, 999, 3], fetch);
  console.log(Object.keys(users), failed);
}
