async function toggleLike(posts, id, api) {
  const post = posts[id]
  const liked = !post.liked
  post.liked = liked
  post.likes += liked ? 1 : -1
  try {
    await api(id, liked)
  } catch (err) {
    post.liked = !liked
    post.likes += liked ? -1 : 1
    throw err
  }
}
