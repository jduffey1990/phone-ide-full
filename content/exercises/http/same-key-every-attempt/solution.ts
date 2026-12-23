type Order = { id?: number; title: string };
type Post = (
  url: string,
  body: Order,
  headers: Record<string, string>,
) => Promise<Order>;

const ORDERS_URL = "https://jsonplaceholder.typicode.com/posts";

function isTimeout(err: unknown): boolean {
  return err instanceof Error && err.name === "TimeoutError";
}

export async function createOrder(
  order: Order,
  post: Post,
  newKey: () => string,
  attempts = 3,
): Promise<Order> {
  const headers = { "Idempotency-Key": newKey() };
  for (let attempt = 1; ; attempt++) {
    try {
      return await post(ORDERS_URL, order, headers);
    } catch (err) {
      if (!isTimeout(err) || attempt === attempts) throw err;
    }
  }
}

async function main() {
  const post: Post = async (url, body, headers) => {
    const res = await fetch(url, {
      method: "POST",
      headers: { ...headers, "Content-Type": "application/json" },
      body: JSON.stringify(body),
      signal: AbortSignal.timeout(5000),
    });
    return res.json();
  };
  const newKey = () => crypto.randomUUID();
  console.log(await createOrder({ title: "1 x tea" }, post, newKey));
}
