type FetchFn = (url: string, init?: RequestInit) => Promise<Response>;

const BASE = "https://jsonplaceholder.typicode.com";

export async function getWithTimeout(
  url: string,
  fetchFn: FetchFn,
  ms: number,
): Promise<unknown> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), ms);
  try {
    const res = await fetchFn(url, { signal: controller.signal });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } catch (err) {
    if (controller.signal.aborted) throw new Error(`timed out after ${ms}ms`);
    throw err;
  } finally {
    clearTimeout(timer);
  }
}

async function main() {
  console.log(await getWithTimeout(`${BASE}/todos/1`, fetch, 5000));
  await getWithTimeout(`${BASE}/photos`, fetch, 1).catch((e) =>
    console.log(e.message),
  );
}
