type Order = { id: number; skus: string[] }
type Row = { orderId: number; sku: string }

export function rows(orders: Order[]): Row[] {
  return []
}
