type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Sleep = (ms: number) => Promise<void>;

export async function getWithRetry(
  url: string,
  fetchFn: FetchFn,
  sleep: Sleep,
  delays = [500, 1000, 2000],
): Promise<Response> {
  throw new Error("TODO");
}

async function main() {
  const wait = (ms: number) =>
    new Promise<void>((resolve) => setTimeout(resolve, ms));
  const url = "https://jsonplaceholder.typicode.com/todos/1";
  const res = await getWithRetry(url, fetch, wait);
  console.log(res.status, await res.json());
}
