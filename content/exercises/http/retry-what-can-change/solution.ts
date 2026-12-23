type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Sleep = (ms: number) => Promise<void>;

function retryable(status: number): boolean {
  return status === 429 || (status >= 500 && status <= 599);
}

export async function getWithRetry(
  url: string,
  fetchFn: FetchFn,
  sleep: Sleep,
  delays = [500, 1000, 2000],
): Promise<Response> {
  let res = await fetchFn(url);
  for (const delay of delays) {
    if (!retryable(res.status)) break;
    await sleep(delay);
    res = await fetchFn(url);
  }
  return res;
}

async function main() {
  const wait = (ms: number) =>
    new Promise<void>((resolve) => setTimeout(resolve, ms));
  const url = "https://jsonplaceholder.typicode.com/todos/1";
  const res = await getWithRetry(url, fetch, wait);
  console.log(res.status, await res.json());
}
