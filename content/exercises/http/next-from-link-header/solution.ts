const SAMPLE =
  '<https://jsonplaceholder.typicode.com/posts?_page=2&_limit=3>; rel="next", ' +
  '<https://jsonplaceholder.typicode.com/posts?_page=34&_limit=3>; rel="last"';

const LINK = /<([^>]*)>\s*;\s*rel="([^"]*)"/g;

export function nextLink(header: string | null): string | null {
  for (const match of (header ?? "").matchAll(LINK)) {
    if (match[2].split(/\s+/).includes("next")) return match[1];
  }
  return null;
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
