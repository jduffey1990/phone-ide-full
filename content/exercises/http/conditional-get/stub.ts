type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;

export class EtagCache {
  fetchFn: FetchFn;
  entries = new Map<string, { etag: string; body: unknown }>();

  constructor(fetchFn: FetchFn) {
    this.fetchFn = fetchFn;
  }

  async get(url: string): Promise<unknown> {
    throw new Error("TODO");
  }
}

async function main() {
  const cache = new EtagCache(fetch);
  const url = "https://jsonplaceholder.typicode.com/todos/1";
  console.log(await cache.get(url));
  console.log(await cache.get(url));
}
