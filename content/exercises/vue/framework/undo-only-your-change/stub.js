async function toggleLike(posts, id, api) {
  const snapshot = structuredClone(posts)
  const post = posts[id]
  post.liked = !post.liked
  post.likes += post.liked ? 1 : -1
  try {
    await api(id, post.liked)
  } catch (err) {
    Object.assign(posts, snapshot)
    throw err
  }
}
