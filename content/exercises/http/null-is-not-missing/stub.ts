type User = {
  name: string;
  email: string;
  company?: { name: string } | null;
};
type UserCard = { name: string; email: string; company: string };

export function userCard(user: User): UserCard {
  throw new Error("TODO");
}

async function main() {
  const res = await fetch("https://jsonplaceholder.typicode.com/users/1");
  console.log(userCard(await res.json()));
}
