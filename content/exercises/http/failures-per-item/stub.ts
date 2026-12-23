type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type User = { id: number };

const BASE = "https://jsonplaceholder.typicode.com";

export async function fetchUsers(
  ids: number[],
  fetchFn: FetchFn,
  limit = 5,
): Promise<[Record<number, User>, Record<number, number>]> {
  throw new Error("TODO");
}

async function main() {
  const [users, failed] = await fetchUsers([1, 2, 999, 3], fetch);
  console.log(Object.keys(users), failed);
}
