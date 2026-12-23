{
const _ANY = Symbol("any return value")
const ret = (args: any, want: any): any => ({ args, want })
const inplace = (args: any, after: any): any => ({ args, want: _ANY, after })
const both = (args: any, want: any, after: any): any => ({ args, want, after })
const sat = (args: any, check: any): any => ({ args, check })
const fails = (args: any, throws: string): any => ({ args, throws })

function deepEqual(a: any, b: any): boolean {
  if (a === b) return true
  if (typeof a === "number" && typeof b === "number") return Number.isNaN(a) && Number.isNaN(b)
  if (typeof a !== "object" || typeof b !== "object" || a === null || b === null) return false
  if (Array.isArray(a) || Array.isArray(b)) {
    return Array.isArray(a) && Array.isArray(b) && a.length === b.length && a.every((x: any, i: number) => deepEqual(x, b[i]))
  }
  if (a instanceof Date || b instanceof Date) return a instanceof Date && b instanceof Date && a.getTime() === b.getTime()
  if (a instanceof Map || b instanceof Map) {
    if (!(a instanceof Map && b instanceof Map) || a.size !== b.size) return false
    return [...a].every(([key, value]) => b.has(key) && deepEqual(value, b.get(key)))
  }
  if (a instanceof Set || b instanceof Set) {
    if (!(a instanceof Set && b instanceof Set) || a.size !== b.size) return false
    return [...a].every((value) => b.has(value))
  }
  if (a instanceof Error || b instanceof Error) return a instanceof Error && b instanceof Error && a.name === b.name && a.message === b.message
  const keys = Object.keys(a)
  return keys.length === Object.keys(b).length && keys.every((k) => Object.prototype.hasOwnProperty.call(b, k) && deepEqual(a[k], b[k]))
}

function _clone(value: any): any {
  if (Array.isArray(value)) return value.map(_clone)
  if (value instanceof Date) return new Date(value.getTime())
  if (value instanceof Map) return new Map([...value].map(([k, v]) => [_clone(k), _clone(v)]))
  if (value instanceof Set) return new Set([...value].map(_clone))
  if (value && typeof value === "object" && Object.getPrototypeOf(value) === Object.prototype) {
    return Object.fromEntries(Object.entries(value).map(([k, v]) => [k, _clone(v)]))
  }
  return value
}

async function _run(fn: any, c: any, fresh = false) {
  const args = typeof c.args === "function" ? c.args() : _clone(c.args)
  const first = args[0]
  const start = Date.now()
  if (c.throws !== undefined) {
    await expect((async () => fn(...args))()).rejects.toThrow(c.throws)
    return
  }
  const got = await fn(...args)
  const ms = Date.now() - start
  if (c.check) expect(c.check(got, args, ms) ? true : got).toBe(true)
  else if (c.want !== _ANY) expect(deepEqual(got, c.want) ? c.want : got).toEqual(c.want)
  if ("after" in c) expect(deepEqual(args[0], c.after) ? c.after : args[0]).toEqual(c.after)
  if (fresh) expect(got === first).toBe(false)
}

const repeat = (times: number, testCase: Case): Case[] => Array.from({ length: times }, () => testCase);
const utc = (iso: string) => new Date(iso);
const later = <T>(ms: number, value: T): Promise<T> => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const laterFail = (ms: number, message: string): Promise<never> =>
  new Promise((_, reject) => setTimeout(() => reject(new Error(message)), ms));

test("rollDie", async () => {
  for (const c of repeat(60, sat([], (got) => Number.isInteger(got) && got >= 1 && got <= 6)) as any[]) await _run(rollDie, c)
})

test("randomBetween", async () => {
  for (const c of [...repeat(60, sat([3, 5], (got) => [3, 4, 5].includes(got))), sat([7, 7], (got) => got === 7), ...repeat(20, sat([-1, 0], (got) => got === -1 || got === 0))] as any[]) await _run(randomBetween, c)
})

test("pick", async () => {
  for (const c of [...repeat(40, sat([["a", "b", "c"]], (got) => ["a", "b", "c"].includes(got))), sat([["solo"]], (got) => got === "solo")] as any[]) await _run(pick, c)
})
}
