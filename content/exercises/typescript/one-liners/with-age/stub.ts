export interface User {
  name: string;
  age: number;
  address?: { city: string };
}

export function withAge(user: User, age: number): User {
  throw new Error("TODO")
}
