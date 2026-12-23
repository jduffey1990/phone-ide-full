type GetStatus = (url: string) => Promise<number>;

export async function fetchAll(
  urls: string[],
  getStatus: GetStatus,
): Promise<[string, number | null][]> {
  async function fetchOne(url: string): Promise<[string, number | null]> {
    try {
      return [url, await getStatus(url)];
    } catch {
      return [url, null];
    }
  }
  return Promise.all(urls.map(fetchOne));
}

async function statusOf(url: string): Promise<number> {
  const res = await fetch(url);
  return res.status;
}

async function main() {
  const urls = [
    "https://jsonplaceholder.typicode.com/todos/1",
    "https://jsonplaceholder.typicode.com/todos/99999",
  ];
  console.log(await fetchAll(urls, statusOf));
}
