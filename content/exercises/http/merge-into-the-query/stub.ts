type Params = Record<string, string | number>;

export function withParams(url: string, params: Params): string {
  throw new Error("TODO");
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
