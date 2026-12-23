export interface User {
  name: string;
  age: number;
  address?: { city: string };
}

export function cityOf(user: User): string | undefined {
  return user.address?.city;
}
