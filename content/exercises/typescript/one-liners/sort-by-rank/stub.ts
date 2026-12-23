type Ticket = { id: number; priority: string }

const RANK: Record<string, number> = { high: 0, medium: 1, low: 2 }

export function byPriority(tickets: Ticket[]): Ticket[] {
  return tickets
}
