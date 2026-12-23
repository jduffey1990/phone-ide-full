export interface User {
  id: number;
  name: string;
  email: string;
  password: string;
}

export interface Config {
  host?: string;
  port?: number;
}

export type Color = "red" | "orange" | "pink" | "black" | "white";

export function makeUser(name: string, email: string): User {
  return { id: 1, name, email, password: "" };
}

export async function fetchUser(id: number): Promise<User> {
  return { id, name: "ann", email: "a@x.io", password: "" };
}

export type Scores = Record<string, number>;

export type ColorFlags = Record<Color, boolean>;
