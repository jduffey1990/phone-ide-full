export function waitBeforeRetry(
  res: Response,
  attempt: number,
  base = 0.5,
  cap = 30,
): number {
  const hint = res.headers.get("Retry-After");
  const wait =
    hint !== null && /^\d+$/.test(hint.trim())
      ? Number(hint)
      : base * 2 ** attempt;
  return Math.min(wait, cap);
}

function sample(status: number, headers: Record<string, string>): Response {
  return new Response(null, { status, headers });
}

async function main() {
  console.log(waitBeforeRetry(sample(429, { "Retry-After": "7" }), 0));
  console.log(waitBeforeRetry(sample(503, { "retry-after": "120" }), 0));
  console.log(waitBeforeRetry(sample(503, {}), 3));
}
