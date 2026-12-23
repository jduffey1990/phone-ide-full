function normalize(posts) {
  const result = { postIds: [], posts: {}, authors: {} }
  for (const { author, ...post } of posts) {
    result.postIds.push(post.id)
    result.posts[post.id] = { ...post, authorId: author.id }
    result.authors[author.id] = author
  }
  return result
}
