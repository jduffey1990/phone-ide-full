type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Page = { count: number; results: { name: string }[] };

const BASE = "https://api.test/entries";

export async function allNames(
  fetchFn: FetchFn,
  pageSize = 100,
): Promise<string[]> {
  async function page(offset: number): Promise<Page> {
    const res = await fetchFn(`${BASE}?limit=${pageSize}&offset=${offset}`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  }

  const first = await page(0);
  const offsets: number[] = [];
  for (let o = pageSize; o < first.count; o += pageSize) offsets.push(o);
  const rest = await Promise.all(offsets.map(page));
  return [first, ...rest].flatMap((p) => p.results.map((item) => item.name));
}

const COMMENTS = "https://jsonplaceholder.typicode.com/comments";
const TOTAL = 500;

async function commentPages(url: string): Promise<Response> {
  const query = new URL(url).searchParams;
  const res = await fetch(
    `${COMMENTS}?_start=${query.get("offset")}&_limit=${query.get("limit")}`,
  );
  const page = { count: TOTAL, results: await res.json() };
  return new Response(JSON.stringify(page), { status: res.status });
}

async function main() {
  const names = await allNames(commentPages, 100);
  console.log(
    names.length,
    "names, first:",
    names[0],
    "/ last:",
    names[names.length - 1],
  );
}
