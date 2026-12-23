export function keyValuePairs(text: string): string[][] {
  return [...text.matchAll(/(\w+)=(\w+)/g)].map((match) => [match[1], match[2]]);
}
