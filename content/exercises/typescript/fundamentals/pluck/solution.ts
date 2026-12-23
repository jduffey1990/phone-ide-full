export type Pluck = <T, K extends keyof T>(obj: T, key: K) => T[K];
