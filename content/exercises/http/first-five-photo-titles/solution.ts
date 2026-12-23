type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;
type Photo = { id: number; title: string };

const API_URL = "https://jsonplaceholder.typicode.com";

export async function albumPreview(
  fetchFn: FetchFn,
  albumId: number,
): Promise<[number, string[]]> {
  const res = await fetchFn(`${API_URL}/photos?albumId=${albumId}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const photos: Photo[] = await res.json();
  return [photos.length, photos.slice(0, 5).map((p) => p.title)];
}

async function main() {
  const [count, titles] = await albumPreview(fetch, 3);
  console.log(`Album 3 has ${count} photos:`);
  for (const title of titles) console.log(`  - ${title}`);
}
