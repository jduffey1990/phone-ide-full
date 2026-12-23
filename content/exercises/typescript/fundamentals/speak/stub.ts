export interface Cat {
  meow(): string;
}

export interface Dog {
  bark(): string;
}

export function speak(pet: Cat | Dog): string {
  throw new Error("TODO")
}
