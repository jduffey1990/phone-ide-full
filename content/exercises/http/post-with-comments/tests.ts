const _API = "https://jsonplaceholder.typicode.com";

// A fake fetch: routes maps a path to its JSON. Records every path asked for.
function _fake(routes: Record<string, unknown>) {
  const calls: string[] = [];
  const fetchFn = async (url: string) => {
    if (!url.startsWith(_API)) throw new Error(`unexpected URL ${url}`);
    const path = url.slice(_API.length);
    calls.push(path);
    if (!(path in routes)) throw new Error(`unexpected request for ${path}`);
    return new Response(JSON.stringify(routes[path]), { status: 200 });
  };
  return { fetchFn, calls };
}

function _routes(postId: number, comments: unknown[]) {
  return {
    [`/posts/${postId}`]: { id: postId, userId: 4, title: "t", body: "b" },
    [`/posts/${postId}/comments`]: comments,
  };
}

test("The post keeps every field it came with", async () => {
  const { fetchFn } = _fake(_routes(1, []));
  const { comments: _ignored, ...rest } = await postWithComments(fetchFn, 1);
  expect(rest).toEqual({ id: 1, userId: 4, title: "t", body: "b" });
});

test("Each comment keeps id, name, email and body, in the order the API sends them", async () => {
  const { fetchFn } = _fake(
    _routes(1, [
      { id: 11, name: "n2", email: "e2", body: "b2" },
      { id: 10, name: "n1", email: "e1", body: "b1" },
    ]),
  );
  const post = await postWithComments(fetchFn, 1);
  expect(post.comments).toEqual([
    { id: 11, name: "n2", email: "e2", body: "b2" },
    { id: 10, name: "n1", email: "e1", body: "b1" },
  ]);
});

test("The postId on a comment is dropped", async () => {
  const { fetchFn } = _fake(_routes(1, [{ postId: 1, id: 10, name: "n", email: "e", body: "b" }]));
  const post = await postWithComments(fetchFn, 1);
  expect(post.comments).toEqual([{ id: 10, name: "n", email: "e", body: "b" }]);
});

test("A field nobody planned for is dropped too", async () => {
  const { fetchFn } = _fake(_routes(1, [{ postId: 1, id: 10, name: "n", email: "e", body: "b", likes: 3 }]));
  const post = await postWithComments(fetchFn, 1);
  expect(post.comments).toEqual([{ id: 10, name: "n", email: "e", body: "b" }]);
});

test("No comments gives an empty list, not a missing field", async () => {
  const { fetchFn } = _fake(_routes(2, []));
  const post = await postWithComments(fetchFn, 2);
  expect(post.comments).toEqual([]);
});

test("The post and its nested comments are the only two requests", async () => {
  const { fetchFn, calls } = _fake(_routes(6, []));
  await postWithComments(fetchFn, 6);
  expect([...calls].sort()).toEqual(["/posts/6", "/posts/6/comments"]);
});
