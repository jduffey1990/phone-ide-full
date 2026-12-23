type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Post = { userId: number; title: string };
type User = { id: number; name: string };
type Row = { title: string; author: string };

const BASE = "https://jsonplaceholder.typicode.com";

async function getJson<T>(url: string, fetchFn: FetchFn): Promise<T> {
  const res = await fetchFn(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

export async function postsWithAuthors(fetchFn: FetchFn): Promise<Row[]> {
  const [posts, users] = await Promise.all([
    getJson<Post[]>(`${BASE}/posts`, fetchFn),
    getJson<User[]>(`${BASE}/users`, fetchFn),
  ]);
  const nameById = new Map(users.map((u) => [u.id, u.name]));
  return posts.map((p) => ({
    title: p.title,
    author: nameById.get(p.userId) ?? "unknown",
  }));
}

async function main() {
  const rows = await postsWithAuthors(fetch);
  console.log(rows.slice(0, 3));
}
