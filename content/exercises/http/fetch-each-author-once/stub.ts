type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Post = { id: number; userId: number; title: string };
type User = { id: number; name: string };

const BASE = "https://jsonplaceholder.typicode.com";

async function getJson<T>(url: string, fetchFn: FetchFn): Promise<T> {
  const res = await fetchFn(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

export async function postsWithAuthors(
  posts: Post[],
  fetchFn: FetchFn,
): Promise<(Post & { author: string })[]> {
  throw new Error("TODO");
}

async function main() {
  const posts = await getJson<Post[]>(`${BASE}/posts?_limit=25`, fetch);
  const rows = await postsWithAuthors(posts, fetch);
  for (const row of rows.filter((_, i) => i % 8 === 0)) {
    console.log(row.author, "-", row.title.slice(0, 30));
  }
}
