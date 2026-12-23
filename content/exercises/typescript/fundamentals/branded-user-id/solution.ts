type UserId = string & { readonly __brand: "UserId" }

export function toUserId(raw: string): UserId {
  if (!/^u_[a-z0-9]{6}$/.test(raw)) throw new Error(`not a user id: ${raw}`)
  return raw as UserId
}
