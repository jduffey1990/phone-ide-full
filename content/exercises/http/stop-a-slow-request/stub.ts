type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;

const BASE = "https://jsonplaceholder.typicode.com";

export async function getWithTimeout(
  url: string,
  fetchFn: FetchFn,
  ms: number,
): Promise<unknown> {
  throw new Error("TODO");
}

async function main() {
  console.log(await getWithTimeout(`${BASE}/todos/1`, fetch, 5000));
  await getWithTimeout(`${BASE}/photos`, fetch, 1).catch((e) =>
    console.log(e.message),
  );
}
