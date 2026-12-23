type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Page = { next: string | null; results: { name: string }[] };

export async function allNames(
  url: string,
  fetchFn: FetchFn,
): Promise<string[]> {
  const names: string[] = [];
  let next: string | null = url;
  while (next !== null) {
    const res = await fetchFn(next);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const page: Page = await res.json();
    for (const item of page.results) names.push(item.name);
    next = page.next;
  }
  return names;
}

const COMMENTS = "https://jsonplaceholder.typicode.com/comments";
const TOTAL = 500;

async function commentPages(url: string): Promise<Response> {
  const query = new URL(url).searchParams;
  const limit = Number(query.get("_limit"));
  const following = Number(query.get("_start")) + limit;
  const res = await fetch(url);
  const page = {
    results: await res.json(),
    next:
      following < TOTAL
        ? `${COMMENTS}?_start=${following}&_limit=${limit}`
        : null,
  };
  return new Response(JSON.stringify(page), { status: res.status });
}

async function main() {
  const names = await allNames(`${COMMENTS}?_start=485&_limit=5`, commentPages);
  console.log(names.length, "names, last:", names[names.length - 1]);
}
