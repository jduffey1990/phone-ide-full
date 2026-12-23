export type Longest = <T extends { length: number }>(a: T, b: T) => T;

export type MapFn = <T, U>(items: T[], fn: (item: T) => U) => U[];
