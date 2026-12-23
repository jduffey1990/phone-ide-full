type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Comment = { id: number; postId: number; name: string };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function commentsOnPost(
  fetchFn: FetchFn,
  postId: number,
): Promise<[number, string[]]> {
  throw new Error("TODO");
}

async function main() {
  const [count, names] = await commentsOnPost(fetch, 1);
  console.log(`post 1 has ${count} comments`);
  for (const name of names) console.log(`  - ${name}`);
}
