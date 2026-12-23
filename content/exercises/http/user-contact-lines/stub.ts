type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type User = { id: number; name: string; email: string };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function userContactLines(fetchFn: FetchFn): Promise<string[]> {
  throw new Error("TODO");
}

async function main() {
  for (const line of await userContactLines(fetch)) console.log(line);
}
