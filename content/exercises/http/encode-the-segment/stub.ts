export function userUrl(userId: string): string {
  throw new Error("TODO");
}

async function main() {
  const res = await fetch(userUrl("1"));
  const user = await res.json();
  console.log(user.name, user.email);
}
