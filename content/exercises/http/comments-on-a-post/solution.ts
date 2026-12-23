type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Comment = { id: number; postId: number; name: string };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function commentsOnPost(
  fetchFn: FetchFn,
  postId: number,
): Promise<[number, string[]]> {
  const res = await fetchFn(`${API_URL}/comments?postId=${postId}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const comments: Comment[] = await res.json();
  return [comments.length, comments.map((c) => c.name)];
}

async function main() {
  const [count, names] = await commentsOnPost(fetch, 1);
  console.log(`post 1 has ${count} comments`);
  for (const name of names) console.log(`  - ${name}`);
}
