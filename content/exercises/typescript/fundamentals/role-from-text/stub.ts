const Role = { Admin: "admin", Editor: "editor", Viewer: "viewer" } as const
type Role = (typeof Role)[keyof typeof Role]

export function parseRole(text: string): Role {
  return text as Role
}
