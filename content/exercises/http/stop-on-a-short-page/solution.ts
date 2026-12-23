type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Comment = { id: number; body: string };

const BASE = "https://jsonplaceholder.typicode.com";

export async function allComments(
  fetchFn: FetchFn,
  perPage = 10,
): Promise<Comment[]> {
  const comments: Comment[] = [];
  for (let page = 1; ; page++) {
    const res = await fetchFn(
      `${BASE}/comments?_page=${page}&_limit=${perPage}`,
    );
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const batch: Comment[] = await res.json();
    comments.push(...batch);
    if (batch.length < perPage) return comments;
  }
}

async function main() {
  const comments = await allComments(fetch, 100);
  console.log(comments.length, "comments");
}
