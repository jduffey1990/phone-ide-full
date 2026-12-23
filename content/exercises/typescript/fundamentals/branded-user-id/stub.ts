type UserId = string & { readonly __brand: "UserId" }

export function toUserId(raw: string): UserId {
  return raw as UserId
}
