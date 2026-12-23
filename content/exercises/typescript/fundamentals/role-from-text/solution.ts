const Role = { Admin: "admin", Editor: "editor", Viewer: "viewer" } as const
type Role = (typeof Role)[keyof typeof Role]

export function parseRole(text: string): Role {
  const roles: readonly string[] = Object.values(Role)
  if (!roles.includes(text)) throw new Error(`unknown role: ${text}`)
  return text as Role
}
