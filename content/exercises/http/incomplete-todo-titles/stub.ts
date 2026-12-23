type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Todo = { id: number; title: string; completed: boolean };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function incompleteTodoTitles(
  fetchFn: FetchFn,
  userId: number,
): Promise<string[]> {
  throw new Error("TODO");
}

async function main() {
  const titles = await incompleteTodoTitles(fetch, 1);
  console.log(`User 1 has ${titles.length} incomplete todos:`);
  for (const title of titles) console.log(`  - ${title}`);
}
