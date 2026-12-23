export function withoutVowels(text: string): string {
  return text.replace(/[aeiou]/gi, "");
}

export function camelToSnake(name: string): string {
  return name.replace(/[A-Z]/g, (letter) => "_" + letter.toLowerCase());
}

export function lettersAndDigits(text: string): string {
  return text.toLowerCase().replace(/[^a-z0-9]/g, "");
}
