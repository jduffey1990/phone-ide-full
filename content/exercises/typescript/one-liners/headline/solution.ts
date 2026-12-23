export function headline(title: string): string {
  return title.split(" ").map((word) => word.charAt(0).toUpperCase() + word.slice(1)).join(" ");
}
