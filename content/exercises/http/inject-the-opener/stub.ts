type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;

export async function getJson(
  url: string,
  fetchFn: FetchFn = fetch,
): Promise<unknown> {
  throw new Error("TODO");
}

async function main() {
  console.log(await getJson("https://jsonplaceholder.typicode.com/users/1"));
}
