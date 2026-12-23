export function userUrl(userId: string): string {
  return `https://jsonplaceholder.typicode.com/users/${encodeURIComponent(userId)}`;
}

async function main() {
  const res = await fetch(userUrl("1"));
  const user = await res.json();
  console.log(user.name, user.email);
}
