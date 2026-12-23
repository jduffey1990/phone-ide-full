export function removeKey(cart: Record<string, number>, item: string): void {
  delete cart[item];
}
