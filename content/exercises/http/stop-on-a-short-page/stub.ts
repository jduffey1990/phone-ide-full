type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Comment = { id: number; body: string };

const BASE = "https://jsonplaceholder.typicode.com";

export async function allComments(
  fetchFn: FetchFn,
  perPage = 10,
): Promise<Comment[]> {
  throw new Error("TODO");
}

async function main() {
  const comments = await allComments(fetch, 100);
  console.log(comments.length, "comments");
}
