export function caesarCipher(s: string, shift: number): string {
  const offset = ((shift % 26) + 26) % 26;
  const out: string[] = [];
  for (const ch of s) {
    const code = ch.charCodeAt(0);
    const base =
      code >= 65 && code <= 90 ? 65 : code >= 97 && code <= 122 ? 97 : -1;
    out.push(
      base === -1
        ? ch
        : String.fromCharCode(base + ((code - base + offset) % 26)),
    );
  }
  return out.join("");
}
