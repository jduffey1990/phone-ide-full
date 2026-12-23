type Params = Record<string, string | number | null | undefined>;

export function buildUrl(base: string, params: Params): string {
  const query = new URLSearchParams();
  for (const [key, value] of Object.entries(params)) {
    if (value === null || value === undefined) continue;
    query.append(key, String(value));
  }
  const text = query.toString();
  return text === "" ? base : `${base}?${text}`;
}

async function main() {
  const url = buildUrl("https://jsonplaceholder.typicode.com/posts", {
    userId: 1,
    _limit: 3,
    q: null,
  });
  console.log(url);
  const res = await fetch(url);
  for (const post of await res.json()) {
    console.log(post.id, post.title.slice(0, 40));
  }
}
