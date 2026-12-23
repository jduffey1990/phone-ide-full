export interface User {
  name: string;
  age: number;
  address?: { city: string };
}

export interface Account {
  id: number;
  email: string;
  password: string;
}

export function describe(user: User): string {
  const { name, age } = user;
  return `${name} (${age})`;
}

export function withoutPassword(account: Account): Omit<Account, "password"> {
  const { password, ...rest } = account;
  return rest;
}
