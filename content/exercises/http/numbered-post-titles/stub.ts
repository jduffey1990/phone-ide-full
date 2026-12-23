type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Post = { id: number; userId: number; title: string };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function numberedPostTitles(
  fetchFn: FetchFn,
  userId: number,
): Promise<string[]> {
  throw new Error("TODO");
}

async function main() {
  for (const line of await numberedPostTitles(fetch, 5)) console.log(line);
}
