export interface Person {
  name: string;
  age: number;
}

export function byAgeThenName(people: Person[]): Person[] {
  return people.toSorted((a, b) => a.age - b.age || a.name.localeCompare(b.name));
}
