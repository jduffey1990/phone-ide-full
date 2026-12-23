type Point = { x: number; y: number }

export function uniquePoints(points: Point[]): Point[] {
  return [...new Set(points)]
}
