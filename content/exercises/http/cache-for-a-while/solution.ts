type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;

export class TtlCache {
  fetchFn: FetchFn;
  ttl: number;
  clock: () => number;
  entries = new Map<string, { storedAt: number; value: unknown }>();

  constructor(fetchFn: FetchFn, ttl: number, clock: () => number) {
    this.fetchFn = fetchFn;
    this.ttl = ttl;
    this.clock = clock;
  }

  async get(url: string): Promise<unknown> {
    const entry = this.entries.get(url);
    if (entry !== undefined && this.clock() - entry.storedAt < this.ttl) {
      return entry.value;
    }
    const res = await this.fetchFn(url);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const value: unknown = await res.json();
    this.entries.set(url, { storedAt: this.clock(), value });
    return value;
  }
}

async function main() {
  const cache = new TtlCache(fetch, 60_000, () => performance.now());
  const url = "https://jsonplaceholder.typicode.com/todos/1";
  for (let i = 0; i < 3; i++) {
    const start = performance.now();
    const todo = await cache.get(url);
    console.log(`${Math.round(performance.now() - start)} ms`, todo);
  }
}
