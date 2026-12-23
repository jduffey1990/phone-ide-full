type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Post = { id: number; userId: number; title: string };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function numberedPostTitles(
  fetchFn: FetchFn,
  userId: number,
): Promise<string[]> {
  const res = await fetchFn(`${API_URL}/posts?userId=${userId}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const posts: Post[] = await res.json();
  return posts.map(
    (post, i) =>
      `The title for user ${userId}'s post ${i + 1} is ${post.title}`,
  );
}

async function main() {
  for (const line of await numberedPostTitles(fetch, 5)) console.log(line);
}
