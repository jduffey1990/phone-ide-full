function publicUser(user) {
  const { password, ...rest } = user
  return rest
}
