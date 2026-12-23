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
  throw new Error("TODO")
}

export function withoutPassword(account: Account): Omit<Account, "password"> {
  throw new Error("TODO")
}
