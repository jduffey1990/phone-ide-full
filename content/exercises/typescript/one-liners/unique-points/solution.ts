type Point = { x: number; y: number }

export function uniquePoints(points: Point[]): Point[] {
  const seen = new Map<string, Point>()
  for (const p of points) if (!seen.has(`${p.x},${p.y}`)) seen.set(`${p.x},${p.y}`, p)
  return [...seen.values()]
}
