type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Todo = { id: number; completed: boolean };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function todoSummary(fetchFn: FetchFn): Promise<string> {
  throw new Error("TODO");
}

async function main() {
  console.log(await todoSummary(fetch));
}
