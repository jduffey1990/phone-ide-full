type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Post = { id: number; title: string };

const BASE = "https://jsonplaceholder.typicode.com";

export async function postsByIds(
  ids: number[],
  fetchFn: FetchFn,
): Promise<Post[]> {
  if (ids.length === 0) return [];
  const params = new URLSearchParams();
  for (const id of ids) params.append("id", String(id));
  const res = await fetchFn(`${BASE}/posts?${params}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

async function main() {
  const posts = await postsByIds([3, 1, 7], fetch);
  console.log(posts.map((p) => `${p.id}: ${p.title}`));
}
