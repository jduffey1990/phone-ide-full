type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;

export async function getJson(
  url: string,
  fetchFn: FetchFn = fetch,
): Promise<unknown> {
  const res = await fetchFn(url);
  return res.json();
}

async function main() {
  console.log(await getJson("https://jsonplaceholder.typicode.com/users/1"));
}
