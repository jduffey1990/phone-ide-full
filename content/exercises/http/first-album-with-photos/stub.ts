type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type User = { id: number; name: string };
type Photo = { id: number; title: string; url: string; thumbnailUrl: string };
type Album = { id: number; userId: number; title: string };
type AlbumWithPhotos = Album & { photos: Photo[] };

const API_URL = "https://jsonplaceholder.typicode.com";

async function getJson(fetchFn: FetchFn, url: string) {
  const res = await fetchFn(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

export async function firstAlbumWithPhotos(
  fetchFn: FetchFn,
  userId: number,
): Promise<[User[], AlbumWithPhotos]> {
  throw new Error("TODO");
}

async function main() {
  const [users, album] = await firstAlbumWithPhotos(fetch, 2);
  console.log(JSON.stringify(users, null, 2));
  console.log(JSON.stringify(album, null, 1));
}
