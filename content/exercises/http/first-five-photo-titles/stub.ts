type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Photo = { id: number; title: string };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function albumPreview(
  fetchFn: FetchFn,
  albumId: number,
): Promise<[number, string[]]> {
  throw new Error("TODO");
}

async function main() {
  const [count, titles] = await albumPreview(fetch, 3);
  console.log(`Album 3 has ${count} photos:`);
  for (const title of titles) console.log(`  - ${title}`);
}
