type Api = {
  user(id: number): Promise<{ name: string }>
  posts(id: number): Promise<string[]>
}

export async function loadProfile(id: number, api: Api): Promise<{ name: string; posts: string[] }> {
  const [user, posts] = await Promise.all([api.user(id), api.posts(id)])
  return { name: user.name, posts }
}
