export interface Person {
  name: string;
  age: number;
}

export function ordered(nums: number[]): number[] {
  return nums.toSorted((a, b) => a - b);
}

export function highToLow(scores: number[]): number[] {
  return scores.toSorted((a, b) => b - a);
}

export function youngestFirst(people: Person[]): Person[] {
  return people.toSorted((a, b) => a.age - b.age);
}
