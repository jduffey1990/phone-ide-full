type Params = Record<string, string | number>;

export function withParams(url: string, params: Params): string {
  const parsed = new URL(url);
  for (const [key, value] of Object.entries(params)) {
    parsed.searchParams.set(key, String(value));
  }
  return parsed.toString();
}

async function main() {
  const url = withParams(
    "https://jsonplaceholder.typicode.com/posts?userId=1",
    { _limit: 3 },
  );
  console.log(url);
  const res = await fetch(url);
  for (const post of await res.json()) {
    console.log(post.id, post.title.slice(0, 40));
  }
}
