// A fake /users/<id> endpoint. Records ids asked for and the peak in flight.
function _fakeUsers() {
  const state = { asked: [] as number[], inFlight: 0, peak: 0 };
  const fetchFn = async (url: string) => {
    const userId = Number(url.split("/").pop());
    state.asked.push(userId);
    state.inFlight++;
    state.peak = Math.max(state.peak, state.inFlight);
    await null;
    state.inFlight--;
    return new Response(JSON.stringify({ id: userId, name: `User ${userId}` }));
  };
  return { fetchFn, state };
}

function _makePosts(userIds: number[]) {
  return userIds.map((userId, i) => ({ id: i + 1, userId, title: `post ${i + 1}` }));
}

test("each post gets its author's name, in the original order", async () => {
  const { fetchFn } = _fakeUsers();
  const result = await postsWithAuthors(_makePosts([2, 1, 2]), fetchFn);
  expect(result.map((p) => [p.id, p.author])).toEqual([
    [1, "User 2"],
    [2, "User 1"],
    [3, "User 2"],
  ]);
});

test("ten posts by two users make two requests", async () => {
  const { fetchFn, state } = _fakeUsers();
  await postsWithAuthors(_makePosts([1, 1, 2, 1, 2, 2, 1, 1, 2, 1]), fetchFn);
  expect([...state.asked].sort()).toEqual([1, 2]);
});

test("the user requests run at the same time", async () => {
  const { fetchFn, state } = _fakeUsers();
  await postsWithAuthors(_makePosts([1, 2, 3, 1]), fetchFn);
  expect(state.peak).toBe(3);
});

test("each result keeps the post's own fields", async () => {
  const { fetchFn } = _fakeUsers();
  expect(await postsWithAuthors(_makePosts([1]), fetchFn)).toEqual([
    { id: 1, userId: 1, title: "post 1", author: "User 1" },
  ]);
});

test("the posts passed in are not changed", async () => {
  const { fetchFn } = _fakeUsers();
  const posts = _makePosts([1]);
  await postsWithAuthors(posts, fetchFn);
  expect(posts).toEqual([{ id: 1, userId: 1, title: "post 1" }]);
});
