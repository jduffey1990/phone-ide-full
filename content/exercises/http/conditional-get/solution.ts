type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;

export class EtagCache {
  fetchFn: FetchFn;
  entries = new Map<string, { etag: string; body: unknown }>();

  constructor(fetchFn: FetchFn) {
    this.fetchFn = fetchFn;
  }

  async get(url: string): Promise<unknown> {
    const stored = this.entries.get(url);
    const headers: Record<string, string> = {};
    if (stored) headers["If-None-Match"] = stored.etag;
    const res = await this.fetchFn(url, { headers });
    if (res.status === 304 && stored) return stored.body;
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const body: unknown = await res.json();
    const etag = res.headers.get("ETag");
    if (etag !== null) this.entries.set(url, { etag, body });
    return body;
  }
}

async function main() {
  const cache = new EtagCache(fetch);
  const url = "https://jsonplaceholder.typicode.com/todos/1";
  console.log(await cache.get(url));
  console.log(await cache.get(url));
}
