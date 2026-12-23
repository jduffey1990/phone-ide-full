type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Page = { count: number; results: { name: string }[] };

const BASE = "https://api.test/entries";

export async function allNames(
  fetchFn: FetchFn,
  pageSize = 100,
): Promise<string[]> {
  throw new Error("TODO");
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
