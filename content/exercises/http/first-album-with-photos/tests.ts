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

function _routes() {
  return {
    "/users?id=2": [{ id: 2, name: "Ervin" }],
    "/albums?userId=2": [
      { userId: 2, id: 11, title: "first" },
      { userId: 2, id: 12, title: "second" },
    ],
    "/photos?albumId=11": [
      { albumId: 11, id: 101, title: "p1", url: "u1", thumbnailUrl: "t1" },
      { albumId: 11, id: 102, title: "p2", url: "u2", thumbnailUrl: "t2" },
    ],
    "/photos?albumId=12": [{ albumId: 12, id: 201, title: "other", url: "u", thumbnailUrl: "t" }],
  };
}

test("The photos request uses the id from the albums response, not the user id", async () => {
  const { fetchFn, calls } = _fake(_routes());
  await firstAlbumWithPhotos(fetchFn, 2);
  expect(calls.filter((c) => c.startsWith("/photos"))).toEqual(["/photos?albumId=11"]);
});

test("The photos request is sent after the albums response", async () => {
  const { fetchFn, calls } = _fake(_routes());
  await firstAlbumWithPhotos(fetchFn, 2);
  expect(calls.indexOf("/albums?userId=2") < calls.indexOf("/photos?albumId=11")).toBe(true);
});

test("The album returned is the first one, with its own fields", async () => {
  const { fetchFn } = _fake(_routes());
  const [, album] = await firstAlbumWithPhotos(fetchFn, 2);
  expect([album.id, album.title]).toEqual([11, "first"]);
});

test("Each photo keeps id, title, url and thumbnailUrl only", async () => {
  const { fetchFn } = _fake(_routes());
  const [, album] = await firstAlbumWithPhotos(fetchFn, 2);
  expect(album.photos).toEqual([
    { id: 101, title: "p1", url: "u1", thumbnailUrl: "t1" },
    { id: 102, title: "p2", url: "u2", thumbnailUrl: "t2" },
  ]);
});

test("The users list comes back as the API sent it", async () => {
  const { fetchFn } = _fake(_routes());
  const [users] = await firstAlbumWithPhotos(fetchFn, 2);
  expect(users).toEqual([{ id: 2, name: "Ervin" }]);
});

test("An album with no photos gets an empty list", async () => {
  const { fetchFn } = _fake({
    "/users?id=3": [{ id: 3, name: "Clementine" }],
    "/albums?userId=3": [{ userId: 3, id: 21, title: "empty" }],
    "/photos?albumId=21": [],
  });
  const [, album] = await firstAlbumWithPhotos(fetchFn, 3);
  expect(album.photos).toEqual([]);
});
