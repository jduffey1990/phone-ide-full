type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Comment = { id: number; name: string; email: string; body: string };
type Post = { id: number; title: string; body: string };
type PostWithComments = Post & { comments: Comment[] };

const API_URL = "https://jsonplaceholder.typicode.com";

async function getJson(fetchFn: FetchFn, url: string) {
  const res = await fetchFn(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

export async function postWithComments(
  fetchFn: FetchFn,
  postId: number,
): Promise<PostWithComments> {
  const post: Post = await getJson(fetchFn, `${API_URL}/posts/${postId}`);
  const comments: Comment[] = await getJson(
    fetchFn,
    `${API_URL}/posts/${postId}/comments`,
  );
  return {
    ...post,
    comments: comments.map(({ id, name, email, body }) => ({
      id,
      name,
      email,
      body,
    })),
  };
}

async function main() {
  console.log(JSON.stringify(await postWithComments(fetch, 1), null, 2));
}
