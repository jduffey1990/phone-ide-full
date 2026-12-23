type User = { id: number; name: string; email: string; city: string };

export function parseUser(raw: unknown): User {
  throw new Error("TODO");
}

async function main() {
  const res = await fetch("https://jsonplaceholder.typicode.com/users");
  const users: unknown[] = await res.json();
  console.log(users.slice(0, 3).map(parseUser));
}
