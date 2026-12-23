type User = { id: number; name: string; email: string; city: string };

function need(obj: any, key: string, kind: string, path: string): any {
  const value = typeof obj === "object" && obj !== null ? obj[key] : undefined;
  if (value === null || typeof value !== kind) {
    throw new Error(`${path} should be ${kind}, got ${JSON.stringify(value)}`);
  }
  return value;
}

export function parseUser(raw: unknown): User {
  const address = need(raw, "address", "object", "address");
  return {
    id: need(raw, "id", "number", "id"),
    name: need(raw, "name", "string", "name"),
    email: need(raw, "email", "string", "email"),
    city: need(address, "city", "string", "address.city"),
  };
}

async function main() {
  const res = await fetch("https://jsonplaceholder.typicode.com/users");
  const users: unknown[] = await res.json();
  console.log(users.slice(0, 3).map(parseUser));
}
