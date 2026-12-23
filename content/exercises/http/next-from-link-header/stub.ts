const SAMPLE =
  '<https://jsonplaceholder.typicode.com/posts?_page=2&_limit=3>; rel="next", ' +
  '<https://jsonplaceholder.typicode.com/posts?_page=34&_limit=3>; rel="last"';

export function nextLink(header: string | null): string | null {
  throw new Error("TODO");
}

async function main() {
  const first = await fetch(
    "https://jsonplaceholder.typicode.com/posts?_page=1&_limit=3",
  );
  const url = nextLink(first.headers.get("Link") ?? SAMPLE);
  console.log("next page:", url);
  if (url === null) return;
  const res = await fetch(url);
  for (const post of await res.json()) {
    console.log(post.id, post.title.slice(0, 40));
  }
}
