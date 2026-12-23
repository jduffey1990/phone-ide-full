export interface User {
  id: number;
  name: string;
  email: string;
}

export const defaults = { retries: 3, verbose: false, label: "main" };

export const DIRECTIONS = ["north", "east", "south", "west"] as const;

export const STATUS = { active: 1, paused: 2, closed: 3 } as const;

export type Kind = "click" | "focus";

export type StatusCode = (typeof STATUS)[keyof typeof STATUS];

export type ValueOf<T> = T[keyof T];
